---
title: "SQL Server: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-pt/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade do SQL Server com o SafeKit: replicação síncrona e failover automático em 2 nós para todas as edições, incluindo Express e Standard, sem SAN."
category: "solutions"
lang: "pt-pt"
topics: "O que o SafeKit protege numa implementação do SQL Server, Como funciona o módulo sqlserver.safe, O que acontece durante um failover do SQL Server, Alta disponibilidade nativa do SQL Server e SafeKit, Quando o SafeKit não é a escolha certa para o SQL Server, Perguntas frequentes sobre alta disponibilidade do SQL Server, Páginas relacionadas"
hashpart: "what-safekit-protects-sqlserver, sqlserver-safe-module, sqlserver-failover-sequence, native-sqlserver-high-availability-vs-safekit, sqlserver-safekit-limits, sqlserver-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo"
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

O SafeKit protege o Microsoft SQL Server com um cluster mirror de dois servidores que utiliza replicação síncrona e failover automático, sem armazenamento partilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o SQL Server no outro servidor. A solução funciona com todas as edições do SQL Server.

</div>

![Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit para Microsoft SQL Server: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-pt/safekit-sql-server-6-1024.svg "w:512")

## O que o SafeKit protege numa implementação do SQL Server {#what-safekit-protects-sqlserver}

O SQL Server é instalado nos dois servidores, da mesma forma. O SafeKit não replica o software SQL Server. Replica apenas as pastas que mudam enquanto o SQL Server está em execução:

  * os **ficheiros de dados** (`.mdf`, `.ndf`) das suas bases de dados,
  * os **ficheiros de registo de transações** (`.ldf`),
  * as **bases de dados do sistema** (`master`, `msdb`, `model`), para que os inícios de sessão, as tarefas do SQL Server Agent e as definições estejam também no outro servidor.

A replicação é síncrona e ao nível do byte. Uma escrita só é confirmada quando está nos dois servidores, pelo que uma transação com commit nunca é perdida (RPO = 0).

Os clientes ligam-se ao SQL Server através de um **endereço IP virtual**. Após um failover, voltam a ligar-se ao mesmo endereço, sem qualquer alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-pt/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/">⚡ Guia de instalação rápida: SQL Server (sqlserver.safe) ></a>

## Como funciona o módulo sqlserver.safe {#sqlserver-safe-module}

O módulo **sqlserver.safe** é uma configuração do SafeKit pronta a utilizar com o Microsoft SQL Server em Windows. Basta definir alguns valores na consola web do SafeKit:

| Definição | Valor no sqlserver.safe |
|---|---|
| Serviços do SQL Server iniciados pelo SafeKit (macro SERVICES) | `MSSQLServer` por predefinição, para a instância predefinida. Para uma instância nomeada, introduza `MSSQL$<instance>`. |
| Início automático no arranque | O SafeKit define estes serviços como **Manual**. |
| Checker de processos | Monitoriza o `sqlservr.exe`. Se este processo parar, o SafeKit reinicia o SQL Server. |
| Endereço IP virtual | Os clientes e as aplicações ligam-se a este endereço, por exemplo na porta 1433 para a instância predefinida. |
| Pastas replicadas | Por predefinição, as pastas `DATA` e `Log` de uma instância predefinida do SQL Server 2022 (`C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` e `...\MSSQL\Log`). Altere-as de acordo com a sua versão, a sua instância e as pastas das suas bases de dados. |

Para reiniciar outros serviços juntamente com o SQL Server, por exemplo o SQL Server Agent (`SQLSERVERAGENT`, ou `SQLAgent$<instance>` para uma instância nomeada), adicione-os à lista SERVICES.

Os scripts `start_prim` e `stop_prim` do módulo são genéricos: iniciam os serviços pela ordem da lista SERVICES e param-nos pela ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e regista o erro. Não precisa de escrever scripts. Se precisar de uma sequência específica de arranque ou de encerramento, pode personalizar `start_prim` e `stop_prim` a partir da consola web.

### Proteger uma aplicação baseada no SQL Server {#sqlserver-based-application}

Se a sua aplicação utiliza o SQL Server, o SafeKit pode proteger toda a aplicação, e não apenas a base de dados:

  * **Serviços da aplicação:** adicione os serviços da sua aplicação à lista SERVICES, depois dos serviços do SQL Server. O SafeKit inicia-os depois do SQL Server, para-os antes do SQL Server e faz o failover dos mesmos juntamente com a base de dados.
  * **Pastas da aplicação:** adicione as pastas da sua aplicação (ficheiros, configuração, documentos) às pastas replicadas, além das pastas da base de dados SQL Server. O SafeKit replica-as de forma síncrona, tal como a base de dados.
  * **Checkers da aplicação:** adicione um checker de processos para cada processo da sua aplicação, como o checker `sqlservr.exe` do módulo. Para um teste mais completo, adicione um checker TCP na porta da sua aplicação ou um checker personalizado: um script que escreve para testar a aplicação, por exemplo com uma consulta SQL ou um pedido HTTP. Quando um checker deteta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

Esta é uma diferença real em relação às soluções nativas do SQL Server. Os grupos de disponibilidade Always On e as instâncias de cluster de failover protegem apenas o SQL Server: os servidores aplicacionais, os respetivos serviços e ficheiros precisam de outra solução de alta disponibilidade.

