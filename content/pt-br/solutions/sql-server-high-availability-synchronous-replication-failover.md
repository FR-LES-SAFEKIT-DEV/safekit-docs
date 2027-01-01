---
title: "SQL Server: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-br/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade do SQL Server com SafeKit: replicação síncrona e failover automático em 2 nós para todas as edições, incluindo Express e Standard, sem SAN."
category: "solutions"
lang: "pt-br"
topics: "O que o SafeKit protege em uma implantação do SQL Server, Como funciona o módulo sqlserver.safe, O que acontece durante um failover do SQL Server, Alta disponibilidade nativa do SQL Server e SafeKit, Quando o SafeKit não é a escolha certa para o SQL Server, Perguntas frequentes sobre alta disponibilidade do SQL Server, Páginas relacionadas"
hashpart: "what-safekit-protects-sqlserver, sqlserver-safe-module, sqlserver-failover-sequence, native-sqlserver-high-availability-vs-safekit, sqlserver-safekit-limits, sqlserver-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "SQL Server Basic availability groups", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# SQL Server: alta disponibilidade sem perda de dados {#sql-server-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit protege o Microsoft SQL Server com um cluster mirror de dois servidores usando replicação síncrona e failover automático, sem armazenamento compartilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o SQL Server no outro servidor. A solução funciona com todas as edições do SQL Server.

</div>

![Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit para Microsoft SQL Server: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-br/safekit-sql-server-6-1024.svg "w:512")

## O que o SafeKit protege em uma implantação do SQL Server {#what-safekit-protects-sqlserver}

O SQL Server é instalado nos dois servidores, da mesma forma. O SafeKit não replica o software SQL Server. Ele replica apenas as pastas que mudam enquanto o SQL Server está em execução:

  * os **arquivos de dados** (`.mdf`, `.ndf`) dos seus bancos de dados,
  * os **arquivos de log de transações** (`.ldf`),
  * os **bancos de dados do sistema** (`master`, `msdb`, `model`), para que os logins, os jobs do SQL Server Agent e as configurações também estejam no outro servidor.

A replicação é síncrona e em nível de byte. Uma gravação só é confirmada quando está nos dois servidores, portanto uma transação com commit nunca é perdida (RPO = 0).

Os clientes se conectam ao SQL Server por meio de um **endereço IP virtual**. Após um failover, eles se reconectam ao mesmo endereço, sem nenhuma alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-br/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/">⚡ Guia de instalação rápida: SQL Server (sqlserver.safe) ></a>

## Como funciona o módulo sqlserver.safe {#sqlserver-safe-module}

O módulo **sqlserver.safe** é uma configuração do SafeKit pronta para uso com o Microsoft SQL Server no Windows. Você define alguns valores no console web do SafeKit:

| Configuração | Valor no sqlserver.safe |
|---|---|
| Serviços do SQL Server iniciados pelo SafeKit (macro SERVICES) | `MSSQLServer` por padrão, para a instância padrão. Para uma instância nomeada, informe `MSSQL$<instance>`. |
| Inicialização automática no boot | O SafeKit define esses serviços como **Manual**. |
| Checker de processos | Monitora o `sqlservr.exe`. Se ele parar, o SafeKit reinicia o SQL Server. |
| Endereço IP virtual | Os clientes e as aplicações se conectam a ele, por exemplo na porta 1433 para a instância padrão. |
| Pastas replicadas | Por padrão, as pastas `DATA` e `Log` de uma instância padrão do SQL Server 2022 (`C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` e `...\MSSQL\Log`). Altere-as de acordo com sua versão, sua instância e as pastas dos seus bancos de dados. |

Para reiniciar outros serviços junto com o SQL Server, por exemplo o SQL Server Agent (`SQLSERVERAGENT`, ou `SQLAgent$<instance>` para uma instância nomeada), adicione-os à lista SERVICES.

Os scripts `start_prim` e `stop_prim` do módulo são genéricos: eles iniciam os serviços na ordem da lista SERVICES e os param na ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e registra o erro no log. Você não precisa escrever scripts. Se precisar de uma sequência específica de inicialização ou de desligamento, você pode personalizar `start_prim` e `stop_prim` pelo console web.

### Proteger uma aplicação baseada no SQL Server {#sqlserver-based-application}

Se a sua aplicação usa o SQL Server, o SafeKit pode proteger a aplicação inteira, não apenas o banco de dados:

  * **Serviços da aplicação:** adicione os serviços da sua aplicação à lista SERVICES, depois dos serviços do SQL Server. O SafeKit os inicia depois do SQL Server, os para antes do SQL Server e faz o failover deles junto com o banco de dados.
  * **Pastas da aplicação:** adicione as pastas da sua aplicação (arquivos, configuração, documentos) às pastas replicadas, além das pastas do banco de dados SQL Server. O SafeKit as replica de forma síncrona, como o banco de dados.
  * **Checkers da aplicação:** adicione um checker de processos para cada processo da sua aplicação, como o checker `sqlservr.exe` do módulo. Para um teste mais completo, adicione um checker TCP na porta da sua aplicação ou um checker personalizado: um script que você escreve para testar a aplicação, por exemplo com uma consulta SQL ou uma requisição HTTP. Quando um checker detecta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

Essa é uma diferença real em relação às soluções nativas do SQL Server. Os Always On availability groups e as failover cluster instances protegem apenas o SQL Server: os servidores de aplicação, seus serviços e seus arquivos precisam de outra solução de alta disponibilidade.

