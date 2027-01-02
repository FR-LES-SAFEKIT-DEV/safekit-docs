---
title: "Software de alta disponibilidade Windows: cluster de failover, sem SAN"
canonical: "https://safekit.eviden.com/pt-pt/solutions/windows-high-availability-software-synchronous-replication-failover/"
description: "Alta disponibilidade Windows para qualquer aplicação: cluster de 2 nós com replicação síncrona, IP virtual e failover automático, sem SAN nem AD."
category: "solutions"
lang: "pt-pt"
topics: "O que o SafeKit protege no Windows, Como funciona o módulo mirror.safe no Windows, Como funciona o cluster mirror SafeKit para Windows?, Alta disponibilidade nativa do Windows e SafeKit, Quando o SafeKit não é a escolha certa para o Windows, Perguntas frequentes sobre alta disponibilidade do Windows, Páginas relacionadas"
hashpart: "what-safekit-protects-windows, windows-mirror-safe-module, safekit-mirror-cluster, native-windows-high-availability-vs-safekit, safekit-ha-limitations, windows-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Alta disponibilidade Windows com SafeKit: dois servidores executam aplicações de ambiente de trabalho com replicação em tempo real e utilizadores ligados através de um IP virtual"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
---

# Software de alta disponibilidade Windows: cluster de failover, sem SAN {#windows-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit é um software de alta disponibilidade para Windows. Protege qualquer aplicação com um cluster mirror de dois servidores: replicação síncrona, um endereço IP virtual e failover automático, sem armazenamento partilhado.

Se um servidor ou a aplicação falhar, o SafeKit transfere o endereço IP virtual e reinicia a aplicação no outro servidor, com os seus dados atualizados.

</div>

