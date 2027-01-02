---
title: "Linux high availability software: failover cluster, no SAN"
canonical: "https://safekit.eviden.com/solutions/linux-high-availability-software-synchronous-replication-failover/"
aliases:
  - "/linux-high-availability-software-synchronous-replication-failover/"
  - "/products/high-availability-software-for-application-clustering/linux-high-availability-software-synchronous-replication-failover/"
description: "Linux high availability software for any application: 2-node cluster with synchronous replication, virtual IP and automatic failover, no SAN or Pacemaker."
category: "solutions"
lang: "en"
topics: "What SafeKit protects on Linux, How the mirror.safe module works on Linux, How does the SafeKit mirror cluster work for Linux?, Native high availability for Linux vs. SafeKit, When SafeKit is not the right choice for Linux, Linux high availability FAQ, Related pages"
hashpart: "what-safekit-protects-linux, linux-mirror-safe-module, safekit-mirror-cluster, native-linux-high-availability-vs-safekit, safekit-ha-limitations, linux-ha-faq, related-pages"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Linux high availability with SafeKit: two servers with command-line applications and real-time replication, users connected through a virtual IP"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Linux high availability software: failover cluster, no SAN {#linux-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit is high availability software for Linux. It protects any application with a two-server mirror cluster: synchronous replication, a virtual IP address and automatic failover, without shared storage.

If a server or the application fails, SafeKit moves the virtual IP address and restarts the application on the other server, with its up-to-date data.

</div>

