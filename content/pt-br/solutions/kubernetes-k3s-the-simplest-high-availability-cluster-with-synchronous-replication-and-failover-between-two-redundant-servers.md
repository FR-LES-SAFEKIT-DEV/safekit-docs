---
title: "Alta disponibilidade do Kubernetes K3s com apenas dois nós"
canonical: "https://safekit.eviden.com/pt-br/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "Alta disponibilidade do K3s em 2 nós com o SafeKit: MariaDB e volumes NFS replicados, IP virtual e failover automático, sem quórum etcd nem Longhorn."
category: "solutions"
lang: "pt-br"
topics: "Alta disponibilidade simples para o K3s: por que escolher o SafeKit em vez do MetalLB e do Longhorn?, Como funciona o cluster mirror SafeKit com o Kubernetes K3s?, Como funciona o módulo k3s.safe, Comparação: SafeKit e a pilha padrão do K3s (MetalLB e Longhorn), Quando o SafeKit não é a escolha certa para o K3s, Perguntas frequentes: como o SafeKit implementa um cluster de alta disponibilidade Kubernetes K3s?, Páginas relacionadas"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, k3s-safe-module, safekit-k3s-ha-comparison, safekit-ha-limitations, safekit-mirror-k3s-cluster, related-pages"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "Alta disponibilidade de contêineres com SafeKit: contêineres replicados em tempo real entre dois servidores com failover automático"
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

![Alta disponibilidade de contêineres com SafeKit: contêineres replicados em tempo real entre dois servidores com failover automático](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Arquitetura do SafeKit para alta disponibilidade do K3s com 2 nós: IP virtual, replicação em tempo real e failover automático](/images/pt-br/safekit-mirror-k3s-1024.svg "w:512")

**Alta disponibilidade (HA) sem compartilhamento para clusters K3s de 2 nós**

## Alta disponibilidade simples para o K3s: por que escolher o SafeKit em vez do MetalLB e do Longhorn? {#safekit-k3s-ha-introduction}

Os complementos de código aberto habituais para a alta disponibilidade do K3s (MetalLB ou kube-vip para o IP virtual, Longhorn para o armazenamento replicado) funcionam bem em grandes data centers, mas são complexos para sites locais de 2 nós. O **SafeKit** substitui essas ferramentas separadas de rede e de armazenamento por um único mecanismo de alta disponibilidade.

### Por que usar o SafeKit para a alta disponibilidade (HA) do K3s com 2 nós? {#why-use-safekit-for-2-node-k3s-high-availability-ha}

  * **Alta disponibilidade real com 2 nós:** o SafeKit oferece redundância completa com apenas **2 nós**. Você não precisa de um terceiro nó para o quórum _etcd_.
  * **Nenhuma perda de dados (RPO=0):** a **replicação síncrona em nível de byte** substitui um armazenamento em bloco pesado, com o desempenho de SSDs locais.
  * **Replicação em nível de arquivo:** a replicação é transparente para o aplicativo. O SafeKit protege os bancos de dados e todas as pastas e dados relacionados. Você replica as pastas existentes onde elas estão instaladas, até mesmo no **disco do sistema**.
  * **IP virtual (VIP) integrado:** o SafeKit gerencia o endereço IP do cluster em nível de kernel. Você não precisa configurar o **MetalLB**.
  * **Failover e failback automáticos:** se um nó falhar, o outro nó assume imediatamente. Quando o nó com falha é reparado, o SafeKit **ressincroniza os dados automaticamente**, sem nenhuma ação manual.
  * **Sobrecarga muito baixa:** o SafeKit não precisa de pods de armazenamento (CSI/Longhorn) nem de pods de rede (CNI/MetalLB). Sobra mais RAM e CPU para os seus aplicativos.
  * **Para profissionais de TI generalistas:** um **console web simples** e scripts de implantação automática substituem o complexo **YAML de infraestrutura** para rede e armazenamento. Você se concentra nos seus aplicativos.


<a class="btn-quick-install" href="/pt-br/quick-install/safekit-quick-installation-guide-with-kubernetes/">⚡ Guia de instalação rápida de um cluster Kubernetes HA ></a>

## Como funciona o cluster mirror SafeKit com o Kubernetes K3s? {#safekit-mirror-cluster}

### Como o SafeKit oferece alta disponibilidade para o K3s? {#safekit-k3s-architecture-table}

**Arquitetura e redundância de um cluster K3s de 2 nós com o SafeKit**