## O que acontece durante um failover do SQL Server {#sqlserver-failover-sequence}

  1. **Operação normal:** o SQL Server é executado no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada gravação nas pastas replicadas.
  2. **Falha:** se o servidor primário parar, o servidor secundário detecta a falha (30 segundos por padrão). Se um processo do SQL Server falhar, o SafeKit primeiro reinicia o SQL Server no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e inicia os serviços do SQL Server.
  4. **Recuperação:** o SQL Server inicia e executa sua recuperação normal após falha (crash recovery) a partir dos logs de transações. Como os logs foram replicados de forma síncrona, todas as transações com commit estão presentes.
  5. **Failback:** quando o primeiro servidor volta, o SafeKit ressincroniza em segundo plano apenas os dados modificados. O SQL Server continua em execução durante esse tempo.

O tempo de failover é o tempo de detecção mais o tempo de inicialização e de recuperação do SQL Server.

Para detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do SQL Server e SafeKit {#native-sqlserver-high-availability-vs-safekit}

O SQL Server oferece opções nativas de alta disponibilidade. Elas são a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido do banco de dados. O **SafeKit** é mais simples quando você quer uma única solução de 2 nós que proteja o banco de dados ou a aplicação junto com seus arquivos, com qualquer edição e sem armazenamento compartilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
SQL Server Always On availability groups | Sim | 2 servidores + testemunha de quórum | Enterprise Edition (grupos de disponibilidade básicos na Standard Edition: um banco de dados por grupo)  
SQL Server Always On failover cluster instances | Sim | 2 servidores + testemunha de quórum | Armazenamento compartilhado  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: o banco de dados, outros serviços da aplicação e suas pastas de dados; todas as edições  

Saiba mais: [SafeKit, uma alternativa ao Always On para SQL Server Express e Standard](</pt-br/best-practises/alternative-always-on-sql-server-express-standard-editions/>).

## Quando o SafeKit não é a escolha certa para o SQL Server {#sqlserver-safekit-limits}

  * **Você precisa de uma réplica secundária legível** para relatórios ou backups: use os Always On availability groups (Enterprise Edition).
  * **Você precisa de mais de dois nós:** use os Always On availability groups ou uma failover cluster instance.
  * **Os dois sites estão distantes:** a replicação síncrona exige baixa latência, normalmente um tempo de ida e volta inferior a 5 ms. Com latência alta, use replicação assíncrona.
  * **O banco de dados é muito grande:** após uma falha, a ressincronização leva cerca de 3 horas por TB em uma rede de 1 Gb/s e cerca de 1 hora por TB em 10 Gb/s.

Verifique os termos de licenciamento da Microsoft para o servidor secundário. Uma alternativa é a alta disponibilidade no nível da VM com o módulo [hyperv.safe](/pt-br/solutions/hyper-v-replication-automatic-failover-load-balancing/): o SQL Server é instalado apenas uma vez, em uma máquina virtual, e o SafeKit replica a máquina virtual inteira e faz o failover dela. O failover demora mais, porque toda a máquina virtual é reiniciada.

Veja todos os limites no [guia de instalação rápida do SQL Server](/pt-br/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do SQL Server {#sqlserver-ha-faq}

### O SafeKit funciona com o SQL Server Express e Standard? {#sqlserver-express-standard}

Sim. O SafeKit replica os arquivos dos bancos de dados, portanto funciona com todas as edições do SQL Server, incluindo a Express. Os Always On availability groups com vários bancos de dados e réplicas secundárias legíveis exigem a Enterprise Edition. Veja também [SafeKit, uma alternativa ao Always On para SQL Server Express e Standard](/pt-br/best-practises/alternative-always-on-sql-server-express-standard-editions/).

### Posso proteger uma instância nomeada ou várias instâncias? {#sqlserver-named-instances}

Sim. Informe o serviço de cada instância (`MSSQL$<instance>`) na lista SERVICES e adicione as pastas de cada instância às pastas replicadas.

### Os jobs do SQL Server Agent e os logins também passam pelo failover? {#sqlserver-agent-logins}

Sim, se os bancos de dados do sistema estiverem nas pastas replicadas. Adicione o serviço do SQL Server Agent à lista SERVICES para que os jobs sejam executados no novo servidor primário.

### Preciso do Active Directory ou de um cluster de failover do Windows? {#sqlserver-no-ad}

Não. O SafeKit não usa o Windows Server Failover Clustering e não precisa de domínio, de testemunha de quórum nem de armazenamento compartilhado.

### O SafeKit pode proteger o SQL Server no Linux? {#sqlserver-linux}

Sim. O módulo sqlserver.safe é para Windows. No Linux, comece pelo módulo genérico **mirror.safe**: informe o serviço `mssql-server` na lista SERVICES, adicione um checker no processo `sqlservr` e replique a pasta `/var/opt/mssql`, que contém os bancos de dados e seus logs.

### O SafeKit também pode proteger a aplicação que usa o SQL Server? {#sqlserver-application-protection}

Sim. Veja [Proteger uma aplicação baseada no SQL Server](#sqlserver-based-application).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: SQL Server (sqlserver.safe)](/pt-br/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do PostgreSQL](/pt-br/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MySQL](/pt-br/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MariaDB](/pt-br/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilidade do Firebird](/pt-br/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Oracle](/pt-br/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-br/solutions/)

Microsoft e SQL Server são marcas do grupo de empresas Microsoft.

{{%  insert-safekit-4-buttons-pt-br  %}}