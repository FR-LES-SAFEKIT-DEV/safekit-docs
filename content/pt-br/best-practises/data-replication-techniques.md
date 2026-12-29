---
title: "Técnicas de replicação de dados para HA"
canonical: "https://safekit.eviden.com/pt-br/best-practises/data-replication-techniques/"
description: "Replicação de banco de dados, disco ou arquivo: SQL Server Always On, Oracle Data Guard, PostgreSQL e MySQL comparados à replicação de arquivos SafeKit."
category: "best-practises"
lang: "pt-br"
topics: "Técnicas de replicação de dados em nível de banco de dados nível de disco ou nível de arquivo?, Tabelas comparativas entre técnicas de replicação de dados, FAQ: replicação de banco de dados ou replicação de arquivos"
hashpart: "data-replication-techniques-at-database-level-disk-level-or-file-level, comparative-tables-between-data-replication-techniques, faq-database-replication-vs-file-replication"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.15 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-data-replication-techniques.jpg"
display_image: "/images/en/safekit-data-replication-techniques.webp"
image_alt: "Técnicas de replicação de dados para alta disponibilidade nos níveis de banco de dados, arquivo e disco"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Como o SafeKit se compara ao SQL Server Always On, ao Oracle Data Guard ou à replicação do PostgreSQL ou do MySQL?", "answer": "**O SafeKit replica todo o aplicativo, não apenas o banco de dados, em dois servidores e com as edições padrão dos bancos de dados.** Os grupos de disponibilidade SQL Server Always On, o Oracle Data Guard, a replicação por streaming do PostgreSQL e o MySQL InnoDB Cluster replicam o log de transações de um único mecanismo de banco de dados. Seu failover automático geralmente exige componentes adicionais: Windows Server Failover Clustering para o SQL Server, Enterprise Edition e um observador em um terceiro computador para o Oracle Data Guard, uma ferramenta externa como o Patroni para o PostgreSQL e pelo menos três instâncias para o MySQL InnoDB Cluster. O SafeKit replica os arquivos do banco de dados junto com os arquivos de configuração e outros dados do aplicativo, de forma síncrona e em tempo real. Ele reinicia o banco de dados e os serviços do aplicativo no outro servidor e ressincroniza automaticamente o servidor com falha quando ele retorna. A replicação nativa do banco de dados continua sendo a melhor escolha quando são necessárias réplicas legíveis ou mais de duas cópias do banco de dados."}]
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Técnicas de replicação de dados para HA {#data-replication-techniques-for-high-availability}

<div class="hero">

<div class="hero-copy">

Técnicas de replicação de dados em nível de banco de dados, disco e arquivo, e como o SafeKit oferece replicação síncrona e failover sem armazenamento compartilhado.

</div>

![Técnicas de replicação de dados para alta disponibilidade nos níveis de banco de dados, arquivo e disco](/images/en/safekit-data-replication-techniques.webp)

</div>

![Replicação de dados em nível de banco de dados, disco e arquivo com SafeKit](/images/pt-br/data-replication-techniques.svg "w:728")

## Técnicas de replicação de dados em nível de banco de dados, nível de disco ou nível de arquivo? {#data-replication-techniques-at-database-level-disk-level-or-file-level}

### Visão geral {#overview}

Este artigo compara os prós e os contras das técnicas de replicação de dados em nível de banco de dados, nível de disco e nível de arquivo em clusters de alta disponibilidade. Ele analisa três critérios: failover, failback e simplicidade de implementação.


As tabelas comparativas abaixo explicam em detalhes as técnicas de replicação de dados implementadas pelo SafeKit, um produto de software de alta disponibilidade.

### Qual é a técnica de replicação de dados em nível de banco de dados? {#what-is-the-data-replication-technique-at-database-level}

O sistema de gerenciamento de banco de dados replica seus arquivos de log entre dois servidores. Um exemplo é o [log de transações SQL Server](<https://learn.microsoft.com/en-us/sql/relational-databases/logs/the-transaction-log-sql-server>).

Os recursos de replicação de banco de dados mais usados são os grupos de disponibilidade Microsoft SQL Server Always On, o Oracle Data Guard, a replicação por streaming do PostgreSQL e o MySQL InnoDB Cluster. Eles replicam o log de transações para um ou mais servidores em espera, e seu failover automático geralmente exige componentes adicionais:

| Replicação de banco de dados | Modo síncrono | Failover automático | Principais requisitos |
|---|---|---|---|
| Grupos de disponibilidade SQL Server Always On | Sim (confirmação síncrona) | Sim | Windows Server Failover Clustering (Pacemaker no Linux). Na edição Standard, os grupos de disponibilidade básicos são limitados a 2 réplicas e 1 banco de dados por grupo |
| Oracle Data Guard | Sim (Maximum Availability ou Maximum Protection) | Sim, com fast-start failover | Enterprise Edition. Observador em um terceiro computador. Flashback Database para reintegrar automaticamente o antigo servidor primário |
| Replicação por streaming do PostgreSQL | Sim, quando servidores em espera síncronos são configurados | Não integrado | Ferramenta externa como Patroni (com um cluster etcd), repmgr ou pg_auto_failover |
| MySQL InnoDB Cluster (Group Replication) | Sim (consenso entre os membros) | Sim | Pelo menos 3 instâncias MySQL para tolerar uma falha. MySQL Router para redirecionar os clientes |

O failover automático requer replicação síncrona. Caso contrário, os dados das últimas transações confirmadas são perdidos no servidor secundário após um failover.

Essa técnica replica um banco de dados, mas não os outros dados de um aplicativo. No entanto, o failover de muitos aplicativos também requer que outros dados sejam replicados, como arquivos de configuração.

Quando um servidor falha e perde alguns arquivos de banco de dados, o failback não é automático. Um DBA experiente deve restaurar o banco de dados no servidor com falha. Quando os arquivos do banco de dados estão intactos, alguns produtos podem reintegrar automaticamente o antigo servidor primário, por exemplo o Oracle Data Guard com Flashback Database.

### Qual é a técnica de replicação de dados em nível de disco? {#what-is-the-data-replication-technique-at-disk-level}

As modificações dentro de um disco são replicadas entre dois servidores. Um exemplo é o [software de código aberto DRBD](<https://linbit.com/drbd/>).

Para evitar qualquer perda de dados em um failover automático, a replicação entre os discos deve ser síncrona.

Essa técnica pode replicar bancos de dados, bem como outros arquivos. Mas ela tem um forte impacto na organização dos dados do aplicativo. Todos os dados devem ser armazenados no disco replicado. Isso pode ser impossível se alguns dados a serem replicados estiverem no disco do sistema, porque cada servidor deve manter seu próprio disco do sistema.

São necessárias competências específicas para configurar um disco replicado com um sistema de arquivos. Também são necessárias competências para mover os dados da aplicação para o disco replicado.

### Qual é a técnica de replicação de dados em nível de arquivo? {#what-is-the-data-replication-technique-at-file-level}

As modificações nos arquivos são replicadas entre dois servidores. Um exemplo é o [software de alta disponibilidade SafeKit](</pt-br/>).

Para evitar qualquer perda de dados em um failover automático, é necessária [a replicação síncrona em tempo real](</pt-br/best-practises/synchronous-replication-vs-asynchronous-replication/>).

Essa técnica pode replicar bancos de dados, bem como outros arquivos. Ela não tem impacto na organização dos dados de um aplicativo. Por exemplo, a replicação de arquivos em tempo real funciona mesmo se os dados do aplicativo estiverem no disco do sistema.

A solução é muito simples de configurar. Você só precisa configurar os caminhos dos diretórios a serem replicados.

## Tabelas comparativas entre técnicas de replicação de dados {#comparative-tables-between-data-replication-techniques}


{{%  insert-safekit-mirror-comparison-table-pt-br  %}}

## FAQ: replicação de banco de dados ou replicação de arquivos {#faq-database-replication-vs-file-replication}

### Como o SafeKit se compara ao SQL Server Always On, ao Oracle Data Guard ou à replicação do PostgreSQL ou do MySQL? {#how-does-safekit-compare-with-database-replication}

**O SafeKit replica todo o aplicativo, não apenas o banco de dados, em dois servidores e com as edições padrão dos bancos de dados.** Os grupos de disponibilidade SQL Server Always On, o Oracle Data Guard, a replicação por streaming do PostgreSQL e o MySQL InnoDB Cluster replicam o log de transações de um único mecanismo de banco de dados. Seu failover automático geralmente exige componentes adicionais: Windows Server Failover Clustering para o SQL Server, Enterprise Edition e um observador em um terceiro computador para o Oracle Data Guard, uma ferramenta externa como o Patroni para o PostgreSQL e pelo menos três instâncias para o MySQL InnoDB Cluster. O SafeKit replica os arquivos do banco de dados junto com os arquivos de configuração e outros dados do aplicativo, de forma síncrona e em tempo real. Ele reinicia o banco de dados e os serviços do aplicativo no outro servidor e ressincroniza automaticamente o servidor com falha quando ele retorna. A replicação nativa do banco de dados continua sendo a melhor escolha quando são necessárias réplicas legíveis ou mais de duas cópias do banco de dados.

Microsoft, SQL Server e Windows Server são marcas comerciais da Microsoft Corporation. Oracle e MySQL são marcas registradas da Oracle e/ou de suas afiliadas. PostgreSQL é uma marca registrada da PostgreSQL Community Association of Canada. DRBD é uma marca registrada da LINBIT.

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}