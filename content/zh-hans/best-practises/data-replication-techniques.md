---
title: "高可用数据复制技术"
canonical: "https://safekit.eviden.com/zh-hans/best-practises/data-replication-techniques/"
description: "数据库、磁盘和文件复制对比：SQL Server Always On、Oracle Data Guard、PostgreSQL、MySQL 与 SafeKit 复制。"
category: "best-practises"
lang: "zh-hans"
topics: "数据库级、磁盘级还是文件级的数据复制技术？, 数据复制技术对比表, FAQ：数据库复制还是文件复制"
hashpart: "data-replication-techniques-at-database-level-disk-level-or-file-level, comparative-tables-between-data-replication-techniques, faq-database-replication-vs-file-replication"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.15 | Translation LLM | 54 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-data-replication-techniques.jpg"
display_image: "/images/en/safekit-data-replication-techniques.webp"
image_alt: "用于高可用性的数据库级、文件级和磁盘级数据复制技术"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "SafeKit 与 SQL Server Always On、Oracle Data Guard、PostgreSQL 或 MySQL 复制相比如何？", "answer": "**SafeKit 复制整个应用程序，而不仅仅是数据库，只需两台服务器和标准版数据库**。SQL Server Always On 可用性组、Oracle Data Guard、PostgreSQL 流复制和 MySQL InnoDB Cluster 复制的是单个数据库引擎的事务日志。它们的自动故障转移通常需要额外的组件：SQL Server 需要 Windows Server Failover Clustering，Oracle Data Guard 需要 Enterprise Edition 和第三台计算机上的观察器，PostgreSQL 需要 Patroni 等外部工具，MySQL InnoDB Cluster 需要至少三个实例。SafeKit 以同步和实时的方式，将数据库文件与配置文件及其他应用程序数据一起复制。它在另一台服务器上重新启动数据库和应用程序服务，并在故障服务器恢复后自动重新同步。当需要可读副本或两个以上的数据库副本时，数据库原生复制仍是更好的选择。"}]
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# 高可用数据复制技术 {#data-replication-techniques-for-high-availability}

<div class="hero">

<div class="hero-copy">

比较数据库级、磁盘级和文件级数据复制技术，以及 SafeKit 如何在无共享存储的情况下实现同步复制和故障转移。

</div>

![用于高可用性的数据库级、文件级和磁盘级数据复制技术](/images/en/safekit-data-replication-techniques.webp)

</div>

![数据库级、磁盘级和文件级数据复制与SafeKit](/images/zh-hans/data-replication-techniques.svg "w:728")

## 数据库级、磁盘级还是文件级的数据复制技术？ {#data-replication-techniques-at-database-level-disk-level-or-file-level}

### 概述 {#overview}

本文比较了高可用性集群中数据库级、磁盘级和文件级数据复制技术的优缺点。它着眼于三个标准：故障转移、回切和实施的简易性。


下表详细解释了高可用性软件产品 SafeKit 所采用的数据复制技术。

### 什么是数据库层面的数据复制技术？ {#what-is-the-data-replication-technique-at-database-level}

