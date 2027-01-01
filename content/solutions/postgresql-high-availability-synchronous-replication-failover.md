---
title: "PostgreSQL high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/postgresql-high-availability-synchronous-replication-failover/"
aliases:
  - "/postgresql-high-availability-synchronous-replication-failover/"
  - "/products/high-availability-software-for-application-clustering/postgresql-high-availability-synchronous-replication-failover/"
description: "PostgreSQL high availability with SafeKit: 2-node synchronous replication and automatic failover of the database and its application, no Patroni, etcd or SAN."
category: "solutions"
lang: "en"
topics: "What SafeKit protects in a PostgreSQL deployment, How the postgresql.safe module works, What happens during a PostgreSQL failover, Native high availability for PostgreSQL vs. SafeKit, When SafeKit is not the right choice for PostgreSQL, PostgreSQL high availability FAQ, Related pages"
hashpart: "safekit-mirror-ha-cluster, postgresql-safe-module, safekit-mirror-cluster, native-postgresql-high-availability-vs-safekit, safekit-ha-limitations, postgresql-ha-faq, related-pages"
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
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "PostgreSQL streaming replication", "maker": "PostgreSQL Global Development Group"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}]
schemaApplications: ["PostgreSQL"]
---

# PostgreSQL high availability with zero data loss {#postgresql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protects PostgreSQL with a two-server mirror cluster using synchronous replication and automatic failover, without shared storage.

If a server fails, SafeKit transfers the virtual IP address and restarts PostgreSQL on the other server. The solution works on Windows and Linux.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit mirror cluster for PostgreSQL: virtual IP, automatic failover, automatic failback and real-time replication](/images/en/safekit-postgresql-1024.svg "w:512")

## What SafeKit protects in a PostgreSQL deployment {#safekit-mirror-ha-cluster}

PostgreSQL is installed on both servers, in the same way. SafeKit does not replicate the PostgreSQL software. It replicates the **data directory** of the database cluster (`PGDATA`), which contains:

  * the **databases**,
  * the **write-ahead log** (WAL, `pg_wal`),
  * the configuration files stored in the data directory (`postgresql.conf`, `pg_hba.conf`).

If you use tablespaces outside the data directory, add their folders to the replicated folders.

Replication is synchronous and at byte level. A write is acknowledged only when it is on both servers, so a committed transaction is never lost (RPO = 0).

Clients connect to PostgreSQL through a **virtual IP address**. After a failover, they reconnect to the same address, with no change on the client side.

<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-postgresql/">⚡ Quick installation guide: PostgreSQL (postgresql.safe) ></a>

## How the postgresql.safe module works {#postgresql-safe-module}

The **postgresql.safe** module is a ready-to-use SafeKit configuration for PostgreSQL. It exists for Windows and Linux. You set a few values in the SafeKit web console:

| Setting | Windows | Linux |
|---|---|---|
| PostgreSQL services started by SafeKit (SERVICES macro) | `postgresql-9.5` by default. Enter the name of your service, for example `postgresql-x64-16`. | `postgresql` by default. Enter the name of your systemd service if it is different. |
| Start at boot | SafeKit sets these services to **Manual**. | SafeKit **disables** the start at boot of these services. |
| Process checker | Monitors `pg_ctl.exe`. | Monitors the state of the `postgresql` systemd service. |
| Virtual IP address | Clients and applications connect to it, on port 5432 by default. | Same as Windows. |
| Replicated folders | The data directory, set in the POSTGRESQLDIR macro (`C:\Program Files\PostgreSQL\9.5\data\` by default; change it for your version). `pg_stat_tmp` and `postmaster.pid` are not replicated. | `/var/lib/pgsql/data` by default (Red Hat family). `pg_stat_tmp` is not replicated. On Debian and Ubuntu, enter `/var/lib/postgresql/<version>/main` and add `/etc/postgresql/<version>/main`, which holds the configuration. |
| Forced stop | If the service does not stop, `stop_prim` removes the `postmaster.pid` file and stops the remaining `postgres` processes. | Standard stop of the service. |

To restart other services with PostgreSQL, for example pgBouncer, add them to the SERVICES list.

The `start_prim` and `stop_prim` scripts of the module are generic: they start the services in the order of the SERVICES list and stop them in the reverse order. If a service does not start, SafeKit stops the module and logs the error. You do not need to write scripts. If you need a specific startup or shutdown sequence, you can customize `start_prim` and `stop_prim` from the web console.

### Protecting an application based on PostgreSQL {#postgresql-based-application}

If your application uses PostgreSQL, SafeKit can protect the whole application, not only the database:

  * **Application services:** add the services of your application to the SERVICES list, after the PostgreSQL services. SafeKit starts them after PostgreSQL, stops them before PostgreSQL and fails them over together with the database.
  * **Application folders:** add the folders of your application (files, configuration, documents) to the replicated folders, in addition to the PostgreSQL database folders. SafeKit replicates them synchronously, like the database.
  * **Application checkers:** add a process checker for each process of your application, like the `pg_ctl.exe` (Windows) or `postgresql` service (Linux) checker of the module. For a deeper test, add a TCP checker on the port of your application, or a custom checker: a script that you write to test the application, for example with a SQL query or an HTTP request. When a checker detects a failure, SafeKit restarts the application on the same server or fails it over to the other server.

This is a real difference with the native PostgreSQL solutions. Streaming replication and Patroni protect PostgreSQL only: the application servers, their services and their files need another high availability solution.

## What happens during a PostgreSQL failover {#safekit-mirror-cluster}

  1. **Normal operation:** PostgreSQL runs on the primary server. SafeKit replicates every write to the replicated folders to the secondary server in real time.
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If a PostgreSQL process fails, SafeKit first restarts PostgreSQL on the same server.
  3. **Failover:** the secondary server takes the virtual IP address and starts the PostgreSQL services.
  4. **Recovery:** PostgreSQL starts and replays the write-ahead log, as after a power failure. As the WAL was replicated synchronously, every committed transaction is there.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. PostgreSQL keeps running during this time.

The failover time is the detection time plus the PostgreSQL startup and recovery time.

For details on replication, heartbeats and split-brain protection, see the [mirror cluster architecture](/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native high availability for PostgreSQL vs. SafeKit {#native-postgresql-high-availability-vs-safekit}

PostgreSQL has native high availability options. They are the right choice in some cases, for example to get readable replicas, more than two nodes or a very short database failover. **SafeKit** is a simpler fit when you want a single 2-node solution that protects the database or the application together with its files, with any edition and no shared storage.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
PostgreSQL streaming replication | No: manual or with an external tool | 2 servers | Database only  
Patroni | Yes | 2 database servers + 3-node etcd cluster | Database only; several components (Patroni, etcd, proxy)  
SafeKit | Yes | 2 servers | Fails over the whole application: the database, other application services and their data folders; all editions

## When SafeKit is not the right choice for PostgreSQL {#safekit-ha-limitations}

  * **You need a readable standby** (hot standby) for reports: use PostgreSQL streaming replication. With SafeKit, the secondary server is a standby copy that PostgreSQL does not open.
  * **You need more than two nodes:** use streaming replication with Patroni.
  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication.
  * **The database is very large:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s.

An alternative is VM-level high availability with the [hyperv.safe](/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) or [kvm.safe](/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux) module: PostgreSQL is installed only once, in a virtual machine, and SafeKit replicates and fails over the whole virtual machine. You do not configure the PostgreSQL services, checkers and folders: the whole server is protected as it is. The failover takes longer, because the whole virtual machine restarts.

See all the limits in the [PostgreSQL quick installation guide](/quick-install/safekit-quick-installation-guide-with-postgresql/#safekit-ha-limitations).

## PostgreSQL high availability FAQ {#postgresql-ha-faq}

### Which PostgreSQL versions does SafeKit support? {#postgresql-versions}

SafeKit does not depend on the PostgreSQL version. It starts the PostgreSQL service and replicates its data directory. You enter the service name and the data directory of your version.

### Do I need Patroni, etcd or a proxy? {#postgresql-no-patroni}

No. SafeKit provides the failover, the replication and the virtual IP address with two servers. There is no etcd cluster, no third node and no connection proxy to install.

### Can I protect several PostgreSQL clusters on the same servers? {#postgresql-several-clusters}

Yes. List the service of each cluster in the SERVICES list and add the data directory of each cluster to the replicated folders.

### Can SafeKit also protect the application that uses PostgreSQL? {#postgresql-application-protection}

Yes. See [Protecting an application based on PostgreSQL](#postgresql-based-application).

## Related pages {#related-pages}

  * [Quick installation guide: PostgreSQL (postgresql.safe)](/quick-install/safekit-quick-installation-guide-with-postgresql/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server high availability](/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [MySQL high availability](/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [MariaDB high availability](/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Firebird high availability](/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Oracle high availability](/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [All SafeKit high availability solutions](/solutions/)

{{%  insert-safekit-4-buttons-en  %}}