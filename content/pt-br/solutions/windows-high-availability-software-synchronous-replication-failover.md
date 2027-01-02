---
title: "Software de alta disponibilidade Windows: cluster de failover sem SAN"
canonical: "https://safekit.eviden.com/pt-br/solutions/windows-high-availability-software-synchronous-replication-failover/"
description: "Software de alta disponibilidade Windows para qualquer aplicação: cluster de 2 nós, replicação síncrona, IP virtual e failover automático, sem SAN nem AD."
category: "solutions"
lang: "pt-br"
topics: "O que o SafeKit protege no Windows, Como funciona o módulo mirror.safe no Windows, Como funciona o cluster mirror SafeKit para Windows?, Alta disponibilidade nativa do Windows e SafeKit, Quando o SafeKit não é a escolha certa para o Windows, Perguntas frequentes sobre alta disponibilidade do Windows, Páginas relacionadas"
hashpart: "what-safekit-protects-windows, windows-mirror-safe-module, safekit-mirror-cluster, native-windows-high-availability-vs-safekit, safekit-ha-limitations, windows-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Alta disponibilidade Windows com SafeKit: dois servidores executam aplicativos de desktop com replicação em tempo real e usuários conectados por um IP virtual"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
---

# Software de alta disponibilidade Windows: cluster de failover sem SAN {#windows-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit é um software de alta disponibilidade para Windows. Ele protege qualquer aplicação com um cluster mirror de dois servidores: replicação síncrona, um endereço IP virtual e failover automático, sem armazenamento compartilhado.

Se um servidor ou a aplicação falhar, o SafeKit move o endereço IP virtual e reinicia a aplicação no outro servidor, com seus dados atualizados.

</div>

