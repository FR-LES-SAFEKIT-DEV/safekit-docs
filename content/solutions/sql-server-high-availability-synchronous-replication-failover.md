---
title: "SQL Server high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/sql-server-high-availability-synchronous-replication-failover/"
aliases:
  - "/products/high-availability-software-for-application-clustering/sql-server-high-availability-synchronous-replication-failover/"
description: "SQL Server high availability with SafeKit: 2-node synchronous replication and automatic failover for every edition, including Express and Standard, with no SAN."
category: "solutions"
lang: "en"
topics: "What SafeKit protects in a SQL Server deployment, How the sqlserver.safe module works, What happens during a SQL Server failover, Native high availability for SQL Server vs. SafeKit, When SafeKit is not the right choice for SQL Server, SQL Server high availability FAQ, Related pages"
hashpart: "what-safekit-protects-sqlserver, sqlserver-safe-module, sqlserver-failover-sequence, native-sqlserver-high-availability-vs-safekit, sqlserver-safekit-limits, sqlserver-ha-faq, related-pages"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below"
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

# SQL Server high availability with zero data loss {#sql-server-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protects Microsoft SQL Server with a two-server mirror cluster using synchronous replication and automatic failover, without shared storage.

If a server fails, SafeKit transfers the virtual IP address and restarts SQL Server on the other server. The solution works with all SQL Server editions.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit mirror cluster for Microsoft SQL Server: virtual IP, automatic failover, automatic failback and real-time replication](/images/en/safekit-sql-server-6-1024.svg "w:512")

## What SafeKit protects in a SQL Server deployment {#what-safekit-protects-sqlserver}

SQL Server is installed on both servers, in the same way. SafeKit does not replicate the SQL Server software. It replicates only the folders that change while SQL Server runs:

  * the **data files** (`.mdf`, `.ndf`) of your databases,
  * the **transaction log files** (`.ldf`),
  * the **system databases** (`master`, `msdb`, `model`), so that logins, SQL Server Agent jobs and settings are also on the other server.

Replication is synchronous and at byte level. A write is acknowledged only when it is on both servers, so a committed transaction is never lost (RPO = 0).

Clients connect to SQL Server through a **virtual IP address**. After a failover, they reconnect to the same address, with no change on the client side.

<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/">⚡ Quick installation guide: SQL Server (sqlserver.safe) ></a>

## How the sqlserver.safe module works {#sqlserver-safe-module}

The **sqlserver.safe** module is a ready-to-use SafeKit configuration for Microsoft SQL Server on Windows. You set a few values in the SafeKit web console:

| Setting | Value in sqlserver.safe |
|---|---|
| SQL Server services started by SafeKit (SERVICES macro) | `MSSQLServer` by default, for the default instance. For a named instance, enter `MSSQL$<instance>`. |
| Start at boot | SafeKit sets these services to **Manual**. |
| Process checker | Monitors `sqlservr.exe`. If it stops, SafeKit restarts SQL Server. |
| Virtual IP address | Clients and applications connect to it, for example on port 1433 for the default instance. |
| Replicated folders | By default, the `DATA` and `Log` folders of a SQL Server 2022 default instance (`C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` and `...\MSSQL\Log`). Change them for your version, instance and database folders. |

To restart other services with SQL Server, for example SQL Server Agent (`SQLSERVERAGENT`, or `SQLAgent$<instance>` for a named instance), add them to the SERVICES list.

The `start_prim` and `stop_prim` scripts of the module are generic: they start the services in the order of the SERVICES list and stop them in the reverse order. If a service does not start, SafeKit stops the module and logs the error. You do not need to write scripts. If you need a specific startup or shutdown sequence, you can customize `start_prim` and `stop_prim` from the web console.

### Protecting an application based on SQL Server {#sqlserver-based-application}

If your application uses SQL Server, SafeKit can protect the whole application, not only the database:

  * **Application services:** add the services of your application to the SERVICES list, after the SQL Server services. SafeKit starts them after SQL Server, stops them before SQL Server and fails them over together with the database.
  * **Application folders:** add the folders of your application (files, configuration, documents) to the replicated folders, in addition to the SQL Server database folders. SafeKit replicates them synchronously, like the database.
  * **Application checkers:** add a process checker for each process of your application, like the `sqlservr.exe` checker of the module. For a deeper test, add a TCP checker on the port of your application, or a custom checker: a script that you write to test the application, for example with a SQL query or an HTTP request. When a checker detects a failure, SafeKit restarts the application on the same server or fails it over to the other server.

