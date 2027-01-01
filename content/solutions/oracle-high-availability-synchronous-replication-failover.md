---
title: "Oracle high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "Oracle high availability with SafeKit: 2-node synchronous replication and automatic failover for any edition, including SE2, with no RAC, Data Guard or SAN."
category: "solutions"
lang: "en"
topics: "What SafeKit protects in an Oracle deployment, How the oracle.safe module works, What happens during an Oracle failover, Native high availability for Oracle vs. SafeKit, When SafeKit is not the right choice for Oracle, Oracle high availability FAQ, Related pages"
hashpart: "what-safekit-protects-oracle, oracle-safe-module, oracle-failover-sequence, native-oracle-high-availability-vs-safekit, oracle-safekit-limits, oracle-ha-faq, related-pages"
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
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}, {"name": "Oracle Active Data Guard", "maker": "Oracle"}, {"name": "Oracle Automatic Storage Management", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Oracle high availability with zero data loss {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protects Oracle with a two-server mirror cluster using synchronous replication and automatic failover, without shared storage.

If a server fails, SafeKit transfers the virtual IP address and restarts Oracle on the other server. The solution works on Windows and Linux.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit mirror cluster for Oracle: virtual IP, automatic failover, automatic failback and real-time replication](/images/en/safekit-oracle-1024.svg "w:512")

## What SafeKit protects in an Oracle deployment {#what-safekit-protects-oracle}

Oracle is installed on both servers, in the same way. SafeKit does not replicate the Oracle software. It replicates only the folders that change while the database runs:

  * the **datafiles** of your database,
  * the **control files**,
  * the **online redo logs**, and the archived redo logs if you use ARCHIVELOG mode.

Replication is synchronous and at byte level. A write is acknowledged only when it is on both servers, so a committed transaction is never lost (RPO = 0).

Clients connect to Oracle through a **virtual IP address**. After a failover, they reconnect to the same address, with no change on the client side.

<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-oracle/">⚡ Quick installation guide: Oracle (oracle.safe) ></a>

## How the oracle.safe module works {#oracle-safe-module}

The **oracle.safe** module is a ready-to-use SafeKit configuration for Oracle. It exists for Windows and Linux. You set a few values in the SafeKit web console:

| Setting | Windows | Linux |
|---|---|---|
| Oracle services started by SafeKit (SERVICES macro) | `OracleService` by default. Enter the name of your instance service, for example `OracleServiceORCL`. You can add the listener service to the list. | `oracle` by default. Enter the name of your Oracle systemd service, usually `dbora`, which starts the listener and the databases with `dbstart` and `dbshut`. If it does not exist, create it before you configure the module. |
| Start at boot | SafeKit sets these services to **Manual**. | SafeKit **disables** the start at boot of these services. |
| Process checker | Monitors `oracle.exe`. To monitor one instance only, add its SID to the checker. | Monitors the Oracle background processes (`ora_*`). To monitor one instance only, add its SID to the checker. |
| Listener checker | Optional (`tnslsnr.exe`), disabled by default. | Optional (`tnslsnr`), disabled by default. |
| Virtual IP address | Used by the Oracle Net (SQL\*Net) listener. Point `tnsnames.ora` or your connection strings to it. | Same as Windows. |
| Replicated folders | Empty by default: you enter the folders of the datafiles, control files and redo logs. | Same as Windows. |

To restart other services with Oracle, for example the listener, add them to the SERVICES list.

The `start_prim` and `stop_prim` scripts of the module are generic: they start the services in the order of the SERVICES list and stop them in the reverse order. If a service does not start, SafeKit stops the module and logs the error. You do not need to write scripts. If you need a specific startup or shutdown sequence, you can customize `start_prim` and `stop_prim` from the web console.

### Protecting an application based on Oracle {#oracle-based-application}

If your application uses Oracle, SafeKit can protect the whole application, not only the database:

  * **Application services:** add the services of your application to the SERVICES list, after the Oracle services. SafeKit starts them after Oracle, stops them before Oracle and fails them over together with the database.
  * **Application folders:** add the folders of your application (files, configuration, documents) to the replicated folders, in addition to the Oracle database folders. SafeKit replicates them synchronously, like the database.
  * **Application checkers:** add a process checker for each process of your application, like the `oracle.exe` (Windows) or `ora_*` (Linux) checker of the module. For a deeper test, add a TCP checker on the port of your application, or a custom checker: a script that you write to test the application, for example with a SQL query or an HTTP request. When a checker detects a failure, SafeKit restarts the application on the same server or fails it over to the other server.

This is a real difference with the native Oracle solutions. Data Guard and RAC protect the database only: the application servers, their services and their files need another high availability solution.

## What happens during an Oracle failover {#oracle-failover-sequence}

  1. **Normal operation:** Oracle runs on the primary server. SafeKit replicates every write to the datafiles, control files and redo logs to the secondary server in real time.
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If an Oracle process fails, SafeKit first restarts Oracle on the same server.
  3. **Failover:** the secondary server takes the virtual IP address and starts the Oracle services.
  4. **Recovery:** Oracle opens the database and performs its normal crash recovery from the redo logs. As the redo logs were replicated synchronously, every committed transaction is there.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. Oracle keeps running during this time.

The failover time is the detection time plus the Oracle startup and crash recovery time.

For details on replication, heartbeats and split-brain protection, see the [mirror cluster architecture](/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native high availability for Oracle vs. SafeKit {#native-oracle-high-availability-vs-safekit}

Oracle has native high availability options. They are the right choice in some cases, for example to get readable replicas, more than two nodes or a very short database failover. **SafeKit** is a simpler fit when you want a single 2-node solution that protects the database or the application together with its files, with any edition and no shared storage.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
Oracle Data Guard | Yes, with an observer (Fast-Start Failover) | 2 servers + observer | Enterprise Edition  
Oracle Real Application Clusters (RAC) | Yes | 2 servers + shared storage | Shared storage; Enterprise Edition option  
Oracle Standard Edition High Availability | Yes | 2 servers + shared storage | Shared storage (Oracle ASM); Standard Edition 2  
SafeKit | Yes | 2 servers | Fails over the whole application: the database, other application services and their data folders; all editions  

## When SafeKit is not the right choice for Oracle {#oracle-safekit-limits}

  * **You need a readable standby database** for reports or backups: use Oracle Active Data Guard. With SafeKit, the secondary server is a standby copy that Oracle does not open.
  * **You need more than two nodes or load balancing of the database:** use Oracle RAC.
  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use asynchronous replication, for example Data Guard.
  * **The database is very large:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s.
  * **The database is stored in Oracle ASM:** SafeKit does not support Oracle ASM. It replicates folders of files, so the database must be stored in a file system.

Check the licensing terms of Oracle for the secondary server. An alternative is VM-level high availability with the [hyperv.safe](/solutions/hyper-v-replication-automatic-failover-load-balancing/) or [kvm.safe](/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) module: Oracle is installed only once, in a virtual machine, and SafeKit replicates and fails over the whole virtual machine. The failover takes longer, because the whole virtual machine restarts.

See all the limits in the [Oracle quick installation guide](/quick-install/safekit-quick-installation-guide-with-oracle/#safekit-ha-limitations).

## Oracle high availability FAQ {#oracle-ha-faq}

### Does SafeKit work with Oracle Standard Edition 2? {#oracle-se2}

Yes. SafeKit replicates the files of the database, so it works with every Oracle edition. You do not need the Enterprise Edition, which Data Guard requires.

### Can I protect several Oracle instances on the same servers? {#oracle-several-instances}

Yes. List the services of each instance in the SERVICES macro, add a checker for each SID and add the folders of each database to the replicated folders.

### Do I need to change my application? {#oracle-application-changes}

No. The application connects to the virtual IP address instead of the address of a server. The database stays in its usual folders.

### Can SafeKit also protect the application that uses Oracle? {#oracle-application-protection}

Yes. See [Protecting an application based on Oracle](#oracle-based-application).

## Related pages {#related-pages}

  * [Quick installation guide: Oracle (oracle.safe)](/quick-install/safekit-quick-installation-guide-with-oracle/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server high availability](/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [PostgreSQL high availability](/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL high availability](/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [All SafeKit high availability solutions](/solutions/)

Oracle and MySQL are registered trademarks of Oracle and/or its affiliates.

{{%  insert-safekit-4-buttons-en  %}}