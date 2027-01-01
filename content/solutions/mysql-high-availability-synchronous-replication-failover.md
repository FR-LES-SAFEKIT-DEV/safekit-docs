---
title: "MySQL high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/mysql-high-availability-synchronous-replication-failover/"
description: "MySQL high availability with SafeKit: 2-node synchronous replication and automatic failover for Community or Enterprise, with no InnoDB Cluster or SAN."
category: "solutions"
lang: "en"
topics: "What SafeKit protects in a MySQL deployment, How the mysql.safe module works, What happens during a MySQL failover, Native high availability for MySQL vs. SafeKit, When SafeKit is not the right choice for MySQL, MySQL high availability FAQ, Related pages"
hashpart: "what-safekit-protects-mysql, mysql-safe-module, mysql-failover-sequence, native-mysql-high-availability-vs-safekit, mysql-safekit-limits, mysql-ha-faq, related-pages"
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
schemaMentions: [{"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "MySQL replication", "maker": "Oracle"}]
schemaApplications: ["MySQL"]
---

# MySQL high availability with zero data loss {#mysql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protects MySQL with a two-server mirror cluster using synchronous replication and automatic failover, without shared storage.

If a server fails, SafeKit transfers the virtual IP address and restarts MySQL on the other server. The solution works on Windows and Linux.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit mirror cluster for MySQL: virtual IP, automatic failover, automatic failback and real-time replication](/images/en/safekit-mysql-1024.svg "w:512")

## What SafeKit protects in a MySQL deployment {#what-safekit-protects-mysql}

MySQL is installed on both servers, in the same way. SafeKit does not replicate the MySQL software. It replicates the **MySQL data directory**, which contains:

  * the **databases** and the InnoDB tablespaces,
  * the **InnoDB redo logs** and the **binary logs**,
  * on Windows, the `my.ini` configuration file, which is in the same folder by default.

Replication is synchronous and at byte level. A write is acknowledged only when it is on both servers, so a committed transaction is never lost (RPO = 0).

Clients connect to MySQL through a **virtual IP address**. After a failover, they reconnect to the same address, with no change on the client side.

<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-mysql/">⚡ Quick installation guide: MySQL (mysql.safe) ></a>

## How the mysql.safe module works {#mysql-safe-module}

The **mysql.safe** module is a ready-to-use SafeKit configuration for MySQL. It exists for Windows and Linux. You set a few values in the SafeKit web console:

| Setting | Windows | Linux |
|---|---|---|
| MySQL services started by SafeKit (SERVICES macro) | `mysql` by default. Enter the name of your service, for example `MySQL80`. | `mysqld` by default (Red Hat family). On Debian and Ubuntu, the service is `mysql`. |
| Start at boot | SafeKit sets these services to **Manual**. | SafeKit **disables** the start at boot of these services. |
| Process checker | Monitors `mysqld.exe`. | Monitors `mysqld`. |
| Virtual IP address | Clients and applications connect to it, on port 3306 by default. | Same as Windows. |
| Replicated folders | `C:\ProgramData\MySQL\MySQL Server 5.7` by default. Change it for your version, for example `MySQL Server 8.0`. | `/var/lib/mysql` by default. |

To restart other services with MySQL, add them to the SERVICES list.

The `start_prim` and `stop_prim` scripts of the module are generic: they start the services in the order of the SERVICES list and stop them in the reverse order. If a service does not start, SafeKit stops the module and logs the error. You do not need to write scripts. If you need a specific startup or shutdown sequence, you can customize `start_prim` and `stop_prim` from the web console.

### Protecting an application based on MySQL {#mysql-based-application}

If your application uses MySQL, SafeKit can protect the whole application, not only the database:

  * **Application services:** add the services of your application to the SERVICES list, after the MySQL services. SafeKit starts them after MySQL, stops them before MySQL and fails them over together with the database.
  * **Application folders:** add the folders of your application (files, configuration, documents) to the replicated folders, in addition to the MySQL database folders. SafeKit replicates them synchronously, like the database.
  * **Application checkers:** add a process checker for each process of your application, like the `mysqld` checker of the module. For a deeper test, add a TCP checker on the port of your application, or a custom checker: a script that you write to test the application, for example with a SQL query or an HTTP request. When a checker detects a failure, SafeKit restarts the application on the same server or fails it over to the other server.

This is a real difference with the native MySQL solutions. MySQL replication and InnoDB Cluster protect MySQL only: the application servers, their services and their files need another high availability solution.

## What happens during a MySQL failover {#mysql-failover-sequence}

  1. **Normal operation:** MySQL runs on the primary server. SafeKit replicates every write to the replicated folders to the secondary server in real time.
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If a MySQL process fails, SafeKit first restarts MySQL on the same server.
  3. **Failover:** the secondary server takes the virtual IP address and starts the MySQL services.
  4. **Recovery:** MySQL starts and InnoDB performs its normal crash recovery from the redo logs. As the redo logs were replicated synchronously, every committed transaction is there.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. MySQL keeps running during this time.

The failover time is the detection time plus the MySQL startup and recovery time.

For details on replication, heartbeats and split-brain protection, see the [mirror cluster architecture](/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native high availability for MySQL vs. SafeKit {#native-mysql-high-availability-vs-safekit}

MySQL has native high availability options. They are the right choice in some cases, for example to get readable replicas, more than two nodes or a very short database failover. **SafeKit** is a simpler fit when you want a single 2-node solution that protects the database or the application together with its files, with any edition and no shared storage.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
MySQL replication | No: manual or with an external tool | 2 servers | Database only  
MySQL InnoDB Cluster | Yes | 3 servers | Database only  
SafeKit | Yes | 2 servers | Fails over the whole application: the database, other application services and their data folders; all editions

## When SafeKit is not the right choice for MySQL {#mysql-safekit-limits}

  * **You need read replicas** to spread the read load: use MySQL replication. With SafeKit, the secondary server is a standby copy that MySQL does not open.
  * **You need more than two nodes or multi-primary writes:** use MySQL InnoDB Cluster.
  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication.
  * **The database is very large:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s.

If you use MySQL Enterprise Edition, check the licensing terms of Oracle for the secondary server. An alternative is VM-level high availability with the [hyperv.safe](/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) or [kvm.safe](/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux) module: MySQL is installed only once, in a virtual machine, and SafeKit replicates and fails over the whole virtual machine. You do not configure the MySQL services, checkers and folders: the whole server is protected as it is. The failover takes longer, because the whole virtual machine restarts.

See all the limits in the [MySQL quick installation guide](/quick-install/safekit-quick-installation-guide-with-mysql/#safekit-ha-limitations).

## MySQL high availability FAQ {#mysql-ha-faq}

### Does SafeKit work with MySQL Community Edition? {#mysql-community}

Yes. SafeKit replicates the files of the databases, so it works with MySQL Community Edition and MySQL Enterprise Edition.

### Do I need a third server? {#mysql-no-third-server}

No. InnoDB Cluster needs at least three servers. SafeKit needs two servers, with no witness.

### Does SafeKit also work with MariaDB? {#mysql-mariadb}

Yes. The same mysql.safe module protects MariaDB. See [MariaDB high availability](/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/).

### Can SafeKit also protect the application that uses MySQL? {#mysql-application-protection}

Yes. See [Protecting an application based on MySQL](#mysql-based-application).

## Related pages {#related-pages}

  * [Quick installation guide: MySQL (mysql.safe)](/quick-install/safekit-quick-installation-guide-with-mysql/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server high availability](/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [PostgreSQL high availability](/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MariaDB high availability](/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Firebird high availability](/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Oracle high availability](/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [All SafeKit high availability solutions](/solutions/)

Oracle and MySQL are registered trademarks of Oracle and/or its affiliates.

{{%  insert-safekit-4-buttons-en  %}}