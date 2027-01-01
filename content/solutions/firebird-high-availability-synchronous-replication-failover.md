---
title: "Firebird high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/firebird-high-availability-synchronous-replication-failover/"
aliases:
  - "/firebird-high-availability-synchronous-replication-failover/"
  - "/products/high-availability-software-for-application-clustering/firebird-high-availability-synchronous-replication-failover/"
description: "Firebird high availability with SafeKit: 2-node synchronous replication and automatic failover of the server and its databases on Windows or Linux, with no SAN."
category: "solutions"
lang: "en"
topics: "What SafeKit protects in a Firebird deployment, How the firebird.safe module works, What happens during a Firebird failover, Native high availability for Firebird vs. SafeKit, When SafeKit is not the right choice for Firebird, Firebird high availability FAQ, Related pages"
hashpart: "what-safekit-protects-firebird, firebird-safe-module, firebird-failover-sequence, native-firebird-high-availability-vs-safekit, firebird-safekit-limits, firebird-ha-faq, related-pages"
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
schemaMentions: [{"name": "Firebird", "maker": "Firebird Project"}, {"name": "Firebird replication", "maker": "Firebird Project"}]
schemaApplications: ["Firebird"]
---

# Firebird high availability with zero data loss {#firebird-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protects Firebird with a two-server mirror cluster using synchronous replication and automatic failover, without shared storage.

If a server fails, SafeKit transfers the virtual IP address and restarts Firebird on the other server. The solution works on Windows and Linux.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit mirror cluster for Firebird: virtual IP, automatic failover, automatic failback and real-time replication](/images/en/safekit-firebird-1024.svg "w:512")

## What SafeKit protects in a Firebird deployment {#what-safekit-protects-firebird}

Firebird is installed on both servers, in the same way. SafeKit does not replicate the Firebird software. It replicates the folders that contain:

  * your **database files** (`.fdb`),
  * the configuration files you change, for example `databases.conf`, if you add their folder.

A Firebird database is a single file that changes at each write. SafeKit replicates each write synchronously, at byte level.

Replication is synchronous and at byte level. A write is acknowledged only when it is on both servers, so a committed transaction is never lost (RPO = 0).

Clients connect to Firebird through a **virtual IP address**. After a failover, they reconnect to the same address, with no change on the client side.

<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-firebird/">⚡ Quick installation guide: Firebird (firebird.safe) ></a>

## How the firebird.safe module works {#firebird-safe-module}

The **firebird.safe** module is a ready-to-use SafeKit configuration for Firebird. It exists for Windows and Linux. You set a few values in the SafeKit web console:

| Setting | Windows | Linux |
|---|---|---|
| Firebird services started by SafeKit (SERVICES macro) | `Firebird Server - DefaultInstance` by default. | `firebird` by default. Enter the name of your systemd service if it is different. |
| Start at boot | SafeKit sets these services to **Manual**. | SafeKit **disables** the start at boot of these services. |
| Process checker | Monitors `firebird.exe`. | Monitors `firebird`. |
| Virtual IP address | Clients and applications connect to it, on port 3050 by default. | Same as Windows. |
| Replicated folders | The folder of the Firebird 3.0 sample database by default (`C:\Program Files\Firebird\Firebird_3_0\examples\empbuild`). Replace it with the folders of your databases. | `/opt/firebird/examples/empbuild` by default. Replace it with the folders of your databases. |

To restart other services with Firebird, add them to the SERVICES list.

The `start_prim` and `stop_prim` scripts of the module are generic: they start the services in the order of the SERVICES list and stop them in the reverse order. If a service does not start, SafeKit stops the module and logs the error. You do not need to write scripts. If you need a specific startup or shutdown sequence, you can customize `start_prim` and `stop_prim` from the web console.

### Protecting an application based on Firebird {#firebird-based-application}

If your application uses Firebird, SafeKit can protect the whole application, not only the database:

  * **Application services:** add the services of your application to the SERVICES list, after the Firebird services. SafeKit starts them after Firebird, stops them before Firebird and fails them over together with the database.
  * **Application folders:** add the folders of your application (files, configuration, documents) to the replicated folders, in addition to the Firebird database folders. SafeKit replicates them synchronously, like the database.
  * **Application checkers:** add a process checker for each process of your application, like the `firebird` checker of the module. For a deeper test, add a TCP checker on the port of your application, or a custom checker: a script that you write to test the application, for example with a SQL query or an HTTP request. When a checker detects a failure, SafeKit restarts the application on the same server or fails it over to the other server.

This is a real difference with the native Firebird solutions. Firebird replication protects the database only, and it has no automatic failover: the application servers, their services and their files need another high availability solution.

## What happens during a Firebird failover {#firebird-failover-sequence}

  1. **Normal operation:** Firebird runs on the primary server. SafeKit replicates every write to the replicated folders to the secondary server in real time.
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If a Firebird process fails, SafeKit first restarts Firebird on the same server.
  3. **Failover:** the secondary server takes the virtual IP address and starts the Firebird services.
  4. **Recovery:** Firebird starts and opens the databases. As every write was replicated synchronously, every committed transaction is there.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. Firebird keeps running during this time.

The failover time is the detection time plus the Firebird startup and recovery time.

For details on replication, heartbeats and split-brain protection, see the [mirror cluster architecture](/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native high availability for Firebird vs. SafeKit {#native-firebird-high-availability-vs-safekit}

Firebird has native high availability options. They are the right choice in some cases, for example to get readable replicas, more than two nodes or a very short database failover. **SafeKit** is a simpler fit when you want a single 2-node solution that protects the database or the application together with its files, with any edition and no shared storage.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
Firebird replication | No: manual or with an external tool | 2 servers | Database only; synchronous or asynchronous (Firebird 4 and later)  
SafeKit | Yes | 2 servers | Fails over the whole application: the database, other application services and their data folders; all editions

## When SafeKit is not the right choice for Firebird {#firebird-safekit-limits}

  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication.
  * **The database is very large:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s.

An alternative is VM-level high availability with the [hyperv.safe](/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) or [kvm.safe](/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux) module: Firebird is installed only once, in a virtual machine, and SafeKit replicates and fails over the whole virtual machine. You do not configure the Firebird services, checkers and folders: the whole server is protected as it is. The failover takes longer, because the whole virtual machine restarts.

See all the limits in the [Firebird quick installation guide](/quick-install/safekit-quick-installation-guide-with-firebird/#safekit-ha-limitations).

## Firebird high availability FAQ {#firebird-ha-faq}

### Which Firebird versions does SafeKit support? {#firebird-versions}

SafeKit does not depend on the Firebird version. It starts the Firebird service and replicates the database files. The default values of the module are for Firebird 3.0: change the service name and the folders for your version.

### Does Firebird replication give automatic failover? {#firebird-native-failover}

No. Firebird 4 and later replicate the database, but the switch to the replica is manual or needs an external tool. SafeKit adds automatic failover, the virtual IP address and the replication of the application.

### Can SafeKit also protect the application that uses Firebird? {#firebird-application-protection}

Yes. See [Protecting an application based on Firebird](#firebird-based-application).

## Related pages {#related-pages}

  * [Quick installation guide: Firebird (firebird.safe)](/quick-install/safekit-quick-installation-guide-with-firebird/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server high availability](/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [PostgreSQL high availability](/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL high availability](/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [MariaDB high availability](/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Oracle high availability](/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [All SafeKit high availability solutions](/solutions/)

{{%  insert-safekit-4-buttons-en  %}}