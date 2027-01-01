---
title: "MariaDB high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
aliases:
  - "/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
  - "/products/high-availability-software-for-application-clustering/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "MariaDB high availability with SafeKit: 2-node synchronous replication and automatic failover, with no Galera third node, no MaxScale and no SAN."
category: "solutions"
lang: "en"
topics: "What SafeKit protects in a MariaDB deployment, How the mysql.safe module works for MariaDB, What happens during a MariaDB failover, Native high availability for MariaDB vs. SafeKit, When SafeKit is not the right choice for MariaDB, MariaDB high availability FAQ, Related pages"
hashpart: "what-safekit-protects-mariadb, mariadb-safe-module, mariadb-failover-sequence, native-mariadb-high-availability-vs-safekit, mariadb-safekit-limits, mariadb-ha-faq, related-pages"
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
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}, {"name": "MariaDB replication", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# MariaDB high availability with zero data loss {#mariadb-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protects MariaDB with a two-server mirror cluster using synchronous replication and automatic failover, without shared storage.

If a server fails, SafeKit transfers the virtual IP address and restarts MariaDB on the other server. The solution works on Windows and Linux.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit mirror cluster for MariaDB: virtual IP, automatic failover, automatic failback and real-time replication](/images/en/safekit-mariadb-1024.svg "w:512")

## What SafeKit protects in a MariaDB deployment {#what-safekit-protects-mariadb}

MariaDB is installed on both servers, in the same way. SafeKit does not replicate the MariaDB software. It replicates the **MariaDB data directory**, which contains:

  * the **databases** and the InnoDB tablespaces,
  * the **InnoDB redo log** and the **binary logs**,
  * on Windows, the `my.ini` configuration file, which is in the data folder by default.

Replication is synchronous and at byte level. A write is acknowledged only when it is on both servers, so a committed transaction is never lost (RPO = 0).

Clients connect to MariaDB through a **virtual IP address**. After a failover, they reconnect to the same address, with no change on the client side.

<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-mariadb/">⚡ Quick installation guide: MariaDB (mysql.safe) ></a>

## How the mysql.safe module works for MariaDB {#mariadb-safe-module}

MariaDB uses the **mysql.safe** module, a ready-to-use SafeKit configuration for MySQL and MariaDB. It exists for Windows and Linux. You set a few values in the SafeKit web console:

| Setting | Windows | Linux |
|---|---|---|
| MariaDB services started by SafeKit (SERVICES macro) | Enter the name of your MariaDB service, `MariaDB` by default. | Enter `mariadb`, the name of the MariaDB systemd service. |
| Start at boot | SafeKit sets these services to **Manual**. | SafeKit **disables** the start at boot of these services. |
| Process checker | Enter `mariadbd.exe` (MariaDB 10.5 and later) or `mysqld.exe`. | Enter `mariadbd` (MariaDB 10.5 and later) or `mysqld`. |
| Virtual IP address | Clients and applications connect to it, on port 3306 by default. | Same as Windows. |
| Replicated folders | Enter the data folder, for example `C:\Program Files\MariaDB <version>\data`. | `/var/lib/mysql` by default. |

To restart other services with MariaDB, add them to the SERVICES list.

The `start_prim` and `stop_prim` scripts of the module are generic: they start the services in the order of the SERVICES list and stop them in the reverse order. If a service does not start, SafeKit stops the module and logs the error. You do not need to write scripts. If you need a specific startup or shutdown sequence, you can customize `start_prim` and `stop_prim` from the web console.

### Protecting an application based on MariaDB {#mariadb-based-application}