Cluster K3s de 2 nós | SafeKit PRIM (nó primário) | SafeKit SECOND (nó secundário)  
---|---|---  
Carga de trabalho | Os serviços master e agent do K3s estão ativos: eles gerenciam o cluster e executam os pods. | Os serviços master e agent do K3s também estão ativos: eles dividem a carga e garantem a alta disponibilidade.  
Armazenamento NFS e PVs |  • Hospeda o IP virtual e a porta NFS<br>• Gerencia as exportações NFS ativas<br>• Armazena os volumes persistentes (PVs) do K3s  | Espelhamento síncrono: o SafeKit replica todos os volumes persistentes em tempo real, sem perda de dados.  
Banco de dados de configuração |  • Hospeda o IP virtual e a porta MariaDB<br>• Gerencia o banco de dados de configuração ativo do K3s  | Replicação do banco de dados: o banco MariaDB é espelhado de forma síncrona, e o estado do cluster é preservado em caso de failover.  
  
**Failover automático:** se o nó primário falhar, o SafeKit transfere automaticamente os IPs virtuais e os serviços de armazenamento para o nó secundário. O cluster K3s continua funcionando.

### Etapa 1: replicação de arquivos em nível de byte em um cluster mirror {#step-1-byte-level-file-replication-in-a-mirror-cluster}