![Alta disponibilidade Windows com SafeKit: dois servidores executam aplicativos de desktop com replicação em tempo real e usuários conectados por um IP virtual](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![Cluster mirror SafeKit para Windows: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-br/safekit-windows-app-1024.svg "w:512")

## O que o SafeKit protege no Windows {#what-safekit-protects-windows}

Sua aplicação é instalada nos dois servidores, da mesma forma. O SafeKit não replica o software da aplicação nem o sistema operacional. Ele replica apenas as pastas que mudam enquanto a aplicação está em execução, por exemplo `C:\ProgramData\<app>` ou `D:\<app>\data`, mesmo no disco do sistema:

  * os **dados** da aplicação, incluindo seus bancos de dados,
  * seus **arquivos de configuração**,
  * seus **logs** ou qualquer outra pasta que precise sobreviver a um failover.

A replicação é síncrona e em nível de byte, dentro dos arquivos. Uma gravação só é confirmada quando está nos dois servidores, portanto nenhum dado é perdido no failover (RPO = 0). As pastas permanecem onde a aplicação espera encontrá-las: você não as move para um disco compartilhado.

Os clientes se conectam à aplicação por meio de um **endereço IP virtual**. Após um failover, eles se reconectam ao mesmo endereço, sem nenhuma alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-br/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/">⚡ Guia de instalação rápida: Windows (mirror.safe) ></a>

## Como funciona o módulo mirror.safe no Windows {#windows-mirror-safe-module}

O módulo **mirror.safe** é o módulo genérico do SafeKit para qualquer aplicação Windows. Ele é fornecido com o SafeKit. É um módulo vazio que você personaliza no console web do SafeKit: ele não tem serviço nem pasta replicada predefinidos. Você informa os valores da sua aplicação, sem escrever scripts:

| Configuração | Valor |
|---|---|
| Serviços iniciados pelo SafeKit (macro SERVICES) | Vazio por padrão. Informe os nomes dos serviços Windows da sua aplicação, na ordem de inicialização, separados por vírgulas. |
| Inicialização automática no boot | O SafeKit define esses serviços como **Manual**: somente o SafeKit os inicia, no servidor primário. |
| Endereço IP virtual | Um endereço na mesma sub-rede dos dois servidores. Os clientes usam esse endereço ou um nome DNS que aponta para ele. Na nuvem, um balanceador de carga da nuvem o substitui. |
| Pastas replicadas | Vazias por padrão. Informe as pastas dos dados, da configuração e dos logs da aplicação, mesmo no disco do sistema. Elas devem existir nos dois servidores. |
| Checkers de processos | Nenhum por padrão. Adicione os processos da aplicação, por exemplo `myapp.exe`. Se um processo monitorado parar, o SafeKit reinicia a aplicação. |
| Scripts `start_prim.ps1` e `stop_prim.ps1` | Os mesmos dos outros módulos de aplicação: eles iniciam os serviços na ordem da lista SERVICES e os param na ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e registra o erro no log. Você pode editá-los no console web. |

### Proteger a aplicação inteira {#windows-application-protection}

  * **Vários serviços:** liste todos os serviços da aplicação na macro SERVICES, por exemplo um serviço de banco de dados, depois o servidor de aplicação, depois um front-end web. O SafeKit os inicia nessa ordem e faz o failover deles juntos.
  * **Aplicações que não são serviços Windows:** coloque os comandos de inicialização e de parada delas nos scripts `start_prim` e `stop_prim`.
  * **Checkers da aplicação:** além dos checkers de processos, adicione um checker TCP na porta da aplicação ou um checker personalizado: um script que você escreve para testar a aplicação, por exemplo com uma requisição HTTP ou uma consulta SQL. Quando um checker detecta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

## Como funciona o cluster mirror SafeKit para Windows? {#safekit-mirror-cluster}

  1. **Operação normal:** a aplicação é executada no servidor primário. O SafeKit replica em tempo real e de forma síncrona para o servidor secundário cada gravação nas pastas replicadas (RPO = 0).
  2. **Falha:** se o servidor primário parar, o servidor secundário detecta a falha (30 segundos por padrão). Se um checker detectar uma falha da aplicação, o SafeKit primeiro reinicia a aplicação no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e executa `start_prim`, que inicia os serviços da aplicação.
  4. **Recuperação:** a aplicação inicia como após uma queda de energia, com seus dados atualizados. Um banco de dados executa sua recuperação normal após falha (crash recovery).
  5. **Failback:** quando o primeiro servidor volta, o SafeKit ressincroniza em segundo plano apenas os dados modificados. A aplicação continua em execução durante esse tempo.

O tempo de failover é o tempo de detecção mais o tempo de inicialização da aplicação.

Para detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do Windows e SafeKit {#native-windows-high-availability-vs-safekit}

O Windows oferece opções nativas de alta disponibilidade. Elas são a escolha certa em alguns casos, por exemplo para executar mais de dois nós ou para proteger aplicações projetadas para um cluster de failover. O **SafeKit** é mais simples quando você quer um único produto de 2 nós que proteja a aplicação junto com seus arquivos, sem armazenamento compartilhado e sem Active Directory.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Windows Server Failover Clustering | Sim | 2 servidores + testemunha de quórum | Armazenamento compartilhado ou replicado; Active Directory ou grupo de trabalho  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: os serviços da aplicação e suas pastas de dados; sem armazenamento compartilhado, sem Active Directory  

Microsoft e Windows Server são marcas do grupo de empresas Microsoft.

## Quando o SafeKit não é a escolha certa para o Windows {#safekit-ha-limitations}

  * **Você precisa de mais de dois nós ou de scale-out da mesma aplicação:** use uma pilha de cluster ou o clustering nativo da aplicação. Um módulo mirror do SafeKit é executado em dois servidores.
  * **A aplicação não guarda dados:** várias instâncias atrás de um balanceador de carga podem ser suficientes. O SafeKit também oferece [clusters farm](/pt-br/architectures/network-load-balancing-cluster/) com balanceamento de carga para aplicações sem estado.
  * **Os dois sites estão distantes:** a replicação síncrona exige baixa latência, normalmente um tempo de ida e volta inferior a 5 ms. Com latência alta, use replicação assíncrona.
  * **Os volumes de dados são muito grandes ou contêm milhões de arquivos:** após uma falha, a ressincronização leva cerca de 3 horas por TB em uma rede de 1 Gb/s e cerca de 1 hora por TB em 10 Gb/s. Ela também leva mais tempo com mais de cerca de 1.000.000 de arquivos.
  * **Você precisa de mais de 32 módulos independentes:** um cluster SafeKit executa no máximo 32 módulos mirror.

Se você não conhece bem a aplicação, uma alternativa é a alta disponibilidade no nível da VM com o módulo [hyperv.safe](/pt-br/solutions/hyper-v-replication-automatic-failover-load-balancing/): o SafeKit replica a máquina virtual inteira e faz o failover dela. O failover demora mais, porque toda a máquina virtual é reiniciada.

Veja todos os limites no [guia de instalação rápida do Windows](/pt-br/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do Windows {#windows-ha-faq}

### Preciso alterar minha aplicação? {#windows-application-changes}

Não. A aplicação permanece em suas pastas habituais. Os clientes se conectam ao endereço IP virtual em vez do endereço de um servidor.

### Preciso do Active Directory ou de um domínio? {#windows-active-directory}

Não. O cluster SafeKit não depende do Active Directory nem do LDAP. Os dois servidores podem estar em um grupo de trabalho.

### Posso proteger uma aplicação que não é um serviço Windows? {#windows-non-service-application}

Sim. Coloque os comandos de inicialização e de parada dela nos scripts `start_prim.ps1` e `stop_prim.ps1` do módulo, pelo console web.

### Posso proteger várias aplicações nos mesmos dois servidores? {#windows-several-applications}

Sim. Crie um módulo mirror por aplicação, cada um com seu próprio endereço IP virtual e suas próprias pastas. Cada módulo pode ser executado em um servidor primário diferente, o que resulta em um [cluster ativo-ativo](/pt-br/architectures/active-active-cluster-real-time-replication/).

### Funciona na nuvem? {#windows-cloud}

Sim. Na AWS, no Azure ou no Google Cloud, um balanceador de carga da nuvem substitui o endereço IP virtual. Veja [alta disponibilidade na nuvem com um cluster mirror](/pt-br/solutions/cloud-high-availability-cluster-synchronous-replication-failover/).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Windows (mirror.safe)](/pt-br/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
  * [Alta disponibilidade do Linux](/pt-br/solutions/linux-high-availability-software-synchronous-replication-failover/)
  * [Balanceamento de carga e failover do Windows](/pt-br/solutions/windows-load-balancing-failover/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Heartbeat, failover e quórum em um cluster de 2 nós](/pt-br/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-br/solutions/)

{{%  insert-safekit-4-buttons-pt-br  %}}