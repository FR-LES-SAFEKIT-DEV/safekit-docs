---
title: "Alta disponibilidade do Podman sem perda de dados"
canonical: "https://safekit.eviden.com/pt-pt/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "Alta disponibilidade do Podman com o SafeKit: uma alternativa simples ao Kubernetes, com replicação síncrona, failover e ativo-ativo em 2 servidores."
category: "solutions"
lang: "pt-pt"
topics: "Como funciona o cluster mirror SafeKit sem SAN com o Podman, O que o SafeKit protege numa implementação do Podman, Como configurar o módulo mirror.safe para o Podman, Como funciona o cluster mirror SafeKit para Podman?, Comparação: SafeKit e os orquestradores de contentores (Kubernetes/Docker Swarm/Nomad), Comparação: cluster SafeKit sem SAN e HA tradicional do Podman, Comparação: SafeKit e HA de Linux de código aberto (Pacemaker/Corosync/DRBD), Quando o SafeKit não é a escolha certa para o Podman, Perguntas frequentes: como o SafeKit implementa a alta disponibilidade para Podman?, Páginas relacionadas"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-podman, what-safekit-protects-podman, podman-mirror-safe-configuration, safekit-mirror-cluster, safekit-vs-container-orchestrators, safekit-podman-comparison, safekit-vs-linux-ha-stack, safekit-ha-limitations, how-safekit-implements-podman-ha, related-pages"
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
schemaApplications: ["Podman"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Alta disponibilidade do Podman sem perda de dados {#podman-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Alta disponibilidade do Podman com o SafeKit: uma alternativa simples ao Kubernetes, com replicação síncrona, failover e ativo-ativo em 2 servidores.

</div>

![Alta disponibilidade de contentores com SafeKit: contentores replicados em tempo real entre dois servidores com failover automático](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Cluster Podman ativo-ativo do SafeKit: o contentor 1 é primário no servidor 1 e o contentor 2 no servidor 2, cada um replicado em tempo real no outro servidor](/images/pt-pt/safekit-podman-active-active-720-720.svg "w:512")

**Alta disponibilidade para contentores Podman com a arquitetura sem SAN do SafeKit.**

Pode executar vários contentores no mesmo cluster de 2 nós. Implemente o módulo **mirror.safe** várias vezes com nomes diferentes, um módulo para cada contentor ou grupo de contentores. Cada módulo tem o seu próprio endereço IP virtual, os seus próprios diretórios replicados e os seus próprios scripts de reinício.

Cada módulo replica os dados do seu contentor em tempo real e faz o failover de forma independente. O contentor 1 pode ser executado no servidor 1 enquanto o contentor 2 é executado no servidor 2: os dois servidores estão ativos e repartem a carga. É um **cluster ativo-ativo**. Se um servidor falhar, o outro servidor executa todos os contentores.

Com a consola web do SafeKit, pode mover cada módulo de um servidor para o outro para equilibrar a carga. Dimensione cada servidor para que possa executar sozinho todos os contentores após um failover. Um cluster pode executar até 32 módulos mirror.

É uma alternativa simples ao **Kubernetes** para locais com dois servidores. Tem limites claros: a repartição de carga é estática (é o utilizador que decide que servidor executa cada contentor), o cluster tem apenas 2 nós e não há agendamento nem escalamento automático de contentores. Em contrapartida, é muito mais simples de implementar e de operar: não há plano de controlo, nem quórum etcd de 3 nós, nem Ingress ou camada de armazenamento distribuído para gerir. Se precisa do Kubernetes em dois servidores, consulte [alta disponibilidade do Kubernetes K3s com apenas dois nós](</pt-pt/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>).

## Como funciona o cluster mirror SafeKit sem SAN com o Podman {#how-the-sanless-safekit-mirror-cluster-works-with-podman}

O SafeKit é uma solução de alta disponibilidade simples para contentores. Foi concebida para as organizações que consideram o **Kubernetes** pesado ou complexo demais para cargas de trabalho locais ou de edge.

O **SafeKit** oferece um **cluster de alta disponibilidade de 2 nós para Podman** no Linux, num único software. Substitui a complexa pilha de HA do Linux que tem de construir sozinho: **Corosync** para a associação dos nós, **Pacemaker** para a gestão de recursos e **DRBD** para a replicação ao nível do bloco.

O SafeKit usa replicação síncrona em tempo real e um **endereço IP virtual comutado automaticamente**. O resultado é um **cluster sem SAN**: nenhum armazenamento partilhado dispendioso é necessário. Os clientes voltam a ligar-se de forma transparente, o failover é rápido e automático, e **não há perda de dados (RPO=0)**.

  * ✅ **Alternativa ao Kubernetes:** alta disponibilidade para contentores sem a rede (Ingress, balanceadores de carga) e a orquestração do Kubernetes.
  * ✅ **Arquitetura simples:** um único software substitui o Corosync, o Pacemaker e o DRBD.
  * ✅ **Sem armazenamento partilhado:** arquitetura sem SAN com discos locais e replicação ao nível do byte.
  * ✅ **Failover automático do IP virtual (VIP):** os clientes voltam a ligar-se de forma transparente após um failover.
  * ✅ **Replicação síncrona:** nenhuma perda de dados (RPO=0) entre os dois nós.
  * ✅ **Failover e failback automáticos:** a aplicação reinicia rapidamente no outro nó, sem scripts manuais.



<a class="btn-quick-install" href="/pt-pt/quick-install/safekit-quick-installation-guide-with-podman/">⚡ Guia de instalação rápida de HA para Podman ></a>

## O que o SafeKit protege numa implementação do Podman {#what-safekit-protects-podman}

O Podman é instalado nos dois servidores. O Podman não tem daemon: cada contentor é executado como um processo normal, pelo que não há nenhum serviço de motor para fazer failover. O SafeKit replica apenas os **dados persistentes** dos seus contentores:

  * os **volumes Podman**, em `/var/lib/containers/storage/volumes/<volume>/_data` para os contentores executados pelo root,
  * as **pastas do anfitrião** montadas nos contentores (bind mounts),
  * opcionalmente, os seus **ficheiros Quadlet**, o ficheiro Compose ou os ficheiros de configuração, se os guardar numa pasta replicada.

Não replique todo o armazenamento de contentores (`/var/lib/containers/storage`): contém as imagens e o estado de cada servidor.

As **imagens** dos contentores não são replicadas. Descarregue-as nos dois servidores, ou a partir do mesmo registo, com as mesmas tags. Crie os contentores nos dois servidores sem os iniciar, por exemplo com `podman create`.

Os clientes ligam-se à aplicação através de um **endereço IP virtual**. Após um failover, voltam a ligar-se ao mesmo endereço no outro servidor.

## Como configurar o módulo mirror.safe para o Podman {#podman-mirror-safe-configuration}

O Podman utiliza o módulo genérico **mirror.safe**, fornecido com o SafeKit. Basta definir alguns valores na consola web do SafeKit:

| Definição | Valor para o Podman |
|---|---|
| Endereço IP virtual | O endereço que os clientes utilizam. Publique as portas dos contentores em todos os endereços do anfitrião (a predefinição `-p 8080:80`), para que o contentor responda no endereço IP virtual. |
| Pastas replicadas | As pastas `_data` dos volumes Podman (`podman volume inspect <volume>` indica o caminho) e as pastas do anfitrião montadas por bind mount. |
| Script `start_prim` | Inicia os contentores, por exemplo `podman start <container>`, `podman pod start <pod>` ou `systemctl start <container>.service` para um contentor definido com Quadlet. |
| Script `stop_prim` | Para-os, por exemplo `podman stop <container>`, `podman pod stop <pod>` ou `systemctl stop <container>.service`. |
| Início no arranque | Os contentores não devem iniciar no arranque: o SafeKit inicia-os apenas no servidor primário. Com o Quadlet, não adicione o contentor a um target de arranque. |
| SELinux | Se o SELinux bloquear o acesso a uma pasta montada por bind mount, inicie o contentor com `--security-opt label=disable` ou volte a etiquetar a pasta com a opção `:Z` nos dois servidores. |

O SafeKit executa `start_prim` no servidor primário e `stop_prim` antes de um failover ou de um switchover. Pode colocar qualquer comando nestes scripts, por exemplo para iniciar vários contentores ou pods por uma determinada ordem.

**Contentores rootless:** os volumes de um utilizador encontram-se em `~/.local/share/containers/storage/volumes/`. Replique estas pastas e inicie os contentores como esse utilizador em `start_prim`, por exemplo com `runuser -l <user> -c "podman start <container>"`.

### Proteger a aplicação executada nos contentores {#podman-application-checkers}

  * **Um módulo por aplicação:** coloque os contentores ou o pod de uma aplicação (por exemplo, um servidor web e a respetiva base de dados) no mesmo módulo, com os respetivos volumes. O SafeKit inicia-os, para-os e faz o failover dos mesmos em conjunto.
  * **Checkers da aplicação:** adicione um checker TCP no endereço IP virtual e na porta da aplicação, ou um checker personalizado: um script que testa a aplicação, por exemplo com um pedido HTTP ou uma consulta SQL, ou que verifica com `podman ps` se o contentor está em execução. Quando um checker deteta uma falha, o SafeKit reinicia os contentores no mesmo servidor ou faz o failover dos mesmos para o outro servidor.

## Como funciona o cluster mirror SafeKit para Podman? {#safekit-mirror-cluster}

  1. **Funcionamento normal:** os contentores são executados no servidor primário. O SafeKit replica em tempo real e de forma síncrona para o servidor secundário cada escrita nos respetivos volumes e pastas (RPO = 0).
  2. **Falha:** se o servidor primário parar, o servidor secundário deteta a falha (30 segundos por predefinição). Se um checker detetar uma falha da aplicação, o SafeKit começa por reiniciar os contentores no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e executa `start_prim`. Os contentores são iniciados a partir dos seus volumes atualizados.
  4. **Recuperação:** as aplicações dos contentores arrancam como após uma falha de energia. Como cada escrita foi replicada de forma síncrona, nenhum dado confirmado é perdido.
  5. **Failback:** quando o primeiro servidor regressa, o SafeKit ressincroniza em segundo plano apenas os dados modificados. Os contentores continuam em execução durante esse período.

O tempo de failover é o tempo de deteção mais o tempo de arranque dos contentores.

Para mais detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Comparação: SafeKit e os orquestradores de contentores (Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

Critério | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
Número mínimo de nós para HA | 2 | 3 nós de plano de controlo (quórum etcd) | 3 managers (quórum Raft) | 3 servidores (quórum Raft)  
Replicação de dados persistentes | Integrada: replicação síncrona | Camada de armazenamento separada: SAN/NAS ou armazenamento distribuído (CSI) | Armazenamento externo (plugins de volume ou CSI) | Armazenamento externo (plugins CSI)  
Repartição de carga | Estática: é o utilizador que escolhe o servidor de cada contentor | Agendamento e escalamento automáticos | Agendamento automático de serviços replicados | Agendamento automático  
Implementação e operação | Simples: um único produto e uma consola web | Complexa: plano de controlo, rede e armazenamento para gerir | Mais simples do que o Kubernetes | Mais simples do que o Kubernetes  

Kubernetes é uma marca registada da The Linux Foundation. Docker e Docker Swarm são marcas da Docker, Inc. HashiCorp e Nomad são marcas da HashiCorp, Inc. DRBD é uma marca registada da LINBIT.

## Comparação: cluster SafeKit sem SAN e HA tradicional do Podman {#safekit-podman-comparison}

Funcionalidade | HA tradicional (Kubernetes / armazenamento partilhado) | SafeKit (mirror sem SAN)  
---|---|---  
Arquitetura de armazenamento | Requer um **SAN ou NAS** dispendioso (disco partilhado) | Sem partilha: apenas discos locais  
Tipo de replicação | Frequentemente ao nível do bloco (complexa de configurar) | Replicação de ficheiros ao nível do byte (transparente)  
Consistência dos dados | Depende da confiabilidade do armazenamento externo | Replicação síncrona (RPO=0)  
Configuração de rede | Complexa (balanceadores de carga, Ingress, etc.) | Failover automático do IP virtual (VIP)  
Conhecimentos necessários | Especialista (Kubernetes e clustering) | Simples: nenhum conhecimento especial necessário  
Failback | Ressincronização manual ou complexa | Ressincronização automática dos dados modificados  
  
## Comparação: SafeKit e HA de Linux de código aberto (Pacemaker/Corosync/DRBD) {#safekit-vs-linux-ha-stack}

Funcionalidade | Pilha de HA do Linux (Pacemaker + Corosync + DRBD) | SafeKit (mirror sem SAN)  
---|---|---  
Arquitetura | Modular: 3 ou mais ferramentas e módulos do kernel distintos para gerir. | Tudo em um: um único software para replicação e failover.  
Nível de replicação | Nível de bloco (DRBD): replica a partição ou o volume de disco inteiro. | Nível de byte (SafeKit): replica apenas os dados modificados dentro dos ficheiros.  
Configuração | Complexa: é necessário dominar a linha de comando para programar restrições de ordem (IP virtual, montagens), scripts de recuperação e regras de quórum/fencing. | Simples: consola web e módulos de aplicações prontos para uso.  
Fencing (STONITH) | Obrigatório para evitar a corrupção de dados: o STONITH (Shoot The Other Node In The Head) desliga ou reinicia o servidor com falha através de um dispositivo de fencing, como a placa de gestão do servidor (IPMI/iDRAC/iLO), um watchdog com SBD ou uma API de nuvem. | Por software: [resolução de split brain sem hardware adicional.](</pt-pt/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
Failback | Manual e técnico: risco de divergência de dados ou de split brain durante a ressincronização. | Automático e transparente: ressincronização em segundo plano e failback seguro.  
Manutenção | São necessários conhecimentos especializados para atualizar e diagnosticar cada componente. | Fácil de manter pelos administradores de sistemas com a consola web.  

## Quando o SafeKit não é a escolha certa para o Podman {#safekit-ha-limitations}

  * **Precisa de agendamento automático, de escalamento ou de mais de dois nós:** utilize um orquestrador como o Kubernetes. Com o SafeKit, é o utilizador que escolhe que servidor executa cada grupo de contentores.
  * **Os contentores não têm estado (stateless):** se não guardam dados, várias instâncias atrás de um balanceador de carga podem ser suficientes. O SafeKit também oferece [clusters farm](/pt-pt/architectures/network-load-balancing-cluster/) com balanceamento de carga para aplicações sem estado.
  * **Os dois sites estão muito afastados:** a replicação síncrona exige uma latência baixa, normalmente um tempo de ida e volta inferior a 5 ms. Com uma latência elevada, utilize uma replicação assíncrona.
  * **Os volumes de dados são muito grandes ou contêm milhões de ficheiros:** após uma falha, a ressincronização demora cerca de 3 horas por TB numa rede de 1 Gb/s e cerca de 1 hora por TB a 10 Gb/s. Também demora mais com mais de cerca de 1 000 000 de ficheiros.
  * **Precisa de mais de 32 módulos independentes:** um cluster SafeKit executa no máximo 32 módulos mirror.

Consulte todos os limites no [guia de instalação rápida do Podman](/pt-pt/quick-install/safekit-quick-installation-guide-with-podman/#safekit-ha-limitations).

## Perguntas frequentes: como o SafeKit implementa a alta disponibilidade para Podman? {#how-safekit-implements-podman-ha}

### Como obter alta disponibilidade para Podman em dois servidores? {#how-can-i-achieve-high-availability-for-podman-on-two-servers}

O **SafeKit** oferece alta disponibilidade entre dois servidores redundantes, sem disco partilhado. Configura a **replicação em tempo real** dos diretórios que contêm os dados persistentes dos contentores. Se um servidor falhar, o SafeKit faz o failover automaticamente e reinicia os contentores no outro servidor em poucos segundos.

### Como funciona o failover de rede automático para contentores Podman? {#how-does-automatic-network-failover-work-for-podman-containers}

O SafeKit usa um **endereço IP virtual (VIP) comutado automaticamente**. Os clientes ligam-se a este endereço único. Se o servidor primário falhar, o SafeKit move o IP virtual para o outro servidor com um **ARP gratuito**. Os clientes voltam então a ligar-se de forma transparente ao mesmo endereço IP, no servidor onde a aplicação foi reiniciada.

### O que é um cluster «sem SAN» para Podman? {#what-is-a-sanless-cluster-for-podman}

Um **cluster sem SAN** oferece alta disponibilidade sem uma rede de armazenamento (SAN) ou um armazenamento conectado à rede (NAS) dispendiosos. O **SafeKit** usa a **replicação síncrona** para copiar os dados entre os discos locais dos dois servidores. O armazenamento partilhado deixa de ser um ponto único de falha, e o **objetivo de ponto de recuperação (RPO) é zero**: nenhum dado é perdido durante um failover.

### É possível configurar um cluster Podman sem conhecimentos de Kubernetes? {#is-it-possible-to-set-up-a-podman-cluster-without-kubernetes-skills}

Sim. Este artigo explica como [configurar rapidamente um cluster Podman](</pt-pt/quick-install/safekit-quick-installation-guide-with-podman/>) sem conhecimentos de clustering e sem Kubernetes. Os **scripts de reinício** do SafeKit iniciam e param os contentores automaticamente. Esta solução é muito mais simples de implementar e manter do que o Kubernetes.

### Como a replicação do SafeKit difere das soluções ao nível do bloco como o DRBD? {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-podman}

A maioria das soluções sem SAN, como o DRBD, usa a **replicação ao nível do bloco**. O **SafeKit** usa a **replicação ao nível do ficheiro**. Isso é transparente para a aplicação: não precisa mover os dados para um novo volume de disco replicado. Basta configurar as pastas existentes da aplicação a replicar, mesmo no **disco do sistema**. A alta disponibilidade é implementada onde a aplicação já está instalada, sem reconfiguração dos discos e sem alteração da aplicação.

### O SafeKit pode oferecer alta disponibilidade para outras aplicações? {#can-safekit-provide-high-availability-for-applications-beyond-podman}

Sim. O **SafeKit** é um software de alta disponibilidade genérico para **Windows e Linux**. Oferece **replicação em tempo real e failover automático** para qualquer diretório, serviço ou base de dados. Suporta muitas tecnologias: **máquinas virtuais Hyper-V e KVM**, **Podman**, **K3s** e **aplicações na cloud**. O SafeKit protege cargas de trabalho críticas em qualquer ambiente de TI, sem hardware especial.

### Posso executar vários contentores Podman num cluster ativo-ativo? {#can-i-run-several-podman-containers-in-an-active-active-cluster}

Sim. Implemente um módulo **mirror.safe** para cada contentor, com um nome diferente. Cada módulo replica e reinicia o seu contentor de forma independente, com o seu próprio endereço IP virtual. Alguns contentores são executados no servidor 1 e outros no servidor 2, pelo que os dois servidores estão ativos. Com a consola do SafeKit, pode mover cada contentor de um servidor para o outro para equilibrar a carga.

### O SafeKit funciona com o Podman rootless? {#podman-rootless}

Sim. Replique os volumes guardados na pasta pessoal do utilizador e inicie os contentores como esse utilizador no script `start_prim`. O utilizador e a respetiva configuração têm de existir nos dois servidores.

### Posso utilizar o Quadlet e o systemd para gerir os contentores? {#podman-quadlet-systemd}

Sim. Defina os contentores com ficheiros Quadlet nos dois servidores, sem os ativar no arranque. Em seguida, coloque o `systemctl start` e o `systemctl stop` dos serviços gerados em `start_prim` e `stop_prim`.

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Podman (mirror.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-with-podman/)
  * [Alta disponibilidade do Docker](/pt-pt/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Alta disponibilidade do Kubernetes K3s com dois nós](/pt-pt/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do KVM](/pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-pt/solutions/)

{{%  insert-safekit-4-buttons-pt-pt  %}}
