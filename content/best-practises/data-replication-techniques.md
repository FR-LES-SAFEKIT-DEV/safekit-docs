---
title: "Data replication techniques for high availability"
canonical: "https://safekit.eviden.com/best-practises/data-replication-techniques/"
aliases:
  - "/data-replication-techniques/"
  - "/products/high-availability-software-for-application-clustering/data-replication-techniques/"
description: "Database, disk and file replication compared: SQL Server Always On, Oracle Data Guard, PostgreSQL and MySQL vs SafeKit replication."
category: "best-practises"
lang: "en"
topics: "Data replication techniques at database level disk level or file level?, Comparative tables between data replication techniques, FAQ: database replication or file replication"
hashpart: "data-replication-techniques-at-database-level-disk-level-or-file-level, comparative-tables-between-data-replication-techniques, faq-database-replication-vs-file-replication"
image: "/images/en/safekit-data-replication-techniques.jpg"
display_image: "/images/en/safekit-data-replication-techniques.webp"
image_alt: "Data replication techniques for high availability at database level, file level and disk level"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "How does SafeKit compare with SQL Server Always On, Oracle Data Guard, PostgreSQL or MySQL replication?", "answer": "**SafeKit replicates the whole application, not only the database, on two servers and with standard database editions.** SQL Server Always On availability groups, Oracle Data Guard, PostgreSQL streaming replication and MySQL InnoDB Cluster replicate the transaction log of a single database engine. Their automatic failover usually requires additional components: Windows Server Failover Clustering for SQL Server, Enterprise Edition and an observer on a third computer for Oracle Data Guard, an external tool such as Patroni for PostgreSQL, and at least three instances for MySQL InnoDB Cluster. SafeKit replicates the database files together with the configuration files and other application data, synchronously and in real time. It restarts the database and the application services on the other server, and resynchronizes the failed server automatically when it comes back. Native database replication remains the better choice when readable replicas or more than two copies of the database are required."}]
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Data replication techniques for high availability {#data-replication-techniques-for-high-availability}

<div class="hero">

<div class="hero-copy">

Data replication techniques compared at database, disk and file level, and how SafeKit provides synchronous replication and failover without shared storage.

</div>

![Data replication techniques for high availability at database level, file level and disk level](/images/en/safekit-data-replication-techniques.webp)

</div>

![Data replication techniques at database, disk and file level with SafeKit](/images/en/data-replication-techniques.svg "w:728")

## Data replication techniques at database level, disk level or file level? {#data-replication-techniques-at-database-level-disk-level-or-file-level}

### Overview {#overview}

This article compares the pros and cons of data replication techniques at database level, disk level and file level in high availability clusters. It looks at three criteria: failover, failback and simplicity of implementation.


The comparison tables below explain in detail the data replication techniques implemented by SafeKit, a high availability software product.

### What is the data replication technique at database level? {#what-is-the-data-replication-technique-at-database-level}

The database management system replicates its log files between two servers. An example is the [SQL Server transaction log](<https://learn.microsoft.com/en-us/sql/relational-databases/logs/the-transaction-log-sql-server>).

The most widely used database replication features are Microsoft SQL Server Always On availability groups, Oracle Data Guard, PostgreSQL streaming replication and MySQL InnoDB Cluster. They replicate the transaction log to one or more standby servers, and their automatic failover usually requires additional components:

| Database replication | Synchronous mode | Automatic failover | Main requirements |
|---|---|---|---|
| SQL Server Always On availability groups | Yes (synchronous-commit) | Yes | Windows Server Failover Clustering (Pacemaker on Linux). With Standard edition, basic availability groups are limited to 2 replicas and 1 database per group |
| Oracle Data Guard | Yes (Maximum Availability or Maximum Protection) | Yes, with fast-start failover | Enterprise Edition. Observer on a third computer. Flashback Database to reinstate the former primary automatically |
| PostgreSQL streaming replication | Yes, when synchronous standbys are configured | Not built in | External tool such as Patroni (with an etcd cluster), repmgr or pg_auto_failover |
| MySQL InnoDB Cluster (Group Replication) | Yes (consensus between members) | Yes | At least 3 MySQL instances to tolerate one failure. MySQL Router to redirect clients |

Automatic failover requires synchronous replication. Otherwise, the data of the last committed transactions is lost on the secondary server after a failover.

This technique replicates a database, but not the other data of an application. However, the failover of many applications also requires other data to be replicated, such as configuration files.

When a server crashes and loses some database files, the failback is not automatic. A skilled DBA must restore the database on the failed server. When the database files are intact, some products can reinstate the former primary automatically, for example Oracle Data Guard with Flashback Database.

### What is the data replication technique at disk level? {#what-is-the-data-replication-technique-at-disk-level}

The modifications inside a disk are replicated between two servers. An example is the [DRBD open source software](<https://linbit.com/drbd/>).

To avoid any data loss on automatic failover, the replication between the disks must be synchronous.

This technique can replicate databases as well as other files. But it has a strong impact on the organization of application data. All data must be stored on the replicated disk. This may be impossible if some data to replicate is on the system disk, because each server must keep its own system disk.

Specific skills are required to configure a replicated disk with a file system. Skills are also required to move the application data to the replicated disk.

### What is the data replication technique at file level? {#what-is-the-data-replication-technique-at-file-level}

The modifications inside files are replicated between two servers. An example is the [SafeKit high availability software](</>).

To avoid any data loss on automatic failover, [real-time synchronous replication](</best-practises/synchronous-replication-vs-asynchronous-replication/>) is required.

This technique can replicate databases as well as other files. It has no impact on the data organization of an application. For example, real-time file replication works even if the application data is on the system disk.

The solution is very simple to configure. You only configure the paths of the directories to replicate.

## Comparative tables between data replication techniques {#comparative-tables-between-data-replication-techniques}


{{%  insert-safekit-mirror-comparison-table-en  %}}

## FAQ: database replication or file replication {#faq-database-replication-vs-file-replication}

### How does SafeKit compare with SQL Server Always On, Oracle Data Guard, PostgreSQL or MySQL replication? {#how-does-safekit-compare-with-database-replication}

**SafeKit replicates the whole application, not only the database, on two servers and with standard database editions.** SQL Server Always On availability groups, Oracle Data Guard, PostgreSQL streaming replication and MySQL InnoDB Cluster replicate the transaction log of a single database engine. Their automatic failover usually requires additional components: Windows Server Failover Clustering for SQL Server, Enterprise Edition and an observer on a third computer for Oracle Data Guard, an external tool such as Patroni for PostgreSQL, and at least three instances for MySQL InnoDB Cluster. SafeKit replicates the database files together with the configuration files and other application data, synchronously and in real time. It restarts the database and the application services on the other server, and resynchronizes the failed server automatically when it comes back. Native database replication remains the better choice when readable replicas or more than two copies of the database are required.

Microsoft, SQL Server and Windows Server are trademarks of Microsoft Corporation. Oracle and MySQL are registered trademarks of Oracle and/or its affiliates. PostgreSQL is a registered trademark of the PostgreSQL Community Association of Canada. DRBD is a registered trademark of LINBIT.

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}