If your application uses MariaDB, SafeKit can protect the whole application, not only the database:

  * **Application services:** add the services of your application to the SERVICES list, after the MariaDB services. SafeKit starts them after MariaDB, stops them before MariaDB and fails them over together with the database.
  * **Application folders:** add the folders of your application (files, configuration, documents) to the replicated folders, in addition to the MariaDB database folders. SafeKit replicates them synchronously, like the database.
  * **Application checkers:** add a process checker for each process of your application, like the `mariadbd` checker of the module. For a deeper test, add a TCP checker on the port of your application, or a custom checker: a script that you write to test the application, for example with a SQL query or an HTTP request. When a checker detects a failure, SafeKit restarts the application on the same server or fails it over to the other server.

This is a real difference with the native MariaDB solutions. MariaDB replication, MaxScale and Galera Cluster protect MariaDB only: the application servers, their services and their files need another high availability solution.

## What happens during a MariaDB failover {#mariadb-failover-sequence}

  1. **Normal operation:** MariaDB runs on the primary server. SafeKit replicates every write to the replicated folders to the secondary server in real time.
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If a MariaDB process fails, SafeKit first restarts MariaDB on the same server.
  3. **Failover:** the secondary server takes the virtual IP address and starts the MariaDB services.
  4. **Recovery:** MariaDB starts and InnoDB performs its normal crash recovery from the redo log. As the redo log was replicated synchronously, every committed transaction is there.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. MariaDB keeps running during this time.

The failover time is the detection time plus the MariaDB startup and recovery time.

For details on replication, heartbeats and split-brain protection, see the [mirror cluster architecture](/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native high availability for MariaDB vs. SafeKit {#native-mariadb-high-availability-vs-safekit}

MariaDB has native high availability options. They are the right choice in some cases, for example to get readable replicas, more than two nodes or a very short database failover. **SafeKit** is a simpler fit when you want a single 2-node solution that protects the database or the application together with its files, with any edition and no shared storage.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
MariaDB replication + MaxScale | Yes, with MariaDB MaxScale | 2 servers + MaxScale | Database only  
MariaDB Galera Cluster | Yes | 3 servers | Database only; multi-primary  
SafeKit | Yes | 2 servers | Fails over the whole application: the database, other application services and their data folders; all editions

## When SafeKit is not the right choice for MariaDB {#mariadb-safekit-limits}

  * **You need read replicas** to spread the read load: use MariaDB replication. With SafeKit, the secondary server is a standby copy that MariaDB does not open.
  * **You need more than two nodes or multi-primary writes:** use MariaDB Galera Cluster.
  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication.
  * **The database is very large:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s.

An alternative is VM-level high availability with the [hyperv.safe](/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) or [kvm.safe](/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux) module: MariaDB is installed only once, in a virtual machine, and SafeKit replicates and fails over the whole virtual machine. You do not configure the MariaDB services, checkers and folders: the whole server is protected as it is. The failover takes longer, because the whole virtual machine restarts.

See all the limits in the [MariaDB quick installation guide](/quick-install/safekit-quick-installation-guide-with-mariadb/#safekit-ha-limitations).

## MariaDB high availability FAQ {#mariadb-ha-faq}

### Why does MariaDB use the mysql.safe module? {#mariadb-mysql-module}

MariaDB is compatible with MySQL and is managed in the same way: a service, a process and a data directory. You only change the service name, the checker and the data folder in the module.

### Do I need a third server or MaxScale? {#mariadb-no-third-server}

No. Galera Cluster needs at least three servers, and automatic failover with replication needs MaxScale. SafeKit needs two servers and provides the virtual IP address itself.

### Can SafeKit also protect the application that uses MariaDB? {#mariadb-application-protection}

Yes. See [Protecting an application based on MariaDB](#mariadb-based-application).

## Related pages {#related-pages}

  * [Quick installation guide: MariaDB (mysql.safe)](/quick-install/safekit-quick-installation-guide-with-mariadb/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server high availability](/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [PostgreSQL high availability](/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL high availability](/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Firebird high availability](/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Oracle high availability](/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [All SafeKit high availability solutions](/solutions/)

{{%  insert-safekit-4-buttons-en  %}}