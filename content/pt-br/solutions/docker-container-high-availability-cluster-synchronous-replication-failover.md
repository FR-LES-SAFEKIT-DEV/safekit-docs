---
title: "Alta disponibilidade do Docker sem perda de dados"
canonical: "https://safekit.eviden.com/pt-br/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/"
description: "Alta disponibilidade do Docker com SafeKit: replicação síncrona dos volumes e failover automático dos contêineres em 2 servidores, sem Kubernetes, Swarm ou SAN."
category: "solutions"
lang: "pt-br"
topics: "Como o cluster mirror SafeKit sem SAN funciona com o Docker, O que o SafeKit protege em uma implantação do Docker, Como configurar o módulo mirror.safe para Docker, Como funciona o cluster mirror SafeKit para Docker?, Comparação: SafeKit e os orquestradores de contêineres (Kubernetes/Docker Swarm/Nomad), Comparação: cluster SafeKit sem SAN e HA tradicional do Docker, Comparação: SafeKit e HA de Linux de código aberto (Pacemaker/Corosync/DRBD), Quando o SafeKit não é a escolha certa para o Docker, Perguntas frequentes: como o SafeKit implementa a alta disponibilidade para Docker?, Páginas relacionadas"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-docker, what-safekit-protects-docker, docker-mirror-safe-configuration, safekit-mirror-cluster, safekit-vs-container-orchestrators, safekit-docker-comparison, safekit-vs-linux-ha-stack, safekit-ha-limitations, how-safekit-implements-docker-ha, related-pages"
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
schemaApplications: ["Docker"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Alta disponibilidade do Docker sem perda de dados {#docker-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Alta disponibilidade do Docker com SafeKit: uma alternativa simples ao Kubernetes, com replicação síncrona, failover e ativo-ativo em 2 servidores.

</div>

![Alta disponibilidade de contêineres com SafeKit: contêineres replicados em tempo real entre dois servidores com failover automático](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Cluster Docker ativo-ativo do SafeKit: o contêiner 1 é primário no servidor 1 e o contêiner 2 no servidor 2, cada um replicado em tempo real no outro servidor](/images/pt-br/safekit-docker-active-active-720-720.svg "w:512")

**Alta disponibilidade para contêineres Docker com a arquitetura sem SAN do SafeKit.**

Você pode executar vários contêineres no mesmo cluster de 2 nós. Implante o módulo **mirror.safe** várias vezes com nomes diferentes, um módulo para cada contêiner ou grupo de contêineres. Cada módulo tem seu próprio endereço IP virtual, seus próprios diretórios replicados e seus próprios scripts de reinicialização.

Cada módulo replica os dados do seu contêiner em tempo real e faz o failover de forma independente. O contêiner 1 pode ser executado no servidor 1 enquanto o contêiner 2 é executado no servidor 2: os dois servidores estão ativos e dividem a carga. É um **cluster ativo-ativo**. Se um servidor falhar, o outro servidor executa todos os contêineres.

Com o console web do SafeKit, você pode mover cada módulo de um servidor para o outro para equilibrar a carga. Dimensione cada servidor para que ele possa executar sozinho todos os contêineres após um failover. Um cluster pode executar até 32 módulos mirror.

É uma alternativa simples ao **Kubernetes** para locais com dois servidores. Ela tem limites claros: a divisão de carga é estática (você decide qual servidor executa cada contêiner), o cluster tem apenas 2 nós e não há agendamento nem escalonamento automático de contêineres. Em troca, é muito mais simples de implantar e operar: não há plano de controle, nem quórum etcd de 3 nós, nem Ingress ou camada de armazenamento distribuído para gerenciar. Se você precisa do Kubernetes em dois servidores, consulte [alta disponibilidade do Kubernetes K3s com apenas dois nós](</pt-br/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>).

## Como o cluster mirror SafeKit sem SAN funciona com o Docker {#how-the-sanless-safekit-mirror-cluster-works-with-docker}

O SafeKit é uma solução de alta disponibilidade simples para contêineres. Ele foi criado para as organizações que consideram o **Kubernetes** pesado ou complexo demais para cargas de trabalho locais ou de edge.

O **SafeKit** oferece um **cluster de alta disponibilidade de 2 nós para Docker** no Linux, em um único software. Ele substitui a complexa pilha de HA do Linux que você precisa montar sozinho: **Corosync** para a associação dos nós, **Pacemaker** para o gerenciamento de recursos e **DRBD** para a replicação em nível de bloco.

O SafeKit usa replicação síncrona em tempo real e um **endereço IP virtual comutado automaticamente**. O resultado é um **cluster sem SAN**: nenhum armazenamento compartilhado caro é necessário. Os clientes se reconectam de forma transparente, o failover é rápido e automático, e **não há perda de dados (RPO=0)**.

  * ✅ **Alternativa ao Kubernetes:** alta disponibilidade para contêineres sem a rede (Ingress, balanceadores de carga) e a orquestração do Kubernetes.
  * ✅ **Arquitetura simples:** um único software substitui o Corosync, o Pacemaker e o DRBD.
  * ✅ **Sem armazenamento compartilhado:** arquitetura sem SAN com discos locais e replicação em nível de byte.
  * ✅ **Failover automático do IP virtual (VIP):** os clientes se reconectam de forma transparente após um failover.
  * ✅ **Replicação síncrona:** nenhuma perda de dados (RPO=0) entre os dois nós.
  * ✅ **Failover e failback automáticos:** o aplicativo reinicia rapidamente no outro nó, sem scripts manuais.



<a class="btn-quick-install" href="/pt-br/quick-install/safekit-quick-installation-guide-with-docker/">⚡ Guia de instalação rápida de HA para Docker ></a>

## O que o SafeKit protege em uma implantação do Docker {#what-safekit-protects-docker}

O Docker Engine está instalado e em execução nos dois servidores. O SafeKit não replica o próprio Docker. Ele replica apenas os **dados persistentes** dos seus contêineres:

  * os **volumes Docker** usados pelos contêineres, por padrão em `/var/lib/docker/volumes/<volume>/_data`,
  * as **pastas do host** montadas nos contêineres (bind mounts),
  * opcionalmente, o seu **arquivo Compose** e os arquivos de configuração, se você os mantiver em uma pasta replicada.

Não replique a pasta `/var/lib/docker` inteira: ela contém o estado do Docker Engine, que é executado nos dois servidores.

As **imagens** dos contêineres não são replicadas. Baixe-as nos dois servidores, ou do mesmo registro, com as mesmas tags. Crie os contêineres nos dois servidores sem iniciá-los, por exemplo com `docker compose up --no-start` ou `docker create`.

Os clientes se conectam ao aplicativo por meio de um **endereço IP virtual**. Após um failover, eles se reconectam ao mesmo endereço no outro servidor.

## Como configurar o módulo mirror.safe para Docker {#docker-mirror-safe-configuration}

O Docker usa o módulo genérico **mirror.safe**, fornecido com o SafeKit. Você define alguns valores no console web do SafeKit:

| Configuração | Valor para Docker |
|---|---|
| Endereço IP virtual | O endereço que os clientes usam. Publique as portas dos contêineres em todos os endereços do host (o padrão `-p 8080:80`), para que o contêiner responda no endereço IP virtual. |
| Pastas replicadas | As pastas `_data` dos volumes Docker (`docker volume inspect <volume>` fornece o caminho) e as pastas do host montadas por bind mount. |
| Script `start_prim` | Inicia os contêineres, por exemplo `docker compose -f /opt/app/compose.yaml start` ou `docker start <container>`. |
| Script `stop_prim` | Para os contêineres, por exemplo `docker compose -f /opt/app/compose.yaml stop` ou `docker stop <container>`. |
| Política de reinicialização | Use a política de reinicialização `no` (o padrão) para esses contêineres. O Docker não deve iniciá-los no boot: o SafeKit os inicia apenas no servidor primário. |
| Docker Engine | O serviço `docker` permanece habilitado e em execução nos dois servidores. Ele não faz parte do failover. |

O SafeKit executa `start_prim` no servidor primário e `stop_prim` antes de um failover ou de um switchover. Você pode colocar qualquer comando nesses scripts, por exemplo para iniciar vários contêineres em uma ordem definida.

### Proteger o aplicativo executado nos contêineres {#docker-application-checkers}

  * **Um módulo por aplicativo:** coloque os contêineres de um mesmo aplicativo (por exemplo um servidor web e seu banco de dados) no mesmo módulo, com seus volumes. O SafeKit os inicia, os para e faz o failover deles juntos.
  * **Checkers do aplicativo:** adicione um checker TCP no endereço IP virtual e na porta do aplicativo, ou um checker personalizado: um script que testa o aplicativo, por exemplo com uma requisição HTTP ou uma consulta SQL, ou que verifica com `docker ps` se o contêiner está em execução. Quando um checker detecta uma falha, o SafeKit reinicia os contêineres no mesmo servidor ou faz o failover deles para o outro servidor.

## Como funciona o cluster mirror SafeKit para Docker? {#safekit-mirror-cluster}

  1. **Operação normal:** os contêineres são executados no servidor primário. O SafeKit replica em tempo real e de forma síncrona para o servidor secundário cada gravação nos volumes e pastas dos contêineres (RPO = 0).
  2. **Falha:** se o servidor primário parar, o servidor secundário detecta a falha (30 segundos por padrão). Se um checker detectar uma falha do aplicativo, o SafeKit primeiro reinicia os contêineres no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e executa `start_prim`. Os contêineres iniciam a partir dos seus volumes atualizados.
  4. **Recuperação:** os aplicativos nos contêineres iniciam como após uma queda de energia. Como todas as gravações foram replicadas de forma síncrona, nenhum dado com commit é perdido.
  5. **Failback:** quando o primeiro servidor volta, o SafeKit ressincroniza em segundo plano apenas os dados modificados. Os contêineres continuam em execução durante esse tempo.

O tempo de failover é o tempo de detecção mais o tempo de inicialização dos contêineres.

Para detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Comparação: SafeKit e os orquestradores de contêineres (Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

Critério | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
Número mínimo de nós para HA | 2 | 3 nós de plano de controle (quórum etcd) | 3 managers (quórum Raft) | 3 servidores (quórum Raft)  
Replicação de dados persistentes | Integrada: replicação síncrona | Camada de armazenamento separada: SAN/NAS ou armazenamento distribuído (CSI) | Armazenamento externo (plugins de volume ou CSI) | Armazenamento externo (plugins CSI)  
Divisão de carga | Estática: você escolhe o servidor de cada contêiner | Agendamento e escalonamento automáticos | Agendamento automático de serviços replicados | Agendamento automático  
Implantação e operação | Simples: um único produto e um console web | Complexa: plano de controle, rede e armazenamento para gerenciar | Mais simples que o Kubernetes | Mais simples que o Kubernetes  

Kubernetes é uma marca registrada da The Linux Foundation. Docker e Docker Swarm são marcas da Docker, Inc. HashiCorp e Nomad são marcas da HashiCorp, Inc. DRBD é uma marca registrada da LINBIT.

## Comparação: cluster SafeKit sem SAN e HA tradicional do Docker {#safekit-docker-comparison}

Recurso | HA tradicional (Kubernetes / armazenamento compartilhado) | SafeKit (mirror sem SAN)  
---|---|---  
Arquitetura de armazenamento | Requer um **SAN ou NAS** caro (disco compartilhado) | Sem compartilhamento: apenas discos locais  
Tipo de replicação | Muitas vezes em nível de bloco (complexa de configurar) | Replicação de arquivos em nível de byte (transparente)  
Consistência dos dados | Depende da confiabilidade do armazenamento externo | Replicação síncrona (RPO=0)  
Configuração de rede | Complexa (balanceadores de carga, Ingress etc.) | Failover automático do IP virtual (VIP)  
Conhecimentos necessários | Especialista (Kubernetes e clustering) | Simples: nenhum conhecimento especial necessário  
Failback | Ressincronização manual ou complexa | Ressincronização automática dos dados modificados  
  
## Comparação: SafeKit e HA de Linux de código aberto (Pacemaker/Corosync/DRBD) {#safekit-vs-linux-ha-stack}

Recurso | Pilha de HA do Linux (Pacemaker + Corosync + DRBD) | SafeKit (mirror sem SAN)  
---|---|---  
Arquitetura | Modular: 3 ou mais ferramentas e módulos do kernel distintos para gerenciar. | Tudo em um: um único software para replicação e failover.  
Nível de replicação | Nível de bloco (DRBD): replica a partição ou o volume de disco inteiro. | Nível de byte (SafeKit): replica apenas os dados modificados dentro dos arquivos.  
Configuração | Complexa: é preciso dominar a linha de comando para programar restrições de ordem (IP virtual, montagens), scripts de recuperação e regras de quórum/fencing. | Simples: console web e módulos de aplicativos prontos para uso.  
Fencing (STONITH) | Obrigatório para evitar a corrupção de dados: o STONITH (Shoot The Other Node In The Head) desliga ou reinicia o servidor com falha por meio de um dispositivo de fencing, como a placa de gerenciamento do servidor (IPMI/iDRAC/iLO), um watchdog com SBD ou uma API de nuvem. | Por software: [resolução de split brain sem hardware adicional.](</pt-br/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
Failback | Manual e técnico: risco de divergência de dados ou de split brain durante a ressincronização. | Automático e transparente: ressincronização em segundo plano e failback seguro.  
Manutenção | São necessários conhecimentos especializados para atualizar e diagnosticar cada componente. | Fácil de manter pelos administradores de sistemas com o console web.  

## Quando o SafeKit não é a escolha certa para o Docker {#safekit-ha-limitations}

  * **Você precisa de agendamento automático, escalonamento ou mais de dois nós:** use um orquestrador como o Kubernetes ou o Docker Swarm. Com o SafeKit, você escolhe qual servidor executa cada grupo de contêineres.
  * **Os contêineres são sem estado:** se eles não guardam dados, várias instâncias atrás de um balanceador de carga podem ser suficientes. O SafeKit também oferece [clusters farm](/pt-br/architectures/network-load-balancing-cluster/) com balanceamento de carga para aplicativos sem estado.
  * **Os dois sites estão distantes:** a replicação síncrona exige baixa latência, normalmente um tempo de ida e volta inferior a 5 ms. Com latência alta, use replicação assíncrona.
  * **Os volumes de dados são muito grandes ou contêm milhões de arquivos:** após uma falha, a ressincronização leva cerca de 3 horas por TB em uma rede de 1 Gb/s e cerca de 1 hora por TB em 10 Gb/s. Ela também leva mais tempo com mais de cerca de 1.000.000 de arquivos.
  * **Você precisa de mais de 32 módulos independentes:** um cluster SafeKit executa no máximo 32 módulos mirror.

Veja todos os limites no [guia de instalação rápida do Docker](/pt-br/quick-install/safekit-quick-installation-guide-with-docker/#safekit-ha-limitations).

## Perguntas frequentes: como o SafeKit implementa a alta disponibilidade para Docker? {#how-safekit-implements-docker-ha}

### Como obter alta disponibilidade para Docker em dois servidores? {#how-can-i-achieve-high-availability-for-docker-on-two-servers}

O **SafeKit** oferece alta disponibilidade entre dois servidores redundantes, sem disco compartilhado. Você configura a **replicação em tempo real** dos diretórios que contêm os dados persistentes dos contêineres. Se um servidor falhar, o SafeKit faz o failover automaticamente e reinicia os contêineres no outro servidor em poucos segundos.

### Como funciona o failover de rede automático para contêineres Docker? {#how-does-automatic-network-failover-work-for-docker-containers}

O SafeKit usa um **endereço IP virtual (VIP) comutado automaticamente**. Os clientes se conectam a esse endereço único. Se o servidor primário falhar, o SafeKit move o IP virtual para o outro servidor com um **ARP gratuito**. Os clientes então se reconectam de forma transparente ao mesmo endereço IP, no servidor onde o aplicativo foi reiniciado.

### O que é um cluster “sem SAN” para Docker? {#what-is-a-sanless-cluster-for-docker}

Um **cluster sem SAN** oferece alta disponibilidade sem uma rede de armazenamento (SAN) ou um armazenamento conectado à rede (NAS) caros. O **SafeKit** usa a **replicação síncrona** para copiar os dados entre os discos locais dos dois servidores. O armazenamento compartilhado deixa de ser um ponto único de falha, e o **objetivo de ponto de recuperação (RPO) é zero**: nenhum dado é perdido durante um failover.

### É possível configurar um cluster Docker sem conhecimentos de Kubernetes? {#is-it-possible-to-set-up-a-docker-cluster-without-kubernetes-skills}

Sim. Este artigo explica como [configurar rapidamente um cluster Docker](</pt-br/quick-install/safekit-quick-installation-guide-with-docker/>) sem conhecimentos de clustering e sem Kubernetes. Os **scripts de reinicialização** do SafeKit iniciam e param os contêineres automaticamente. Essa solução é muito mais simples de implantar e manter do que o Kubernetes.

### Como a replicação do SafeKit difere das soluções em nível de bloco como o DRBD? {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-docker}

A maioria das soluções sem SAN, como o DRBD, usa a **replicação em nível de bloco**. O **SafeKit** usa a **replicação em nível de arquivo**. Isso é transparente para o aplicativo: você não precisa mover os dados para um novo volume de disco replicado. Basta configurar as pastas existentes do aplicativo a replicar, mesmo no **disco do sistema**. A alta disponibilidade é implementada onde o aplicativo já está instalado, sem reconfiguração dos discos e sem alteração do aplicativo.

### O SafeKit pode oferecer alta disponibilidade para outros aplicativos? {#can-safekit-provide-high-availability-for-applications-beyond-docker}

Sim. O **SafeKit** é um software de alta disponibilidade genérico para **Windows e Linux**. Ele oferece **replicação em tempo real e failover automático** para qualquer diretório, serviço ou banco de dados. Ele oferece suporte a muitas tecnologias: **máquinas virtuais Hyper-V e KVM**, **Docker**, **K3s** e **aplicativos em nuvem**. O SafeKit protege cargas de trabalho críticas em qualquer ambiente de TI, sem hardware especial.

### Posso executar vários contêineres Docker em um cluster ativo-ativo? {#can-i-run-several-docker-containers-in-an-active-active-cluster}

Sim. Implante um módulo **mirror.safe** para cada contêiner, com um nome diferente. Cada módulo replica e reinicia seu contêiner de forma independente, com seu próprio endereço IP virtual. Alguns contêineres são executados no servidor 1 e outros no servidor 2, portanto os dois servidores estão ativos. Com o console do SafeKit, você pode mover cada contêiner de um servidor para o outro para equilibrar a carga.

### Quais dados do Docker devem ser replicados? {#docker-which-data-to-replicate}

Apenas os dados persistentes dos contêineres: as pastas `_data` dos seus volumes Docker e as pastas do host montadas neles. As imagens, as definições dos contêineres e o estado do Docker Engine permanecem em cada servidor.

### Posso usar o Docker Compose? {#docker-compose}

Sim. Crie o aplicativo nos dois servidores com `docker compose up --no-start`. Depois, coloque `docker compose start` em `start_prim` e `docker compose stop` em `stop_prim`. Replique os volumes do arquivo Compose.

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Docker (mirror.safe)](/pt-br/quick-install/safekit-quick-installation-guide-with-docker/)
  * [Alta disponibilidade do Podman](/pt-br/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [Alta disponibilidade do Kubernetes K3s com dois nós](/pt-br/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do KVM](/pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-br/solutions/)

{{%  insert-safekit-4-buttons-pt-br  %}}