This is a real difference with the native SQL Server solutions. Always On availability groups and failover cluster instances protect SQL Server only: the application servers, their services and their files need another high availability solution.

## What happens during a SQL Server failover {#sqlserver-failover-sequence}

  1. **Normal operation:** SQL Server runs on the primary server. SafeKit replicates every write to the replicated folders to the secondary server in real time.
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If a SQL Server process fails, SafeKit first restarts SQL Server on the same server.
  3. **Failover:** the secondary server takes the virtual IP address and starts the SQL Server services.
  4. **Recovery:** SQL Server starts and runs its normal crash recovery from the transaction logs. As the logs were replicated synchronously, every committed transaction is there.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. SQL Server keeps running during this time.

The failover time is the detection time plus the SQL Server startup and recovery time.

For details on replication, heartbeats and split-brain protection, see the [mirror cluster architecture](/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native high availability for SQL Server vs. SafeKit {#native-sqlserver-high-availability-vs-safekit}

SQL Server has native high availability options. They are the right choice in some cases, for example to get readable replicas, more than two nodes or a very short database failover. **SafeKit** is a simpler fit when you want a single 2-node solution that protects the database or the application together with its files, with any edition and no shared storage.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
SQL Server Always On availability groups | Yes | 2 servers + quorum witness | Enterprise Edition (Basic availability groups in Standard Edition: one database per group)  
SQL Server Always On failover cluster instances | Yes | 2 servers + quorum witness | Shared storage  
SafeKit | Yes | 2 servers | Fails over the whole application: the database, other application services and their data folders; all editions

Learn more: [SafeKit, an alternative to Always On for SQL Server Express and Standard](</best-practises/alternative-always-on-sql-server-express-standard-editions/>).

## When SafeKit is not the right choice for SQL Server {#sqlserver-safekit-limits}

  * **You need a readable secondary** for reports or backups: use Always On availability groups (Enterprise Edition).
  * **You need more than two nodes:** use Always On availability groups or a failover cluster instance.
  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication.
  * **The database is very large:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s.

Check the licensing terms of Microsoft for the secondary server. An alternative is VM-level high availability with the [hyperv.safe](/solutions/hyper-v-replication-automatic-failover-load-balancing/) module: SQL Server is installed only once, in a virtual machine, and SafeKit replicates and fails over the whole virtual machine. The failover takes longer, because the whole virtual machine restarts.

See all the limits in the [SQL Server quick installation guide](/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/#safekit-ha-limitations).

## SQL Server high availability FAQ {#sqlserver-ha-faq}

### Does SafeKit work with SQL Server Express and Standard? {#sqlserver-express-standard}

Yes. SafeKit replicates the files of the databases, so it works with every SQL Server edition, including Express. Always On availability groups with several databases and readable secondaries require the Enterprise Edition. See also [SafeKit, an alternative to Always On for SQL Server Express and Standard](/best-practises/alternative-always-on-sql-server-express-standard-editions/).

### Can I protect a named instance or several instances? {#sqlserver-named-instances}

Yes. Enter the service of each instance (`MSSQL$<instance>`) in the SERVICES list and add the folders of each instance to the replicated folders.

### Are SQL Server Agent jobs and logins failed over? {#sqlserver-agent-logins}

Yes, if the system databases are in the replicated folders. Add the SQL Server Agent service to the SERVICES list so that the jobs run on the new primary server.

### Do I need Active Directory or a Windows failover cluster? {#sqlserver-no-ad}

No. SafeKit does not use Windows Server Failover Clustering and does not need a domain, a quorum witness or shared storage.

### Can SafeKit protect SQL Server on Linux? {#sqlserver-linux}

Yes. The sqlserver.safe module is for Windows. On Linux, start from the generic **mirror.safe** module: enter the `mssql-server` service in the SERVICES list, add a checker on the `sqlservr` process and replicate the `/var/opt/mssql` folder, which holds the databases and their logs.

### Can SafeKit also protect the application that uses SQL Server? {#sqlserver-application-protection}

Yes. See [Protecting an application based on SQL Server](#sqlserver-based-application).

## Related pages {#related-pages}

  * [Quick installation guide: SQL Server (sqlserver.safe)](/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [PostgreSQL high availability](/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL high availability](/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [MariaDB high availability](/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Firebird high availability](/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Oracle high availability](/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [All SafeKit high availability solutions](/solutions/)

Microsoft and SQL Server are trademarks of the Microsoft group of companies.

{{%  insert-safekit-4-buttons-en  %}}