![Alta disponibilidade Windows com SafeKit: dois servidores executam aplicações de ambiente de trabalho com replicação em tempo real e utilizadores ligados através de um IP virtual](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![Cluster mirror SafeKit para Windows: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-pt/safekit-windows-app-1024.svg "w:512")

## O que o SafeKit protege no Windows {#what-safekit-protects-windows}

A sua aplicação é instalada nos dois servidores, da mesma forma. O SafeKit não replica o software da aplicação nem o sistema operativo. Replica apenas as pastas que mudam enquanto a aplicação está em execução, por exemplo `C:\ProgramData\<app>` ou `D:\<app>\data`, mesmo no disco de sistema:

  * os **dados** da aplicação, incluindo as respetivas bases de dados,
  * os seus **ficheiros de configuração**,
  * os seus **registos** (logs) ou qualquer outra pasta que tenha de sobreviver a um failover.

A replicação é síncrona e ao nível do byte, dentro dos ficheiros. Uma escrita só é confirmada quando está nos dois servidores, pelo que nenhum dado é perdido no failover (RPO = 0). As pastas permanecem onde a aplicação as espera: não precisa de as transferir para um disco partilhado.

Os clientes ligam-se à aplicação através de um **endereço IP virtual**. Após um failover, voltam a ligar-se ao mesmo endereço, sem qualquer alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-pt/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/">⚡ Guia de instalação rápida: Windows (mirror.safe) ></a>

## Como funciona o módulo mirror.safe no Windows {#windows-mirror-safe-module}

O módulo **mirror.safe** é o módulo genérico do SafeKit para qualquer aplicação Windows. É fornecido com o SafeKit. É um módulo vazio que personaliza na consola web do SafeKit: não tem nenhum serviço nem nenhuma pasta replicada predefinidos. Introduz os valores da sua aplicação, sem escrever scripts:

| Definição | Valor |
|---|---|
| Serviços iniciados pelo SafeKit (macro SERVICES) | Vazio por predefinição. Introduza os nomes dos serviços Windows da sua aplicação, pela ordem de arranque, separados por vírgulas. |
| Início automático no arranque | O SafeKit define estes serviços como **Manual**: só o SafeKit os inicia, no servidor primário. |
| Endereço IP virtual | Um endereço na mesma sub-rede que os dois servidores. Os clientes utilizam-no, ou um nome DNS que aponte para ele. Na nuvem, é substituído por um balanceador de carga da nuvem. |
| Pastas replicadas | Vazias por predefinição. Introduza as pastas dos dados, da configuração e dos registos da aplicação, mesmo no disco de sistema. Têm de existir nos dois servidores. |
| Checkers de processos | Nenhum por predefinição. Adicione os processos da aplicação, por exemplo `myapp.exe`. Se um processo monitorizado parar, o SafeKit reinicia a aplicação. |
| Scripts `start_prim.ps1` e `stop_prim.ps1` | Os mesmos que nos outros módulos de aplicação: iniciam os serviços pela ordem da lista SERVICES e param-nos pela ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e regista o erro. Pode editá-los na consola web. |

### Proteger toda a aplicação {#windows-application-protection}

  * **Vários serviços:** indique todos os serviços da aplicação na macro SERVICES, por exemplo um serviço de base de dados, depois o servidor aplicacional e depois um front-end web. O SafeKit inicia-os por esta ordem e faz o failover dos mesmos em conjunto.
  * **Aplicações que não são serviços Windows:** coloque os respetivos comandos de arranque e de paragem nos scripts `start_prim` e `stop_prim`.
  * **Checkers da aplicação:** além dos checkers de processos, adicione um checker TCP na porta da aplicação ou um checker personalizado: um script que escreve para testar a aplicação, por exemplo com um pedido HTTP ou uma consulta SQL. Quando um checker deteta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover da mesma para o outro servidor.

## Como funciona o cluster mirror SafeKit para Windows? {#safekit-mirror-cluster}

  1. **Funcionamento normal:** a aplicação é executada no servidor primário. O SafeKit replica em tempo real e de forma síncrona para o servidor secundário cada escrita nas pastas replicadas (RPO = 0).
  2. **Falha:** se o servidor primário parar, o servidor secundário deteta a falha (30 segundos por predefinição). Se um checker detetar uma falha da aplicação, o SafeKit começa por reiniciar a aplicação no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e executa `start_prim`, que inicia os serviços da aplicação.
  4. **Recuperação:** a aplicação arranca como após uma falha de energia, com os seus dados atualizados. Uma base de dados efetua a sua recuperação normal após falha (crash recovery).
  5. **Failback:** quando o primeiro servidor regressa, o SafeKit ressincroniza em segundo plano apenas os dados modificados. A aplicação continua em execução durante esse período.

O tempo de failover é o tempo de deteção mais o tempo de arranque da aplicação.

Para mais detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do Windows e SafeKit {#native-windows-high-availability-vs-safekit}

O Windows oferece opções nativas de alta disponibilidade. São a escolha certa em alguns casos, por exemplo para executar mais de dois nós ou para proteger aplicações concebidas para um cluster de failover. O **SafeKit** é mais simples quando pretende um único produto de 2 nós que proteja a aplicação juntamente com os seus ficheiros, sem armazenamento partilhado e sem Active Directory.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Windows Server Failover Clustering | Sim | 2 servidores + testemunha de quórum | Armazenamento partilhado ou replicado; Active Directory ou grupo de trabalho  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: os serviços da aplicação e as respetivas pastas de dados; sem armazenamento partilhado, sem Active Directory  

Microsoft e Windows Server são marcas do grupo de empresas Microsoft.

## Quando o SafeKit não é a escolha certa para o Windows {#safekit-ha-limitations}

  * **Precisa de mais de dois nós ou de escalamento horizontal (scale-out) da mesma aplicação:** utilize uma pilha de cluster ou o clustering nativo da aplicação. Um módulo mirror do SafeKit é executado em dois servidores.
  * **A aplicação não guarda dados:** várias instâncias atrás de um balanceador de carga podem ser suficientes. O SafeKit também oferece [clusters farm](/pt-pt/architectures/network-load-balancing-cluster/) com balanceamento de carga para aplicações sem estado.
  * **Os dois sites estão muito afastados:** a replicação síncrona exige uma latência baixa, normalmente um tempo de ida e volta inferior a 5 ms. Com uma latência elevada, utilize uma replicação assíncrona.
  * **Os volumes de dados são muito grandes ou contêm milhões de ficheiros:** após uma falha, a ressincronização demora cerca de 3 horas por TB numa rede de 1 Gb/s e cerca de 1 hora por TB a 10 Gb/s. Também demora mais com mais de cerca de 1 000 000 de ficheiros.
  * **Precisa de mais de 32 módulos independentes:** um cluster SafeKit executa no máximo 32 módulos mirror.

Se não conhecer bem a aplicação, a alta disponibilidade ao nível da VM com o módulo [hyperv.safe](/pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/) é uma alternativa: o SafeKit replica toda a máquina virtual e faz o failover da mesma. O failover demora mais tempo, porque toda a máquina virtual é reiniciada.

Consulte todos os limites no [guia de instalação rápida do Windows](/pt-pt/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do Windows {#windows-ha-faq}

### Tenho de alterar a minha aplicação? {#windows-application-changes}

Não. A aplicação permanece nas suas pastas habituais. Os clientes ligam-se ao endereço IP virtual em vez do endereço de um servidor.

### Preciso do Active Directory ou de um domínio? {#windows-active-directory}

Não. O cluster SafeKit não depende do Active Directory nem do LDAP. Os dois servidores podem estar num grupo de trabalho.

### Posso proteger uma aplicação que não seja um serviço Windows? {#windows-non-service-application}

Sim. Coloque os respetivos comandos de arranque e de paragem nos scripts `start_prim.ps1` e `stop_prim.ps1` do módulo, a partir da consola web.

### Posso proteger várias aplicações nos mesmos dois servidores? {#windows-several-applications}

Sim. Crie um módulo mirror por aplicação, cada um com o seu próprio endereço IP virtual e as suas próprias pastas. Cada módulo pode ser executado num servidor primário diferente, o que resulta num [cluster ativo-ativo](/pt-pt/architectures/active-active-cluster-real-time-replication/).

### Funciona na nuvem? {#windows-cloud}

Sim. Na AWS, no Azure ou no Google Cloud, um balanceador de carga da nuvem substitui o endereço IP virtual. Consulte [alta disponibilidade na nuvem com um cluster mirror](/pt-pt/solutions/cloud-high-availability-cluster-synchronous-replication-failover/).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Windows (mirror.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
  * [Alta disponibilidade do Linux](/pt-pt/solutions/linux-high-availability-software-synchronous-replication-failover/)
  * [Balanceamento de carga e failover no Windows](/pt-pt/solutions/windows-load-balancing-failover/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Heartbeat, failover e quórum num cluster de 2 nós](/pt-pt/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-pt/solutions/)

{{%  insert-safekit-4-buttons-pt-pt  %}}