## O que acontece durante um failover do SQL Server {#sqlserver-failover-sequence}

  1. **Funcionamento normal:** o SQL Server é executado no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada escrita nas pastas replicadas.
  2. **Falha:** se o servidor primário parar, o servidor secundário deteta a falha (30 segundos por predefinição). Se um processo do SQL Server falhar, o SafeKit começa por reiniciar o SQL Server no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e inicia os serviços do SQL Server.
  4. **Recuperação:** o SQL Server arranca e efetua a sua recuperação normal após falha (crash recovery) a partir dos registos de transações. Como os registos foram replicados de forma síncrona, todas as transações com commit estão presentes.
  5. **Failback:** quando o primeiro servidor regressa, o SafeKit ressincroniza em segundo plano apenas os dados modificados. O SQL Server continua em execução durante esse período.

O tempo de failover é o tempo de deteção mais o tempo de arranque e de recuperação do SQL Server.

Para mais detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do SQL Server e SafeKit {#native-sqlserver-high-availability-vs-safekit}

O SQL Server oferece opções nativas de alta disponibilidade. São a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido da base de dados. O **SafeKit** é mais simples quando pretende uma única solução de 2 nós que proteja a base de dados ou a aplicação juntamente com os seus ficheiros, com qualquer edição e sem armazenamento partilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
SQL Server Always On availability groups | Sim | 2 servidores + testemunha de quórum | Enterprise Edition (grupos de disponibilidade básicos na Standard Edition: uma base de dados por grupo)  
SQL Server Always On failover cluster instances | Sim | 2 servidores + testemunha de quórum | Armazenamento partilhado  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: a base de dados, outros serviços da aplicação e as respetivas pastas de dados; todas as edições  

Saiba mais: [SafeKit, uma alternativa ao Always On para SQL Server Express e Standard](</pt-pt/best-practises/alternative-always-on-sql-server-express-standard-editions/>).

## Quando o SafeKit não é a escolha certa para o SQL Server {#sqlserver-safekit-limits}

  * **Precisa de um secundário legível** para relatórios ou cópias de segurança: utilize os grupos de disponibilidade Always On (Enterprise Edition).
  * **Precisa de mais de dois nós:** utilize os grupos de disponibilidade Always On ou uma instância de cluster de failover.
  * **Os dois sites estão muito afastados:** a replicação síncrona exige uma latência baixa, normalmente um tempo de ida e volta inferior a 5 ms. Com uma latência elevada, utilize uma replicação assíncrona.
  * **A base de dados é muito grande:** após uma falha, a ressincronização demora cerca de 3 horas por TB numa rede de 1 Gb/s e cerca de 1 hora por TB a 10 Gb/s.

Verifique os termos de licenciamento da Microsoft para o servidor secundário. Uma alternativa é a alta disponibilidade ao nível da VM com o módulo [hyperv.safe](/pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/): o SQL Server é instalado apenas uma vez, numa máquina virtual, e o SafeKit replica toda a máquina virtual e faz o failover da mesma. O failover demora mais tempo, porque toda a máquina virtual é reiniciada.

Consulte todos os limites no [guia de instalação rápida do SQL Server](/pt-pt/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do SQL Server {#sqlserver-ha-faq}

### O SafeKit funciona com o SQL Server Express e Standard? {#sqlserver-express-standard}

Sim. O SafeKit replica os ficheiros das bases de dados, pelo que funciona com todas as edições do SQL Server, incluindo a Express. Os grupos de disponibilidade Always On com várias bases de dados e secundários legíveis exigem a Enterprise Edition. Consulte também [SafeKit, uma alternativa ao Always On para SQL Server Express e Standard](/pt-pt/best-practises/alternative-always-on-sql-server-express-standard-editions/).

### Posso proteger uma instância nomeada ou várias instâncias? {#sqlserver-named-instances}

Sim. Introduza o serviço de cada instância (`MSSQL$<instance>`) na lista SERVICES e adicione as pastas de cada instância às pastas replicadas.

### As tarefas do SQL Server Agent e os inícios de sessão também passam para o outro servidor no failover? {#sqlserver-agent-logins}

Sim, se as bases de dados do sistema estiverem nas pastas replicadas. Adicione o serviço do SQL Server Agent à lista SERVICES para que as tarefas sejam executadas no novo servidor primário.

### Preciso do Active Directory ou de um cluster de failover do Windows? {#sqlserver-no-ad}

Não. O SafeKit não utiliza o Windows Server Failover Clustering e não precisa de um domínio, de uma testemunha de quórum nem de armazenamento partilhado.

### O SafeKit pode proteger o SQL Server em Linux? {#sqlserver-linux}

Sim. O módulo sqlserver.safe destina-se ao Windows. Em Linux, parta do módulo genérico **mirror.safe**: introduza o serviço `mssql-server` na lista SERVICES, adicione um checker ao processo `sqlservr` e replique a pasta `/var/opt/mssql`, que contém as bases de dados e os respetivos registos.

### O SafeKit também pode proteger a aplicação que utiliza o SQL Server? {#sqlserver-application-protection}

Sim. Consulte [Proteger uma aplicação baseada no SQL Server](#sqlserver-based-application).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: SQL Server (sqlserver.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do PostgreSQL](/pt-pt/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MySQL](/pt-pt/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MariaDB](/pt-pt/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilidade do Firebird](/pt-pt/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Oracle](/pt-pt/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-pt/solutions/)

Microsoft e SQL Server são marcas do grupo de empresas Microsoft.

{{%  insert-safekit-4-buttons-pt-pt  %}}