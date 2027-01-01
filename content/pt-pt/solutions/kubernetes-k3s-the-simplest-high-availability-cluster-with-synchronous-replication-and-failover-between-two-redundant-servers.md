---
title: "Alta disponibilidade do Kubernetes K3s com apenas dois nós"
canonical: "https://safekit.eviden.com/pt-pt/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "Alta disponibilidade do K3s em 2 nós com o SafeKit: MariaDB e volumes NFS replicados, IP virtual e failover automático, sem quórum etcd nem Longhorn."
category: "solutions"
lang: "pt-pt"
topics: "Alta disponibilidade simples para o K3s: porquê escolher o SafeKit em vez do MetalLB e do Longhorn?, Como funciona o cluster mirror SafeKit com o Kubernetes K3s?, Como funciona o módulo k3s.safe, Comparação: SafeKit e a pilha padrão do K3s (MetalLB e Longhorn), Quando o SafeKit não é a escolha certa para o K3s, Perguntas frequentes: como é que o SafeKit implementa um cluster de alta disponibilidade Kubernetes K3s?, Páginas relacionadas"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, k3s-safe-module, safekit-k3s-ha-comparison, safekit-ha-limitations, safekit-mirror-k3s-cluster, related-pages"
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
schemaMentions: [{"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}, {"name": "kube-vip", "maker": "kube-vip project"}]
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

## Como funciona o módulo k3s.safe {#k3s-safe-module}

O módulo **k3s.safe** é uma configuração SafeKit pronta a usar para um cluster K3s de 2 nós em Linux. O script `k3sconfig.sh`, fornecido com o módulo, instala o MariaDB, o servidor NFS, o SafeKit e o K3s em dois nós Ubuntu 24.04 e configura o módulo.

| Definição | Valor no k3s.safe |
|---|---|
| `VIRTUALIP` | O endereço IP virtual do cluster. O MariaDB e o servidor NFS escutam neste endereço, e os clientes acedem aos serviços K3s através dele. |
| Armazenamento de dados do K3s | O K3s guarda o estado do cluster no **MariaDB** (armazenamento de dados externo) em vez do etcd. O SafeKit replica `/var/lib/mysql` e monitoriza o processo `mariadbd` (macro `MYSQLPROC`). |
| `STORAGEDIR` | `/var/SKreplicated-storage` por predefinição. Contém um único ficheiro, `replicatedVolume`, formatado com um sistema de ficheiros XFS. O SafeKit replica esta pasta. |
| `NFSPROVDIR` | `/var/SKexported-storage` por predefinição. O nó primário monta o ficheiro do volume replicado nesta pasta e exporta-o via NFS. |
| Volumes persistentes | O chart Helm `nfs-subdir-external-provisioner` cria os volumes persistentes (PVs) dos pods nesta partilha NFS, com a classe de armazenamento `nfs-client`. |

O que fazem os scripts do módulo:

  * **No nó primário (`start_prim`):** inicia o MariaDB no IP virtual, monta o volume replicado, inicia o servidor NFS e exporta a partilha, depois inicia o K3s e torna o nó agendável (`kubectl uncordon`).
  * **No nó secundário (`start_second`):** inicia o K3s e torna o nó agendável. Os dois nós executam pods.
  * **Na paragem (`stop_prim`):** esvazia o nó (`kubectl drain`), para o K3s, para o servidor NFS e desmonta o volume, depois para o MariaDB.

Os scripts podem ser editados na consola web se a sua implementação precisar de outras ações.

### Proteger as aplicações executadas no K3s {#k3s-application-checkers}

Implementa as suas aplicações com as ferramentas habituais do Kubernetes (Helm, YAML). Utilize a classe de armazenamento `nfs-client` para os respetivos volumes persistentes: os dados das aplicações são então replicados pelo SafeKit. O balanceador de carga de serviços do K3s (Klipper) escuta no endereço IP virtual, pelo que os utilizadores acedem às aplicações em `http://<virtual-ip>:<port>` após um failover.

  * **Sondas do Kubernetes:** o K3s reinicia um pod com falha através das respetivas sondas de atividade (liveness probes), em qualquer um dos nós.
  * **Checkers do SafeKit:** adicione um checker TCP no endereço IP virtual e na porta de um serviço crítico, ou um checker personalizado: um script que testa a aplicação, por exemplo com um pedido HTTP. Quando um checker deteta uma falha, o SafeKit reinicia o módulo no mesmo nó ou faz o failover do mesmo para o outro nó.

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

## Quando o SafeKit não é a escolha certa para o K3s {#safekit-ha-limitations}

  * **Precisa de mais de dois nós ou de um cluster de grande dimensão:** utilize o K3s com etcd integrado em três nós de servidor, ou com um armazenamento de dados externo de alta disponibilidade, e um armazenamento distribuído como o Longhorn.
  * **Os pods precisam de um armazenamento muito rápido:** os volumes persistentes são servidos via NFS pelo nó primário. Os pods do nó secundário acedem-lhes através da rede. Para bases de dados com uso intensivo de I/O, considere um módulo ao nível da aplicação, por exemplo o módulo [PostgreSQL](/pt-pt/solutions/postgresql-high-availability-synchronous-replication-failover/) ou [MySQL](/pt-pt/solutions/mysql-high-availability-synchronous-replication-failover/) fora do Kubernetes.
  * **Os dois sites estão muito afastados:** a replicação síncrona exige uma latência baixa, normalmente um tempo de ida e volta inferior a 5 ms. Com uma latência elevada, utilize uma replicação assíncrona.
  * **Os volumes são muito grandes:** após uma falha, a ressincronização demora cerca de 3 horas por TB numa rede de 1 Gb/s e cerca de 1 hora por TB a 10 Gb/s. Como os volumes persistentes estão num único ficheiro de volume, o número de ficheiros nos pods não tem impacto.
  * **A sua distribuição Linux não é o Ubuntu 24.04:** o `k3sconfig.sh` foi escrito para o Ubuntu 24.04. Noutra distribuição, adapte os nomes dos pacotes e os caminhos no script.

Consulte todos os limites no [guia de instalação rápida do Kubernetes K3s](/pt-pt/quick-install/safekit-quick-installation-guide-with-kubernetes/#safekit-ha-limitations).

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

### Preciso de um terceiro nó para o quórum? {#k3s-no-third-node}

Não. O K3s utiliza o MariaDB como armazenamento de dados em vez do etcd integrado, pelo que não precisa de um quórum etcd de 3 nós. O SafeKit replica o MariaDB entre os dois nós e resolve o isolamento de rede com o seu checker split-brain. Pode adicionar um checker split-brain que faz ping a um elemento robusto da rede, como um router.

### O que acontece aos pods do nó com falha? {#k3s-pods-after-failover}

O servidor K3s no nó restante continua a funcionar, porque o seu armazenamento de dados e os volumes persistentes já estão neste nó após o failover. Volta a planear os pods do nó com falha. Quando este nó passa a primário, o módulo remove o outro nó do cluster, para que o Kubernetes não espere pelo tempo limite do nó.

### Que classe de armazenamento devem utilizar as minhas aplicações? {#k3s-storage-class}

A classe de armazenamento `nfs-client`, criada pelo chart nfs-subdir-external-provisioner. Os volumes criados com outra classe de armazenamento, por exemplo com o aprovisionador local-path do K3s, ficam no disco local de um nó e não são replicados.

### Existe uma solução mais simples sem Kubernetes? {#k3s-simpler-without-kubernetes}

Sim. Se não precisar da API do Kubernetes, dos charts Helm nem do agendamento automático, execute os seus contentores diretamente com o [Docker](/pt-pt/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/) ou o [Podman](/pt-pt/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/) e o módulo genérico mirror.safe. Implementa um módulo para cada contentor ou grupo de contentores, com o seu próprio endereço IP virtual e os seus volumes replicados. Alguns contentores são executados no servidor 1 e outros no servidor 2, pelo que os dois servidores estão ativos (ativo-ativo). Cada módulo faz o failover para o outro servidor de forma independente. Não há plano de controlo do Kubernetes, armazenamento de dados nem camada NFS para gerir. Em contrapartida, é o utilizador que escolhe que servidor executa cada contentor: não há agendamento automático nem escalamento.

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Kubernetes K3s (k3s.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-with-kubernetes/)
  * [Alta disponibilidade do Docker](/pt-pt/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Alta disponibilidade do Podman](/pt-pt/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do KVM](/pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-pt/solutions/)

{{%  insert-safekit-4-buttons-pt-pt  %}}
