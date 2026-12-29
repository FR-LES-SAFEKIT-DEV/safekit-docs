---
title: "Técnicas de replicação para alta disponibilidade"
canonical: "https://safekit.eviden.com/pt-pt/best-practises/data-replication-techniques/"
description: "Replicação de base de dados, disco ou ficheiros: SQL Server Always On, Oracle Data Guard, PostgreSQL e MySQL comparados com a replicação de ficheiros SafeKit."
category: "best-practises"
lang: "pt-pt"
topics: "Técnicas de replicação de dados ao nível da base de dados ao nível do disco ou ao nível do ficheiro?, Tabelas comparativas entre técnicas de replicação de dados, FAQ: replicação de base de dados ou replicação de ficheiros"
hashpart: "data-replication-techniques-at-database-level-disk-level-or-file-level, comparative-tables-between-data-replication-techniques, faq-database-replication-vs-file-replication"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.15 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-data-replication-techniques.jpg"
display_image: "/images/en/safekit-data-replication-techniques.webp"
image_alt: "Técnicas de replicação de dados para alta disponibilidade aos níveis de base de dados, ficheiro e disco"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Como se compara o SafeKit com o SQL Server Always On, o Oracle Data Guard ou a replicação do PostgreSQL ou do MySQL?", "answer": "**O SafeKit replica toda a aplicação, não apenas a base de dados, em dois servidores e com as edições standard das bases de dados.** Os grupos de disponibilidade SQL Server Always On, o Oracle Data Guard, a replicação por streaming do PostgreSQL e o MySQL InnoDB Cluster replicam o registo de transações de um único motor de base de dados. O seu failover automático requer geralmente componentes adicionais: Windows Server Failover Clustering para o SQL Server, Enterprise Edition e um observador num terceiro computador para o Oracle Data Guard, uma ferramenta externa como o Patroni para o PostgreSQL e pelo menos três instâncias para o MySQL InnoDB Cluster. O SafeKit replica os ficheiros da base de dados juntamente com os ficheiros de configuração e outros dados da aplicação, de forma síncrona e em tempo real. Reinicia a base de dados e os serviços da aplicação no outro servidor e ressincroniza automaticamente o servidor que falhou quando este regressa. A replicação nativa da base de dados continua a ser a melhor escolha quando são necessárias réplicas legíveis ou mais de duas cópias da base de dados."}]
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Técnicas de replicação para alta disponibilidade {#data-replication-techniques-for-high-availability}

<div class="hero">

<div class="hero-copy">

Técnicas de replicação de dados comparadas ao nível de base de dados, disco e ficheiro, e como o SafeKit oferece replicação síncrona e failover sem armazenamento partilhado.

</div>

![Técnicas de replicação de dados para alta disponibilidade aos níveis de base de dados, ficheiro e disco](/images/en/safekit-data-replication-techniques.webp)

</div>

![Replicação de dados ao nível da base de dados, disco e ficheiro com SafeKit](/images/pt-pt/data-replication-techniques.svg "w:728")

## Técnicas de replicação de dados ao nível da base de dados, ao nível do disco ou ao nível do ficheiro? {#data-replication-techniques-at-database-level-disk-level-or-file-level}

### Visão Geral {#overview}

Este artigo compara os prós e os contras das técnicas de replicação de dados ao nível da base de dados, ao nível do disco e ao nível do ficheiro em clusters de alta disponibilidade. Analisa três critérios: failover, failback e a simplicidade de implementação.


As tabelas comparativas abaixo explicam em detalhe as técnicas de replicação de dados implementadas pelo SafeKit, um produto de software de alta disponibilidade.

### Qual é a técnica de replicação de dados ao nível da base de dados? {#what-is-the-data-replication-technique-at-database-level}

O sistema de gestão de bases de dados replica os seus ficheiros de registo entre dois servidores. Um exemplo é o [registo de transações SQL Server](<https://learn.microsoft.com/en-us/sql/relational-databases/logs/the-transaction-log-sql-server>).

As funcionalidades de replicação de bases de dados mais utilizadas são os grupos de disponibilidade Microsoft SQL Server Always On, o Oracle Data Guard, a replicação por streaming do PostgreSQL e o MySQL InnoDB Cluster. Replicam o registo de transações para um ou mais servidores em espera, e o seu failover automático requer geralmente componentes adicionais:

| Replicação de base de dados | Modo síncrono | Failover automático | Principais requisitos |
|---|---|---|---|
| Grupos de disponibilidade SQL Server Always On | Sim (confirmação síncrona) | Sim | Windows Server Failover Clustering (Pacemaker no Linux). Na edição Standard, os grupos de disponibilidade básicos estão limitados a 2 réplicas e 1 base de dados por grupo |
| Oracle Data Guard | Sim (Maximum Availability ou Maximum Protection) | Sim, com fast-start failover | Enterprise Edition. Observador num terceiro computador. Flashback Database para reintegrar automaticamente o antigo servidor primário |
| Replicação por streaming do PostgreSQL | Sim, quando estão configurados servidores em espera síncronos | Não integrado | Ferramenta externa como Patroni (com um cluster etcd), repmgr ou pg_auto_failover |
| MySQL InnoDB Cluster (Group Replication) | Sim (consenso entre os membros) | Sim | Pelo menos 3 instâncias MySQL para tolerar uma falha. MySQL Router para redirecionar os clientes |

O failover automático requer replicação síncrona. Caso contrário, os dados das últimas transações confirmadas são perdidos no servidor secundário após um failover.

Esta técnica replica uma base de dados, mas não os outros dados de uma aplicação. No entanto, o failover de muitas aplicações também requer que outros dados sejam replicados, como ficheiros de configuração.

Quando um servidor falha e perde alguns ficheiros da base de dados, o failback não é automático. Um DBA experiente deve restaurar a base de dados no servidor que falhou. Quando os ficheiros da base de dados estão intactos, alguns produtos podem reintegrar automaticamente o antigo servidor primário, por exemplo o Oracle Data Guard com Flashback Database.

### Qual é a técnica de replicação de dados ao nível do disco? {#what-is-the-data-replication-technique-at-disk-level}

As modificações dentro de um disco são replicadas entre dois servidores. Um exemplo é o [software de código aberto DRBD](<https://linbit.com/drbd/>).

Para evitar qualquer perda de dados num failover automático, a replicação entre os discos deve ser síncrona.

Esta técnica pode replicar bases de dados, bem como outros ficheiros. No entanto, tem um forte impacto na organização dos dados da aplicação. Todos os dados devem ser armazenados no disco replicado. Isto pode ser impossível se alguns dados a replicar estiverem no disco do sistema, porque cada servidor deve manter o seu próprio disco do sistema.

São necessárias competências específicas para configurar um disco replicado com um sistema de ficheiros. Também são necessárias competências para mover os dados da aplicação para o disco replicado.

### Qual é a técnica de replicação de dados ao nível do ficheiro? {#what-is-the-data-replication-technique-at-file-level}

As modificações dentro dos ficheiros são replicadas entre dois servidores. Um exemplo é o [software de alta disponibilidade SafeKit](</pt-pt/>).

Para evitar qualquer perda de dados num failover automático, é necessária [uma replicação síncrona em tempo real](</pt-pt/best-practises/synchronous-replication-vs-asynchronous-replication/>).

Esta técnica pode replicar bases de dados, bem como outros ficheiros. Não tem qualquer impacto na organização dos dados de uma aplicação. Por exemplo, a replicação de ficheiros em tempo real funciona mesmo que os dados da aplicação estejam no disco do sistema.

A solução é muito simples de configurar. Basta configurar os caminhos dos diretórios a replicar.

## Tabelas comparativas entre técnicas de replicação de dados {#comparative-tables-between-data-replication-techniques}


{{%  insert-safekit-mirror-comparison-table-pt-pt  %}}

## FAQ: replicação de base de dados ou replicação de ficheiros {#faq-database-replication-vs-file-replication}

### Como se compara o SafeKit com o SQL Server Always On, o Oracle Data Guard ou a replicação do PostgreSQL ou do MySQL? {#how-does-safekit-compare-with-database-replication}

**O SafeKit replica toda a aplicação, não apenas a base de dados, em dois servidores e com as edições standard das bases de dados.** Os grupos de disponibilidade SQL Server Always On, o Oracle Data Guard, a replicação por streaming do PostgreSQL e o MySQL InnoDB Cluster replicam o registo de transações de um único motor de base de dados. O seu failover automático requer geralmente componentes adicionais: Windows Server Failover Clustering para o SQL Server, Enterprise Edition e um observador num terceiro computador para o Oracle Data Guard, uma ferramenta externa como o Patroni para o PostgreSQL e pelo menos três instâncias para o MySQL InnoDB Cluster. O SafeKit replica os ficheiros da base de dados juntamente com os ficheiros de configuração e outros dados da aplicação, de forma síncrona e em tempo real. Reinicia a base de dados e os serviços da aplicação no outro servidor e ressincroniza automaticamente o servidor que falhou quando este regressa. A replicação nativa da base de dados continua a ser a melhor escolha quando são necessárias réplicas legíveis ou mais de duas cópias da base de dados.

Microsoft, SQL Server e Windows Server são marcas comerciais da Microsoft Corporation. Oracle e MySQL são marcas registadas da Oracle e/ou das suas afiliadas. PostgreSQL é uma marca registada da PostgreSQL Community Association of Canada. DRBD é uma marca registada da LINBIT.

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}