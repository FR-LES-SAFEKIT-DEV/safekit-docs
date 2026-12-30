---
title: "Alta disponibilidade do Kubernetes K3s com apenas dois nós"
canonical: "https://safekit.eviden.com/pt-pt/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "Alta disponibilidade do Kubernetes K3s em dois nós com o SafeKit: replicação síncrona e failover automático, sem armazenamento externo nem quórum etcd."
category: "solutions"
lang: "pt-pt"
topics: "Alta disponibilidade simples para o K3s: porquê escolher o SafeKit em vez do MetalLB e do Longhorn?, Como funciona o cluster mirror SafeKit com o Kubernetes K3s?, Limitações da alta disponibilidade do SafeKit, Comparação: SafeKit e a pilha padrão do K3s (MetalLB e Longhorn), Guia em vídeo: configuração de um cluster HA mirror SafeKit, Perguntas frequentes: como é que o SafeKit implementa um cluster de alta disponibilidade Kubernetes K3s?"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, safekit-ha-limitations, safekit-k3s-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-k3s-cluster"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "Alta disponibilidade de contentores com SafeKit: contentores replicados em tempo real entre dois servidores com failover automático"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["K3s"]
schemaMentions: [{"name": "K3s", "maker": "Cloud Native Computing Foundation"}, {"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Alta disponibilidade do Kubernetes K3s com apenas dois nós {#kubernetes-k3s-high-availability-with-just-two-nodes}

<div class="hero">

<div class="hero-copy">

Alta disponibilidade do Kubernetes K3s em dois nós com o SafeKit: replicação síncrona e failover automático, sem armazenamento externo nem quórum etcd.

</div>

![Alta disponibilidade de contentores com SafeKit: contentores replicados em tempo real entre dois servidores com failover automático](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Arquitetura do SafeKit para alta disponibilidade do K3s com 2 nós: IP virtual, replicação em tempo real e failover automático](/images/pt-pt/safekit-mirror-k3s-1024.svg "w:512")

**Alta disponibilidade (HA) sem partilha para clusters K3s de 2 nós**

## Alta disponibilidade simples para o K3s: porquê escolher o SafeKit em vez do MetalLB e do Longhorn? {#safekit-k3s-ha-introduction}

Os complementos de código aberto habituais para a alta disponibilidade do K3s (MetalLB ou kube-vip para o IP virtual, Longhorn para o armazenamento replicado) funcionam bem em grandes centros de dados, mas são complexos para sites locais de 2 nós. O **SafeKit** substitui estas ferramentas separadas de rede e de armazenamento por um único motor de alta disponibilidade.

### Porquê usar o SafeKit para a alta disponibilidade (HA) do K3s com 2 nós? {#why-use-safekit-for-2-node-k3s-high-availability-ha}

  * **Verdadeira alta disponibilidade com 2 nós:** o SafeKit oferece redundância completa com apenas **2 nós**. Não precisa de um terceiro nó para o quórum _etcd_.
  * **Nenhuma perda de dados (RPO=0):** a **replicação síncrona ao nível do byte** substitui um armazenamento em bloco pesado, com o desempenho de SSD locais.
  * **Replicação ao nível do ficheiro:** a replicação é transparente para a aplicação. O SafeKit protege as bases de dados e todas as pastas e dados relacionados. Replica as pastas existentes onde estão instaladas, mesmo no **disco do sistema**.
  * **IP virtual (VIP) integrado:** o SafeKit gere o endereço IP do cluster ao nível do kernel. Não precisa de configurar o **MetalLB**.
  * **Failover e failback automáticos:** se um nó falhar, o outro nó assume imediatamente. Quando o nó com falha é reparado, o SafeKit **ressincroniza os dados automaticamente**, sem qualquer ação manual.
  * **Sobrecarga muito baixa:** o SafeKit não precisa de pods de armazenamento (CSI/Longhorn) nem de pods de rede (CNI/MetalLB). Fica mais RAM e CPU disponível para as suas aplicações.
  * **Para generalistas de TI:** uma **consola web simples** e scripts de implementação automática substituem o complexo **YAML de infraestrutura** para a rede e o armazenamento. Concentra-se nas suas aplicações.


<a class="btn-quick-install" href="/pt-pt/quick-install/safekit-quick-installation-guide-with-kubernetes/">⚡ Guia de instalação rápida de um cluster Kubernetes HA ></a>

## Como funciona o cluster mirror SafeKit com o Kubernetes K3s? {#safekit-mirror-cluster}

### Como é que o SafeKit garante a alta disponibilidade do K3s? {#safekit-k3s-architecture-table}

**Arquitetura e redundância de um cluster K3s de 2 nós com o SafeKit**

Cluster K3s de 2 nós | SafeKit PRIM (nó primário) | SafeKit SECOND (nó secundário)  
---|---|---  
Carga de trabalho | Os serviços master e agent do K3s estão ativos: gerem o cluster e executam os pods. | Os serviços master e agent do K3s também estão ativos: partilham a carga e garantem a alta disponibilidade.  
Armazenamento NFS e PVs |  • Aloja o IP virtual e a porta NFS<br>• Gere as exportações NFS ativas<br>• Armazena os volumes persistentes (PVs) do K3s  | Espelhamento síncrono: o SafeKit replica todos os volumes persistentes em tempo real, sem perda de dados.  
Base de dados de configuração |  • Aloja o IP virtual e a porta MariaDB<br>• Gere a base de dados de configuração ativa do K3s  | Replicação da base de dados: a base de dados MariaDB é espelhada de forma síncrona, pelo que o estado do cluster é preservado em caso de failover.  
  
**Failover automático:** se o nó primário falhar, o SafeKit transfere automaticamente os IPs virtuais e os serviços de armazenamento para o nó secundário. O cluster K3s continua a funcionar.

### Etapa 1: replicação de ficheiros ao nível do byte num cluster mirror {#step-1-byte-level-file-replication-in-a-mirror-cluster}

Esta etapa mostra a arquitetura de alta disponibilidade entre o **servidor 1 (PRIM)** e o **servidor 2 (SECOND)**. Os dois servidores executam os componentes master e agent do K3s, como mostra a [tabela de arquitetura](#safekit-k3s-architecture-table).


![Replicação de ficheiros ao nível do byte num cluster mirror Kubernetes K3s](/images/en/safekit-prim-second-300.png "w:300")


O **IP virtual (VIP)**, o **armazenamento persistente NFS** e o **MariaDB** estão ativos apenas no servidor 1 (PRIM). Os masters K3s dos dois nós leem o estado do cluster através do IP virtual e da porta MariaDB. O SafeKit assegura a [replicação síncrona](</pt-pt/best-practises/synchronous-replication-vs-asynchronous-replication/>) do MariaDB e dos ficheiros NFS persistentes: **nenhum dado se perde (RPO=0)** após uma falha.

Os masters K3s distribuem a carga de trabalho pelos dois nós (ou mais), comunicando diretamente com os agents K3s. Os clientes externos ligam-se ao [endereço IP virtual do cluster](</pt-pt/best-practises/how-a-virtual-ip-address-works/>) no nó PRIM. Com os mecanismos padrão do Kubernetes, o master K3s envia o tráfego para os pods nos diferentes nós. Os pods também acedem aos seus **volumes persistentes (PVs)** no servidor PRIM através do IP virtual e da porta NFS.

### Etapa 2: failover automático e continuidade do serviço {#step-2-automatic-failover-and-service-continuity}

Quando o **servidor 1 (PRIM)** falha, o **servidor 2 (SECOND)** assume automaticamente o cluster.


![Failover num cluster mirror Kubernetes K3s](/images/en/safekit-stop-alone-300.png "w:300")


O SafeKit deteta a falha e transfere imediatamente o **endereço IP virtual** do cluster para o servidor 2. Em seguida, inicia os **serviços MariaDB** e **NFS** locais. Graças à replicação síncrona da etapa 1, todas as bases de dados MariaDB e os ficheiros dos volumes persistentes (PVs) NFS já estão atualizados no servidor 2: nenhum dado se perde.

O estado do cluster é preservado, pelo que o **master K3s** no servidor 2 continua a funcionar. Deteta a perda do agent do servidor 1 e volta a planear automaticamente os pods afetados nos agents K3s restantes. O tempo total de failover (RTO) é o tempo de deteção da falha (30 segundos por predefinição) mais o tempo de arranque do K3s no nó secundário.

Enquanto o servidor 1 está parado, o MariaDB e o NFS continuam a funcionar no servidor 2 e escrevem as alterações apenas localmente.

### Etapa 3: failback e reintegração automática {#step-3-failback-and-automatic-reintegration}

O **failback** ocorre quando o servidor 1 reinicia após a resolução do problema. O SafeKit ressincroniza automaticamente os ficheiros do MariaDB e do NFS e copia apenas os dados alterados no servidor 2 durante a interrupção. A reintegração **não interrompe o serviço**: o master e o agent K3s continuam a funcionar no servidor 2.


![Ressincronização automática e failback num cluster mirror K3s](/images/en/safekit-resynchro-alone-300.png "w:300")


O SafeKit adapta o tempo de recuperação à forma como o servidor foi parado:

  * **Encerramento normal:** se o SafeKit foi parado normalmente no servidor 1, apenas as zonas alteradas dentro dos ficheiros são ressincronizadas, com recurso a **bitmaps de registo de modificações**. A reintegração é muito rápida.
  * **Falha do sistema (por exemplo, um corte de energia):** se o servidor 1 parou de forma anormal, os bitmaps não são usados, por segurança. O SafeKit ressincroniza todos os ficheiros modificados após o último ponto de sincronização, o que garante a **integridade total dos dados**.


### Etapa 4: alta disponibilidade e distribuição de carga restabelecidas {#step-4-restoring-high-availability-and-load-distribution}

Após a reintegração, o cluster volta ao **modo mirror completo**, como na etapa 1. A alta disponibilidade é restabelecida: o **MariaDB** e o **NFS** mantêm-se ativos no servidor 2, e o SafeKit replica todas as alterações de ficheiros para o servidor 1 em tempo real.


![Regresso ao funcionamento normal num cluster mirror Kubernetes K3s](/images/en/safekit-second-prim-300.png "w:300")


O **master K3s** e o **agent K3s** reiniciam automaticamente no servidor 1. O agendador do Kubernetes volta a ver o servidor 1 como um nó saudável e pode voltar a mover pods para distribuir a carga pelos dois servidores.

Se o administrador quiser que o MariaDB e o NFS voltem a ser executados no servidor 1 (a sua função PRIM original), pode iniciar manualmente um **switchover** na consola web no momento adequado, ou automatizá-lo na configuração.

### Como configurar um cluster mirror SafeKit? {#safekit-mirror-cluster-configure}


![Consola web do SafeKit: configuração de um cluster mirror com redes de heartbeat, IP virtual e replicação de pastas em tempo real](/images/en/safekit-mirror-cluster-config.png "w:763")


A **consola web do SafeKit** permite configurar a alta disponibilidade das suas aplicações críticas. Em poucos passos, configura um **cluster mirror SafeKit**:

  * **Failover da aplicação (separador Macros):** os serviços da aplicação a reiniciar automaticamente após uma falha.
  * **Rede(s) de heartbeat:** os caminhos de rede que os nós usam para se monitorizarem mutuamente e decidirem o failover.
  * **IP virtual:** o IP virtual (VIP) que permite que os clientes se voltem a ligar de forma transparente após um failover.
  * **Replicação em tempo real:** as pastas críticas a replicar, com replicação síncrona ao nível do byte.
  * **Checkers:** monitorizam a aplicação e iniciam uma recuperação automática se um processo falhar.


O cluster SafeKit inclui um checker split-brain que trata o isolamento de rede sem uma terceira máquina testemunha nem uma rede de heartbeat adicional. Saiba mais sobre [heartbeat, failover e quórum num cluster](</pt-pt/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>).

### Como monitorizar um cluster mirror SafeKit? {#safekit-mirror-cluster-monitoring}


![Consola web do SafeKit: monitorização em tempo real de um cluster mirror de 2 nós nos estados PRIM e SECOND, com replicação ativa](/images/en/safekit-mirror-cluster-monitor.png "w:478")


A **consola do SafeKit** oferece uma visão única da sua infraestrutura de alta disponibilidade. Os administradores veem o **estado** do cluster e acompanham a sincronização dos dados em tempo real.

Num cluster mirror de 2 nós, a consola mostra a função de cada servidor:

  * **PRIM (primário):** o nó ativo que executa a aplicação e detém o IP virtual. Escreve no disco local e replica em tempo real para o nó secundário.
  * **SECOND (secundário):** o nó de reserva que recebe as atualizações síncronas ao nível do byte. Está pronto para assumir imediatamente se o primário falhar.
  * **Estado ALONE:** indica que o cluster funciona num único nó (por exemplo, durante uma manutenção ou após uma falha): a redundância perde-se temporariamente.
  * **Progresso da ressincronização:** quando um nó que falhou regressa, o seu estado fica laranja enquanto os dados são ressincronizados em segundo plano, sem tempo de inatividade.


A consola também permite **transferir a função primária com um clique** para uma manutenção planeada, enquanto os utilizadores continuam a trabalhar.


{{%  insert-safekit-usage-pt-pt  %}}
 

## Comparação: SafeKit e a pilha padrão do K3s (MetalLB e Longhorn) {#safekit-k3s-ha-comparison}

**Comparação: SafeKit e a pilha padrão de código aberto (MetalLB + Longhorn)**

Funcionalidade | SafeKit (k3s.safe) | MetalLB + Longhorn (Kubernetes padrão)  
---|---|---  
Arquitetura | Tudo em um: rede, replicação e failover num único pacote. | Pilha a construir sozinho: vários pacotes separados (CNI, CSI, balanceador de carga).  
Hardware | Verdadeira HA com 2 nós: redundância completa sem um terceiro nó testemunha. | 3 nós de servidor com etcd integrado, ou 2 nós de servidor com um armazenamento de dados externo que também tem de ser de alta disponibilidade. O Longhorn mantém 3 réplicas por predefinição.  
Rede (VIP) | Nativa: o IP virtual é gerido pelo sistema operativo, de forma transparente para o K3s. | Complexa: o MetalLB tem de ser instalado com uma configuração L2 ou BGP, com pods speaker que consomem CPU e RAM em cada nó.  
Armazenamento | Replicação síncrona ao nível do byte: replicação em tempo real das pastas existentes, em discos de sistema padrão, com baixa sobrecarga de CPU e de rede. | Nível de bloco: armazenamento em bloco distribuído (Longhorn) com pods de armazenamento, que consomem mais recursos.  
Failover | Independente: o SafeKit funciona fora do runtime de contentores. Monitoriza diretamente o sistema operativo e o hardware, pelo que o failover funciona mesmo que o plano de controlo do Kubernetes ou o motor de contentores bloqueie. | Depende da deteção de nós pelo Kubernetes: um nó com falha fica NotReady após cerca de 1 minuto, e os pods com um volume Longhorn reiniciam noutro nó após cerca de 5 a 7 minutos, com a definição do Longhorn "Pod Deletion Policy When Node is Down" ou com uma eliminação forçada manual.  
Administração | Simples: uma única consola web, sem necessidade de especialista em Kubernetes. | Especializada: exige bons conhecimentos de YAML, Helm e controladores Kubernetes.  
  
**Em resumo**, uma pilha padrão (MetalLB + Longhorn) é modular e adequada a especialistas em Kubernetes, mas o failover da rede e do armazenamento depende da deteção de nós pelo Kubernetes. O **SafeKit** funciona como uma camada independente, fora do Kubernetes: deteta um nó com falha com os seus próprios heartbeats e move o IP virtual, o MariaDB e o armazenamento NFS para o outro nó. A recuperação é automática e os dados mantêm-se consistentes, sem quórum de 3 nós e sem configuração complexa.

O SafeKit também tem limites: o cluster tem apenas 2 nós, e os volumes persistentes são servidos via NFS pelo nó primário, pelo que os pods do nó secundário lhes acedem através da rede.

Kubernetes é uma marca registada da The Linux Foundation.

## Guia em vídeo: configuração de um cluster HA mirror SafeKit {#videoguide-safekit-mirror-cluster}

### Vídeo do SafeKit: clustering ao nível da aplicação (8:48) {#demo-mirror-ha-cluster}

Este vídeo mostra a alta disponibilidade do SafeKit para o Microsoft SQL Server, mas é também uma boa visão geral de como o SafeKit protege o K3s. O SafeKit funciona da mesma forma para qualquer base de dados ou aplicação crítica.

### Destaques do vídeo {#video-highlights}

  1. 🎬 [2 nós com SQL Server](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=0s>) (0:32)
  2. 🎬 [Configurar o cluster e o módulo mirror.safe](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=32s>) (3:58)
  3. 🎬 [Iniciar e testar a replicação SQL, a migração e o failover em caso de falha](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=270s>) (4:17)

## Perguntas frequentes: como é que o SafeKit implementa um cluster de alta disponibilidade Kubernetes K3s? {#safekit-mirror-k3s-cluster}

### Como implementar a alta disponibilidade de um cluster Kubernetes K3s de 2 nós? {#how-do-i-implement-high-availability-for-a-2-node-kubernetes-k3s-cluster}

Use o **módulo mirror k3s.safe do SafeKit**. Implementa um ambiente redundante sem armazenamento NFS externo, sem base de dados de configuração externa e sem conhecimentos de Kubernetes.

### Porquê usar o K3s para edge computing e IoT? {#why-use-k3s-for-edge-and-iot-computing}

O [K3s](<https://k3s.io/>) é o motor Kubernetes preferido para **IoT e edge computing**. É uma distribuição leve e certificada, concebida para ambientes com recursos limitados. É mais simples de operar do que o Kubernetes padrão e mantém-se totalmente compatível.

### Quais são as principais funcionalidades do módulo mirror k3s.safe? {#what-are-the-key-features-of-the-k3ssafe-mirror-module}

O módulo k3s.safe oferece uma pilha de HA completa para o K3s:

  * **Dois nós ativos:** 2 masters/agents K3s funcionam em simultâneo e alojam pods.
  * **Replicação da base de dados:** replicação em tempo real da base de dados de configuração MariaDB entre os nós.
  * **Armazenamento persistente:** replicação dos volumes persistentes através de um aprovisionador dinâmico NFS integrado (nfs-client).
  * **Continuidade da rede:** um endereço IP virtual dá aos clientes um acesso transparente.
  * **Recuperação automática:** failover e failback automáticos.


### Que outras aplicações e ambientes pode o SafeKit proteger? {#beyond-k3s-which-applications-and-environments-can-safekit-protect}

O SafeKit é uma solução de alta disponibilidade versátil **para Windows e Linux**. Oferece **replicação síncrona em tempo real** e failover automático para muitas cargas de trabalho críticas:

  * **Ambientes virtuais e físicos:** máquinas virtuais Hyper-V ou KVM completas.
  * **Contentores:** ambientes Docker e Podman.
  * **Dados e serviços:** diretórios de ficheiros, serviços e bases de dados.
  * **Infraestrutura na cloud:** alta disponibilidade para aplicações na cloud.


O SafeKit oferece também **clusters <span class="notranslate farm-term" translate="no">Farm</span>**, com **balanceamento de carga de rede e failover** nativos para aplicações sem estado, como **servidores web**.

💡 [Consulte a lista completa das soluções de HA suportadas.](</pt-pt/solutions/>)


{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}