数据库管理系统在两台服务器之间复制其日志文件。[SQL Server 事务日志](<https://learn.microsoft.com/en-us/sql/relational-databases/logs/the-transaction-log-sql-server>)就是一个示例。

最广泛使用的数据库复制功能包括 Microsoft SQL Server Always On 可用性组、Oracle Data Guard、PostgreSQL 流复制和 MySQL InnoDB Cluster。它们将事务日志复制到一台或多台备用服务器，其自动故障转移通常需要额外的组件：

| 数据库复制 | 同步模式 | 自动故障转移 | 主要要求 |
|---|---|---|---|
| SQL Server Always On 可用性组 | 是（同步提交） | 是 | Windows Server Failover Clustering（Linux 上为 Pacemaker）。在 Standard 版中，基本可用性组限制为 2 个副本，每组 1 个数据库 |
| Oracle Data Guard | 是（Maximum Availability 或 Maximum Protection） | 是，需使用快速启动故障转移 | Enterprise Edition。第三台计算机上的观察器。使用 Flashback Database 自动恢复原主数据库 |
| PostgreSQL 流复制 | 是，需配置同步备用服务器 | 未内置 | Patroni（配合 etcd 集群）、repmgr 或 pg_auto_failover 等外部工具 |
| MySQL InnoDB Cluster（Group Replication） | 是（成员之间达成共识） | 是 | 至少 3 个 MySQL 实例才能容忍一次故障。使用 MySQL Router 重定向客户端 |

自动故障转移需要同步复制。否则，故障转移后，辅助服务器上最后一次提交的事务数据将丢失。

此技术可复制数据库，但不能复制应用程序的其他数据。但是，许多应用程序的故障转移还需要复制其他数据，例如配置文件。

当服务器崩溃并丢失一些数据库文件时，回切不是自动的。熟练的 DBA 必须在故障服务器上恢复数据库。当数据库文件完好无损时，一些产品可以自动恢复原主服务器，例如使用 Flashback Database 的 Oracle Data Guard。

### 什么是磁盘级数据复制技术？ {#what-is-the-data-replication-technique-at-disk-level}

磁盘内部的修改会在两台服务器之间进行复制。[DRBD 开源软件](<https://linbit.com/drbd/>)就是一个例子。

为避免自动故障转移时发生任何数据丢失，磁盘之间的复制必须是同步的。

此技术可以复制数据库以及其他文件。但它对应用程序数据的组织有很大影响。所有数据都必须存储在复制的磁盘上。如果某些要复制的数据位于系统磁盘上，则这可能是不可能的，因为每个服务器都必须保留其自己的系统磁盘。

配置带有文件系统的复制磁盘需要特定的技能。将应用程序数据移动到复制磁盘也需要技能。

### 什么是文件级数据复制技术？ {#what-is-the-data-replication-technique-at-file-level}

文件内部的修改会在两台服务器之间进行复制。[SafeKit 高可用性软件](</zh-hans/>)就是一个例子。

为避免自动故障转移时发生任何数据丢失，需要进行[实时同步复制](</zh-hans/best-practises/synchronous-replication-vs-asynchronous-replication/>)。

此技术可以复制数据库以及其他文件。它不会影响应用程序的数据组织。例如，即使应用程序数据位于系统磁盘上，实时文件复制也能正常工作。

该解决方案的配置非常简单。您只需配置要复制的目录路径。

## 数据复制技术对比表 {#comparative-tables-between-data-replication-techniques}


{{%  insert-safekit-mirror-comparison-table-zh-hans  %}}

## FAQ：数据库复制还是文件复制 {#faq-database-replication-vs-file-replication}

### SafeKit 与 SQL Server Always On、Oracle Data Guard、PostgreSQL 或 MySQL 复制相比如何？ {#how-does-safekit-compare-with-database-replication}

**SafeKit 复制整个应用程序，而不仅仅是数据库，只需两台服务器和标准版数据库**。SQL Server Always On 可用性组、Oracle Data Guard、PostgreSQL 流复制和 MySQL InnoDB Cluster 复制的是单个数据库引擎的事务日志。它们的自动故障转移通常需要额外的组件：SQL Server 需要 Windows Server Failover Clustering，Oracle Data Guard 需要 Enterprise Edition 和第三台计算机上的观察器，PostgreSQL 需要 Patroni 等外部工具，MySQL InnoDB Cluster 需要至少三个实例。SafeKit 以同步和实时的方式，将数据库文件与配置文件及其他应用程序数据一起复制。它在另一台服务器上重新启动数据库和应用程序服务，并在故障服务器恢复后自动重新同步。当需要可读副本或两个以上的数据库副本时，数据库原生复制仍是更好的选择。

Microsoft、SQL Server 和 Windows Server 是 Microsoft Corporation 的商标。Oracle 和 MySQL 是 Oracle 和/或其附属公司的注册商标。PostgreSQL 是 PostgreSQL Community Association of Canada 的注册商标。DRBD 是 LINBIT 的注册商标。

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}