Esta etapa mostra a arquitetura de alta disponibilidade entre o **servidor 1 (PRIM)** e o **servidor 2 (SECOND)**. Os dois servidores executam os componentes master e agent do K3s, como mostra a [tabela de arquitetura](#safekit-k3s-architecture-table).


![Replicação de arquivos em nível de byte em um cluster mirror Kubernetes K3s](/images/en/safekit-prim-second-300.png "w:300")


O **IP virtual (VIP)**, o **armazenamento persistente NFS** e o **MariaDB** estão ativos somente no servidor 1 (PRIM). Os masters K3s dos dois nós leem o estado do cluster pelo IP virtual e pela porta MariaDB. O SafeKit oferece [replicação síncrona](</pt-br/best-practises/synchronous-replication-vs-asynchronous-replication/>) do MariaDB e dos arquivos NFS persistentes: **nenhum dado é perdido (RPO=0)** após uma falha.

Os masters K3s distribuem a carga de trabalho entre os dois nós (ou mais), comunicando-se diretamente com os agents K3s. Os clientes externos se conectam ao [endereço IP virtual do cluster](</pt-br/best-practises/how-a-virtual-ip-address-works/>) no nó PRIM. Com os mecanismos padrão do Kubernetes, o master K3s envia o tráfego para os pods nos diferentes nós. Os pods também acessam seus **volumes persistentes (PVs)** no servidor PRIM pelo IP virtual e pela porta NFS.

### Etapa 2: failover automático e continuidade do serviço {#step-2-automatic-failover-and-service-continuity}

Quando o **servidor 1 (PRIM)** falha, o **servidor 2 (SECOND)** assume o cluster automaticamente.


![Failover em um cluster mirror Kubernetes K3s](/images/en/safekit-stop-alone-300.png "w:300")


O SafeKit detecta a falha e transfere imediatamente o **endereço IP virtual** do cluster para o servidor 2. Em seguida, ele inicia os **serviços MariaDB** e **NFS** locais. Graças à replicação síncrona da etapa 1, todos os bancos de dados MariaDB e os arquivos dos volumes persistentes (PVs) NFS já estão atualizados no servidor 2: nenhum dado é perdido.

O estado do cluster é preservado, então o **master K3s** no servidor 2 continua funcionando. Ele detecta a perda do agent do servidor 1 e reagenda automaticamente os pods afetados nos agents K3s restantes. O tempo total de failover (RTO) é o tempo de detecção da falha (30 segundos por padrão) mais o tempo que o K3s leva para iniciar no nó secundário.

Enquanto o servidor 1 está parado, o MariaDB e o NFS continuam funcionando no servidor 2 e gravam as alterações apenas localmente.

### Etapa 3: failback e reintegração automática {#step-3-failback-and-automatic-reintegration}

O **failback** ocorre quando o servidor 1 reinicia após a correção do problema. O SafeKit ressincroniza automaticamente os arquivos do MariaDB e do NFS e copia apenas os dados alterados no servidor 2 durante a interrupção. A reintegração **não interrompe o serviço**: o master e o agent K3s continuam funcionando no servidor 2.


![Ressincronização automática e failback em um cluster mirror K3s](/images/en/safekit-resynchro-alone-300.png "w:300")


O SafeKit adapta o tempo de recuperação à forma como o servidor foi parado:

  * **Desligamento normal:** se o SafeKit foi parado normalmente no servidor 1, somente as zonas alteradas dentro dos arquivos são ressincronizadas, com o uso de **bitmaps de rastreamento de modificações**. A reintegração é muito rápida.
  * **Falha do sistema (por exemplo, uma queda de energia):** se o servidor 1 parou de forma anormal, os bitmaps não são usados, por segurança. O SafeKit ressincroniza todos os arquivos modificados após o último ponto de sincronização, o que garante a **integridade total dos dados**.


### Etapa 4: alta disponibilidade e distribuição de carga restauradas {#step-4-restoring-high-availability-and-load-distribution}

Após a reintegração, o cluster volta ao **modo mirror completo**, como na etapa 1. A alta disponibilidade é restaurada: o **MariaDB** e o **NFS** continuam ativos no servidor 2, e o SafeKit replica todas as alterações de arquivos para o servidor 1 em tempo real.


![Volta à operação normal em um cluster mirror Kubernetes K3s](/images/en/safekit-second-prim-300.png "w:300")


O **master K3s** e o **agent K3s** reiniciam automaticamente no servidor 1. O agendador do Kubernetes volta a ver o servidor 1 como um nó saudável e pode mover pods de volta para distribuir a carga entre os dois servidores.

Se o administrador quiser que o MariaDB e o NFS voltem a ser executados no servidor 1 (sua função PRIM original), um **switchover** pode ser iniciado manualmente no console web no momento adequado ou automatizado na configuração.

## Como funciona o módulo k3s.safe {#k3s-safe-module}

O módulo **k3s.safe** é uma configuração do SafeKit pronta para uso para um cluster K3s de 2 nós no Linux. O script `k3sconfig.sh`, fornecido com o módulo, instala o MariaDB, o servidor NFS, o SafeKit e o K3s em dois nós Ubuntu 24.04 e configura o módulo.

| Configuração | Valor no k3s.safe |
|---|---|
| `VIRTUALIP` | O endereço IP virtual do cluster. O MariaDB e o servidor NFS escutam nesse endereço, e os clientes acessam os serviços do K3s por meio dele. |
| Armazenamento de dados do K3s | O K3s armazena o estado do cluster no **MariaDB** (armazenamento de dados externo) em vez do etcd. O SafeKit replica `/var/lib/mysql` e monitora o processo `mariadbd` (macro `MYSQLPROC`). |
| `STORAGEDIR` | `/var/SKreplicated-storage` por padrão. Contém um único arquivo, `replicatedVolume`, formatado como sistema de arquivos XFS. O SafeKit replica essa pasta. |
| `NFSPROVDIR` | `/var/SKexported-storage` por padrão. O nó primário monta o arquivo do volume replicado nessa pasta e o exporta via NFS. |
| Volumes persistentes | O chart Helm `nfs-subdir-external-provisioner` cria os volumes persistentes (PVs) dos pods nesse compartilhamento NFS, com a classe de armazenamento `nfs-client`. |

O que os scripts do módulo fazem:

  * **No nó primário (`start_prim`):** inicia o MariaDB no IP virtual, monta o volume replicado, inicia o servidor NFS e exporta o compartilhamento, depois inicia o K3s e libera o nó para receber pods (`kubectl uncordon`).
  * **No nó secundário (`start_second`):** inicia o K3s e libera o nó para receber pods. Os dois nós executam pods.
  * **Na parada (`stop_prim`):** esvazia o nó (`kubectl drain`), para o K3s, para o servidor NFS e desmonta o volume, depois para o MariaDB.

Os scripts podem ser editados no console web se a sua implantação precisar de outras ações.

### Proteger os aplicativos executados no K3s {#k3s-application-checkers}

Você implanta seus aplicativos com as ferramentas habituais do Kubernetes (Helm, YAML). Use a classe de armazenamento `nfs-client` para os volumes persistentes deles: assim, os dados são replicados pelo SafeKit. O balanceador de carga de serviços do K3s (Klipper) escuta no endereço IP virtual, então os usuários acessam os aplicativos em `http://<virtual-ip>:<port>` após um failover.

  * **Probes do Kubernetes:** o K3s reinicia um pod com falha por meio das suas liveness probes, em qualquer um dos dois nós.
  * **Checkers do SafeKit:** adicione um checker TCP no endereço IP virtual e na porta de um serviço crítico, ou um checker personalizado: um script que testa o aplicativo, por exemplo com uma requisição HTTP. Quando um checker detecta uma falha, o SafeKit reinicia o módulo no mesmo nó ou faz o failover dele para o outro nó.

## Comparação: SafeKit e a pilha padrão do K3s (MetalLB e Longhorn) {#safekit-k3s-ha-comparison}

**Comparação: SafeKit e a pilha padrão de código aberto (MetalLB + Longhorn)**

Recurso | SafeKit (k3s.safe) | MetalLB + Longhorn (Kubernetes padrão)  
---|---|---  
Arquitetura | Tudo em um: rede, replicação e failover em um único pacote. | Pilha para montar sozinho: vários pacotes separados (CNI, CSI, balanceador de carga).  
Hardware | HA real com 2 nós: redundância completa sem um terceiro nó testemunha. | 3 nós de servidor com etcd integrado, ou 2 nós de servidor com um armazenamento de dados externo que também precisa ser de alta disponibilidade. O Longhorn mantém 3 réplicas por padrão.  
Rede (VIP) | Nativa: o IP virtual é gerenciado pelo sistema operacional, de forma transparente para o K3s. | Complexa: o MetalLB precisa ser instalado com uma configuração L2 ou BGP, com pods speaker que consomem CPU e RAM em cada nó.  
Armazenamento | Replicação síncrona em nível de byte: replicação em tempo real das pastas existentes, em discos de sistema padrão, com baixa sobrecarga de CPU e de rede. | Nível de bloco: armazenamento em bloco distribuído (Longhorn) com pods de armazenamento, que consomem mais recursos.  
Failover | Independente: o SafeKit funciona fora do runtime de contêineres. Ele monitora diretamente o sistema operacional e o hardware, então o failover funciona mesmo se o plano de controle do Kubernetes ou o mecanismo de contêineres travar. | Depende da detecção de nós pelo Kubernetes: um nó com falha fica NotReady após cerca de 1 minuto, e os pods com um volume Longhorn reiniciam em outro nó após cerca de 5 a 7 minutos, com a configuração do Longhorn "Pod Deletion Policy When Node is Down" ou com uma exclusão forçada manual.  
Administração | Simples: um único console web, sem necessidade de especialista em Kubernetes. | Especializada: exige bom conhecimento de YAML, Helm e controladores Kubernetes.  
  
**Em resumo**, uma pilha padrão (MetalLB + Longhorn) é modular e adequada para especialistas em Kubernetes, mas o failover da rede e do armazenamento depende da detecção de nós pelo Kubernetes. O **SafeKit** funciona como uma camada independente, fora do Kubernetes: ele detecta um nó com falha com seus próprios heartbeats e move o IP virtual, o MariaDB e o armazenamento NFS para o outro nó. A recuperação é automática e os dados permanecem consistentes, sem quórum de 3 nós e sem configuração complexa.

O SafeKit também tem limites: o cluster tem apenas 2 nós, e os volumes persistentes são servidos via NFS pelo nó primário, portanto os pods do nó secundário os acessam pela rede.

Kubernetes é uma marca registrada da The Linux Foundation.

## Quando o SafeKit não é a escolha certa para o K3s {#safekit-ha-limitations}

  * **Você precisa de mais de dois nós ou de um cluster grande:** use o K3s com etcd integrado em três nós de servidor, ou com um armazenamento de dados externo de alta disponibilidade, e um armazenamento distribuído como o Longhorn.
  * **Os pods precisam de um armazenamento muito rápido:** os volumes persistentes são servidos via NFS pelo nó primário. Os pods do nó secundário os acessam pela rede. Para bancos de dados com uso intensivo de I/O, considere um módulo em nível de aplicativo, por exemplo o módulo [PostgreSQL](/pt-br/solutions/postgresql-high-availability-synchronous-replication-failover/) ou [MySQL](/pt-br/solutions/mysql-high-availability-synchronous-replication-failover/) fora do Kubernetes.
  * **Os dois sites estão distantes:** a replicação síncrona exige baixa latência, normalmente um tempo de ida e volta inferior a 5 ms. Com latência alta, use replicação assíncrona.
  * **Os volumes são muito grandes:** após uma falha, a ressincronização leva cerca de 3 horas por TB em uma rede de 1 Gb/s e cerca de 1 hora por TB em 10 Gb/s. Como os volumes persistentes ficam em um único arquivo de volume, o número de arquivos nos pods não tem impacto.
  * **Sua distribuição Linux não é o Ubuntu 24.04:** o `k3sconfig.sh` foi escrito para o Ubuntu 24.04. Em outra distribuição, adapte os nomes dos pacotes e os caminhos no script.

Veja todos os limites no [guia de instalação rápida do Kubernetes K3s](/pt-br/quick-install/safekit-quick-installation-guide-with-kubernetes/#safekit-ha-limitations).

## Perguntas frequentes: como o SafeKit implementa um cluster de alta disponibilidade Kubernetes K3s? {#safekit-mirror-k3s-cluster}

### Como implementar a alta disponibilidade de um cluster Kubernetes K3s de 2 nós? {#how-do-i-implement-high-availability-for-a-2-node-kubernetes-k3s-cluster}

Use o **módulo mirror k3s.safe do SafeKit**. Você implanta um ambiente redundante sem armazenamento NFS externo, sem banco de dados de configuração externo e sem conhecimentos de Kubernetes.

### Por que usar o K3s para edge computing e IoT? {#why-use-k3s-for-edge-and-iot-computing}

O [K3s](<https://k3s.io/>) é o mecanismo Kubernetes preferido para **IoT e edge computing**. É uma distribuição leve e certificada, criada para ambientes com recursos limitados. É mais simples de operar do que o Kubernetes padrão e continua totalmente compatível.

### Quais são os principais recursos do módulo mirror k3s.safe? {#what-are-the-key-features-of-the-k3ssafe-mirror-module}

O módulo k3s.safe oferece uma pilha de HA completa para o K3s:

  * **Dois nós ativos:** 2 masters/agents K3s funcionam ao mesmo tempo e hospedam pods.
  * **Replicação do banco de dados:** replicação em tempo real do banco de dados de configuração MariaDB entre os nós.
  * **Armazenamento persistente:** replicação dos volumes persistentes por meio de um provisionador dinâmico NFS integrado (nfs-client).
  * **Continuidade da rede:** um endereço IP virtual oferece aos clientes um acesso transparente.
  * **Recuperação automática:** failover e failback automáticos.

### Preciso de um terceiro nó para o quórum? {#k3s-no-third-node}

Não. O K3s usa o MariaDB como armazenamento de dados em vez do etcd integrado, portanto não precisa de um quórum etcd de 3 nós. O SafeKit replica o MariaDB entre os dois nós e resolve o isolamento de rede com seu checker split-brain. Você pode adicionar um checker split-brain que faz ping em um elemento confiável da rede, como um roteador.

### O que acontece com os pods do nó com falha? {#k3s-pods-after-failover}

O servidor K3s no nó restante continua funcionando, porque o seu armazenamento de dados e os volumes persistentes já estão nesse nó após o failover. Ele reagenda os pods do nó com falha. Quando se torna primário, o módulo remove o outro nó do cluster, para que o Kubernetes não espere o tempo limite do nó.

### Qual classe de armazenamento meus aplicativos devem usar? {#k3s-storage-class}

A classe de armazenamento `nfs-client`, criada pelo chart nfs-subdir-external-provisioner. Os volumes criados com outra classe de armazenamento, por exemplo com o provisionador local-path do K3s, ficam no disco local de um único nó e não são replicados.

### Existe uma solução mais simples sem Kubernetes? {#k3s-simpler-without-kubernetes}

Sim. Se você não precisa da API do Kubernetes, de charts Helm nem de agendamento automático, execute seus contêineres diretamente com o [Docker](/pt-br/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/) ou o [Podman](/pt-br/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/) e o módulo genérico mirror.safe. Você implanta um módulo para cada contêiner ou grupo de contêineres, com seu próprio endereço IP virtual e seus próprios volumes replicados. Alguns contêineres são executados no servidor 1 e outros no servidor 2, portanto os dois servidores estão ativos (ativo-ativo). Cada módulo faz o failover para o outro servidor de forma independente. Não há plano de controle do Kubernetes, nem armazenamento de dados, nem camada NFS para gerenciar. Em troca, você escolhe qual servidor executa cada contêiner: não há agendamento nem escalonamento automático.

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Kubernetes K3s (k3s.safe)](/pt-br/quick-install/safekit-quick-installation-guide-with-kubernetes/)
  * [Alta disponibilidade do Docker](/pt-br/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Alta disponibilidade do Podman](/pt-br/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do KVM](/pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-br/solutions/)

{{%  insert-safekit-4-buttons-pt-br  %}}
