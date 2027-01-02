---
title: "Software de alta disponibilidade Linux: cluster de failover sem SAN"
canonical: "https://safekit.eviden.com/pt-br/solutions/linux-high-availability-software-synchronous-replication-failover/"
description: "Software de alta disponibilidade Linux para qualquer aplicação: cluster de 2 nós, replicação síncrona, IP virtual e failover automático, sem SAN nem Pacemaker."
category: "solutions"
lang: "pt-br"
topics: "O que o SafeKit protege no Linux, Como funciona o módulo mirror.safe no Linux, Como funciona o cluster mirror SafeKit para Linux?, Alta disponibilidade nativa do Linux e SafeKit, Quando o SafeKit não é a escolha certa para o Linux, Perguntas frequentes sobre alta disponibilidade do Linux, Páginas relacionadas"
hashpart: "what-safekit-protects-linux, linux-mirror-safe-module, safekit-mirror-cluster, native-linux-high-availability-vs-safekit, safekit-ha-limitations, linux-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Alta disponibilidade Linux com SafeKit: dois servidores executam aplicativos de linha de comando com replicação em tempo real e usuários conectados por um IP virtual"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Software de alta disponibilidade Linux: cluster de failover sem SAN {#linux-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit é um software de alta disponibilidade para Linux. Ele protege qualquer aplicação com um cluster mirror de dois servidores: replicação síncrona, um endereço IP virtual e failover automático, sem armazenamento compartilhado.

Se um servidor ou a aplicação falhar, o SafeKit move o endereço IP virtual e reinicia a aplicação no outro servidor, com seus dados atualizados.

</div>

![Alta disponibilidade Linux com SafeKit: dois servidores executam aplicativos de linha de comando com replicação em tempo real e usuários conectados por um IP virtual](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![Cluster mirror SafeKit para Linux: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-br/safekit-linux-app-1024.svg "w:512")

## O que o SafeKit protege no Linux {#what-safekit-protects-linux}

Sua aplicação é instalada nos dois servidores, da mesma forma. O SafeKit não replica o software da aplicação nem o sistema operacional. Ele replica apenas as pastas que mudam enquanto a aplicação está em execução, por exemplo `/var/lib/<app>`, `/etc/<app>` ou `/opt/<app>/data`:

  * os **dados** da aplicação, incluindo seus bancos de dados,
  * seus **arquivos de configuração**,
  * seus **logs** ou qualquer outra pasta que precise sobreviver a um failover.

A replicação é síncrona e em nível de byte, dentro dos arquivos. Uma gravação só é confirmada quando está nos dois servidores, portanto nenhum dado é perdido no failover (RPO = 0). As pastas permanecem onde a aplicação espera encontrá-las: você não as move para um disco compartilhado.

Os clientes se conectam à aplicação por meio de um **endereço IP virtual**. Após um failover, eles se reconectam ao mesmo endereço, sem nenhuma alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-br/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/">⚡ Guia de instalação rápida: Linux (mirror.safe) ></a>

## Como funciona o módulo mirror.safe no Linux {#linux-mirror-safe-module}

O módulo **mirror.safe** é o módulo genérico do SafeKit para qualquer aplicação Linux. Ele é fornecido com o SafeKit. É um módulo vazio que você personaliza no console web do SafeKit: ele não tem serviço nem pasta replicada predefinidos. Você informa os valores da sua aplicação, sem escrever scripts:

| Configuração | Valor |
|---|---|
| Serviços iniciados pelo SafeKit (macro SERVICES) | Vazio por padrão. Informe os nomes dos serviços systemd da sua aplicação, na ordem de inicialização, separados por vírgulas. |
| Inicialização automática no boot | O SafeKit **desativa** a inicialização automática desses serviços no boot: somente o SafeKit os inicia, no servidor primário. |
| Endereço IP virtual | Um endereço na mesma sub-rede dos dois servidores. Os clientes usam esse endereço ou um nome DNS que aponta para ele. Na nuvem, um balanceador de carga da nuvem o substitui. |
| Pastas replicadas | Vazias por padrão. Informe as pastas dos dados, da configuração e dos logs da aplicação. Elas devem existir nos dois servidores. |
| Checkers de processos | Nenhum por padrão. Adicione os processos da aplicação. Se um processo monitorado parar, o SafeKit reinicia a aplicação. |
| Scripts `start_prim` e `stop_prim` | Os mesmos dos outros módulos de aplicação: eles iniciam os serviços na ordem da lista SERVICES e os param na ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e registra o erro no log. Você pode editá-los no console web, por exemplo para executar seus próprios comandos de inicialização e de parada. |

### Proteger a aplicação inteira {#linux-application-protection}

  * **Vários serviços:** liste todos os serviços da aplicação na macro SERVICES, por exemplo um serviço de banco de dados, depois o servidor de aplicação, depois um front-end web. O SafeKit os inicia nessa ordem e faz o failover deles juntos.
  * **Aplicações que não são serviços systemd:** coloque os comandos de inicialização e de parada delas nos scripts `start_prim` e `stop_prim`.
  * **Checkers da aplicação:** além dos checkers de processos, adicione um checker TCP na porta da aplicação ou um checker personalizado: um script que você escreve para testar a aplicação, por exemplo com uma requisição HTTP ou uma consulta SQL. Quando um checker detecta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

## Como funciona o cluster mirror SafeKit para Linux? {#safekit-mirror-cluster}

  1. **Operação normal:** a aplicação é executada no servidor primário. O SafeKit replica em tempo real e de forma síncrona para o servidor secundário cada gravação nas pastas replicadas (RPO = 0).
  2. **Falha:** se o servidor primário parar, o servidor secundário detecta a falha (30 segundos por padrão). Se um checker detectar uma falha da aplicação, o SafeKit primeiro reinicia a aplicação no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e executa `start_prim`, que inicia os serviços da aplicação.
  4. **Recuperação:** a aplicação inicia como após uma queda de energia, com seus dados atualizados. Um banco de dados executa sua recuperação normal após falha (crash recovery).
  5. **Failback:** quando o primeiro servidor volta, o SafeKit ressincroniza em segundo plano apenas os dados modificados. A aplicação continua em execução durante esse tempo.

O tempo de failover é o tempo de detecção mais o tempo de inicialização da aplicação.

Para detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do Linux e SafeKit {#native-linux-high-availability-vs-safekit}

O Linux oferece ferramentas nativas de alta disponibilidade. Elas são a escolha certa em alguns casos, por exemplo para executar mais de dois nós ou para montar uma pilha de cluster personalizada. O **SafeKit** é mais simples quando você quer um único produto de 2 nós que proteja a aplicação junto com seus arquivos, sem armazenamento compartilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Pacemaker + Corosync + DRBD | Sim | 2 servidores (dispositivo de quórum recomendado) | Várias ferramentas para configurar; fencing obrigatório  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: os serviços da aplicação e suas pastas de dados; um único produto para replicação, IP virtual e failover  

DRBD é uma marca registrada da LINBIT.

## Quando o SafeKit não é a escolha certa para o Linux {#safekit-ha-limitations}

  * **Você precisa de mais de dois nós ou de scale-out da mesma aplicação:** use uma pilha de cluster ou o clustering nativo da aplicação. Um módulo mirror do SafeKit é executado em dois servidores.
  * **A aplicação não guarda dados:** várias instâncias atrás de um balanceador de carga podem ser suficientes. O SafeKit também oferece [clusters farm](/pt-br/architectures/network-load-balancing-cluster/) com balanceamento de carga para aplicações sem estado.
  * **Os dois sites estão distantes:** a replicação síncrona exige baixa latência, normalmente um tempo de ida e volta inferior a 5 ms. Com latência alta, use replicação assíncrona.
  * **Os volumes de dados são muito grandes ou contêm milhões de arquivos:** após uma falha, a ressincronização leva cerca de 3 horas por TB em uma rede de 1 Gb/s e cerca de 1 hora por TB em 10 Gb/s. Ela também leva mais tempo com mais de cerca de 1.000.000 de arquivos.
  * **Você precisa de mais de 32 módulos independentes:** um cluster SafeKit executa no máximo 32 módulos mirror.

Se você não conhece bem a aplicação, uma alternativa é a alta disponibilidade no nível da VM com o módulo [kvm.safe](/pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/): o SafeKit replica a máquina virtual inteira e faz o failover dela. O failover demora mais, porque toda a máquina virtual é reiniciada.

Veja todos os limites no [guia de instalação rápida do Linux](/pt-br/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do Linux {#linux-ha-faq}

### Preciso alterar minha aplicação? {#linux-application-changes}

Não. A aplicação permanece em suas pastas habituais. Os clientes se conectam ao endereço IP virtual em vez do endereço de um servidor.

### Posso proteger uma aplicação que não é um serviço systemd? {#linux-non-service-application}

Sim. Coloque os comandos de inicialização e de parada dela nos scripts `start_prim` e `stop_prim` do módulo, pelo console web.

### E se uma pasta replicada for um ponto de montagem? {#linux-mount-point}

Nesse caso, a configuração pode falhar. Consulte o SK-0030 na [base de conhecimento do SafeKit](https://github.com/FR-LES-SAFEKIT-DEV/safekit-packages/releases/download/v8.2/SafeKit_8.2_Knowledge_Base.pdf) para resolver o problema.

### Posso proteger várias aplicações nos mesmos dois servidores? {#linux-several-applications}

Sim. Crie um módulo mirror por aplicação, cada um com seu próprio endereço IP virtual e suas próprias pastas. Cada módulo pode ser executado em um servidor primário diferente, o que resulta em um [cluster ativo-ativo](/pt-br/architectures/active-active-cluster-real-time-replication/).

### Funciona na nuvem? {#linux-cloud}

Sim. Na AWS, no Azure ou no Google Cloud, um balanceador de carga da nuvem substitui o endereço IP virtual. Veja [alta disponibilidade na nuvem com um cluster mirror](/pt-br/solutions/cloud-high-availability-cluster-synchronous-replication-failover/).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Linux (mirror.safe)](/pt-br/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
  * [Alta disponibilidade do Windows](/pt-br/solutions/windows-high-availability-software-synchronous-replication-failover/)
  * [Balanceamento de carga e failover do Linux](/pt-br/solutions/linux-load-balancing-failover/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Heartbeat, failover e quórum em um cluster de 2 nós](/pt-br/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-br/solutions/)

{{%  insert-safekit-4-buttons-pt-br  %}}