![Linux high availability with SafeKit: two servers with command-line applications and real-time replication, users connected through a virtual IP](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![SafeKit mirror cluster for Linux: virtual IP, automatic failover, automatic failback and real-time replication](/images/en/safekit-linux-app-1024.svg "w:512")

## What SafeKit protects on Linux {#what-safekit-protects-linux}

Your application is installed on both servers, in the same way. SafeKit does not replicate the application software or the operating system. It replicates only the folders that change while the application runs, for example `/var/lib/<app>`, `/etc/<app>` or `/opt/<app>/data`:

  * the **data** of the application, including its databases,
  * its **configuration files**,
  * its **logs** or any other folder that must survive a failover.

Replication is synchronous and at byte level, inside files. A write is acknowledged only when it is on both servers, so no data is lost on failover (RPO = 0). The folders stay where the application expects them: you do not move them to a shared disk.

Clients connect to the application through a **virtual IP address**. After a failover, they reconnect to the same address, with no change on the client side.

<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/">⚡ Quick installation guide: Linux (mirror.safe) ></a>

## How the mirror.safe module works on Linux {#linux-mirror-safe-module}

The **mirror.safe** module is the generic SafeKit module for any Linux application. It is delivered with SafeKit. It is an empty module that you customize in the SafeKit web console: it has no preset service and no preset replicated folder. You enter the values of your application, with no script to write:

| Setting | Value |
|---|---|
| Services started by SafeKit (SERVICES macro) | Empty by default. Enter the names of the systemd services of your application, in their startup order, separated by commas. |
| Start at boot | SafeKit **disables** the start at boot of these services: only SafeKit starts them, on the primary server. |
| Virtual IP address | An address in the same subnet as the two servers. Clients use it, or a DNS name that points to it. In the cloud, a cloud load balancer replaces it. |
| Replicated folders | Empty by default. Enter the folders of the application data, configuration and logs. They must exist on both servers. |
| Process checkers | None by default. Add the processes of the application. If a monitored process stops, SafeKit restarts the application. |
| `start_prim` and `stop_prim` scripts | The same as in the other application modules: they start the services in the order of the SERVICES list and stop them in the reverse order. If a service does not start, SafeKit stops the module and logs the error. You can edit them in the web console, for example to run your own start and stop commands. |

### Protecting the whole application {#linux-application-protection}

  * **Several services:** list all the services of the application in the SERVICES macro, for example a database service, then the application server, then a web front end. SafeKit starts them in this order and fails them over together.
  * **Applications that are not systemd services:** put their start and stop commands in the `start_prim` and `stop_prim` scripts.
  * **Application checkers:** in addition to the process checkers, add a TCP checker on the port of the application, or a custom checker: a script that you write to test the application, for example with an HTTP request or a SQL query. When a checker detects a failure, SafeKit restarts the application on the same server or fails it over to the other server.

## How does the SafeKit mirror cluster work for Linux? {#safekit-mirror-cluster}

  1. **Normal operation:** the application runs on the primary server. SafeKit replicates every write to the replicated folders to the secondary server in real time, synchronously (RPO = 0).
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If a checker detects an application failure, SafeKit first restarts the application on the same server.
  3. **Failover:** the secondary server takes the virtual IP address and runs `start_prim`, which starts the services of the application.
  4. **Recovery:** the application starts as after a power failure, with its up-to-date data. A database performs its normal crash recovery.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. The application keeps running during this time.

The failover time is the detection time plus the start time of the application.

For details on replication, heartbeats and split-brain protection, see the [mirror cluster architecture](/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native high availability for Linux vs. SafeKit {#native-linux-high-availability-vs-safekit}

Linux has native high availability tools. They are the right choice in some cases, for example to run more than two nodes or to build a custom cluster stack. **SafeKit** is a simpler fit when you want a single 2-node product that protects the application together with its files, with no shared storage.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
Pacemaker + Corosync + DRBD | Yes | 2 servers (quorum device recommended) | Several tools to configure; fencing required  
SafeKit | Yes | 2 servers | Fails over the whole application: the application services and their data folders; one product for replication, virtual IP and failover  

DRBD is a registered trademark of LINBIT.

## When SafeKit is not the right choice for Linux {#safekit-ha-limitations}

  * **You need more than two nodes, or scale-out of the same application:** use a cluster stack or the native clustering of the application. A SafeKit mirror module runs on two servers.
  * **The application keeps no data:** several instances behind a load balancer can be enough. SafeKit also provides [farm clusters](/architectures/network-load-balancing-cluster/) with load balancing for stateless applications.
  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication.
  * **The data volumes are very large or hold millions of files:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s. It also takes longer with more than about 1,000,000 files.
  * **You need more than 32 independent modules:** a SafeKit cluster runs at most 32 mirror modules.

If you do not know the application well, VM-level high availability with the [kvm.safe](/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) module is an alternative: SafeKit replicates and fails over the whole virtual machine. The failover takes longer, because the whole virtual machine restarts.

See all the limits in the [Linux quick installation guide](/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/#safekit-ha-limitations).

## Linux high availability FAQ {#linux-ha-faq}

### Do I need to change my application? {#linux-application-changes}

No. The application stays in its usual folders. Clients connect to the virtual IP address instead of the address of a server.

### Can I protect an application that is not a systemd service? {#linux-non-service-application}

Yes. Put its start and stop commands in the `start_prim` and `stop_prim` scripts of the module, from the web console.

### What if a replicated folder is a mount point? {#linux-mount-point}

The configuration can fail in this case. See SK-0030 in the [SafeKit knowledge base](https://github.com/FR-LES-SAFEKIT-DEV/safekit-packages/releases/download/v8.2/SafeKit_8.2_Knowledge_Base.pdf) to solve it.

### Can I protect several applications on the same two servers? {#linux-several-applications}

Yes. Create one mirror module per application, each with its own virtual IP address and folders. Each module can run on a different primary server, which gives an [active-active cluster](/architectures/active-active-cluster-real-time-replication/).

### Does it work in the cloud? {#linux-cloud}

Yes. In AWS, Azure or Google Cloud, a cloud load balancer replaces the virtual IP address. See [cloud high availability with a mirror cluster](/solutions/cloud-high-availability-cluster-synchronous-replication-failover/).

## Related pages {#related-pages}

  * [Quick installation guide: Linux (mirror.safe)](/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
  * [Windows high availability](/solutions/windows-high-availability-software-synchronous-replication-failover/)
  * [Linux load balancing and failover](/solutions/linux-load-balancing-failover/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Heartbeat, failover and quorum in a 2-node cluster](/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [All SafeKit high availability solutions](/solutions/)

{{%  insert-safekit-4-buttons-en  %}}