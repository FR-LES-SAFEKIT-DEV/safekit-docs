---
title: "Windows high availability software: failover cluster, no SAN"
canonical: "https://safekit.eviden.com/solutions/windows-high-availability-software-synchronous-replication-failover/"
aliases:
  - "/products/high-availability-software-for-application-clustering/windows-high-availability-software-synchronous-replication-failover/"
  - "/windows-high-availability-software-synchronous-replication-failover/"
description: "Windows high availability software for any application: 2-node cluster with synchronous replication, virtual IP and automatic failover, no SAN, no AD."
category: "solutions"
lang: "en"
topics: "What SafeKit protects on Windows, How the mirror.safe module works on Windows, How does the SafeKit mirror cluster work for Windows?, Native high availability for Windows vs. SafeKit, When SafeKit is not the right choice for Windows, Windows high availability FAQ, Related pages"
hashpart: "what-safekit-protects-windows, windows-mirror-safe-module, safekit-mirror-cluster, native-windows-high-availability-vs-safekit, safekit-ha-limitations, windows-ha-faq, related-pages"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Windows high availability with SafeKit: two servers running desktop applications with real-time replication, users connected through a virtual IP"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
---

# Windows high availability software: failover cluster, no SAN {#windows-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit is high availability software for Windows. It protects any application with a two-server mirror cluster: synchronous replication, a virtual IP address and automatic failover, without shared storage.

If a server or the application fails, SafeKit moves the virtual IP address and restarts the application on the other server, with its up-to-date data.

</div>

![Windows high availability with SafeKit: two servers running desktop applications with real-time replication, users connected through a virtual IP](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![SafeKit mirror cluster for Windows: virtual IP, automatic failover, automatic failback and real-time replication](/images/en/safekit-windows-app-1024.svg "w:512")

## What SafeKit protects on Windows {#what-safekit-protects-windows}

Your application is installed on both servers, in the same way. SafeKit does not replicate the application software or the operating system. It replicates only the folders that change while the application runs, for example `C:\ProgramData\<app>` or `D:\<app>\data`, even on the system disk:

  * the **data** of the application, including its databases,
  * its **configuration files**,
  * its **logs** or any other folder that must survive a failover.

Replication is synchronous and at byte level, inside files. A write is acknowledged only when it is on both servers, so no data is lost on failover (RPO = 0). The folders stay where the application expects them: you do not move them to a shared disk.

Clients connect to the application through a **virtual IP address**. After a failover, they reconnect to the same address, with no change on the client side.

<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/">⚡ Quick installation guide: Windows (mirror.safe) ></a>

## How the mirror.safe module works on Windows {#windows-mirror-safe-module}

The **mirror.safe** module is the generic SafeKit module for any Windows application. It is delivered with SafeKit. It is an empty module that you customize in the SafeKit web console: it has no preset service and no preset replicated folder. You enter the values of your application, with no script to write:

| Setting | Value |
|---|---|
| Services started by SafeKit (SERVICES macro) | Empty by default. Enter the names of the Windows services of your application, in their startup order, separated by commas. |
| Start at boot | SafeKit sets these services to **Manual**: only SafeKit starts them, on the primary server. |
| Virtual IP address | An address in the same subnet as the two servers. Clients use it, or a DNS name that points to it. In the cloud, a cloud load balancer replaces it. |
| Replicated folders | Empty by default. Enter the folders of the application data, configuration and logs, even on the system disk. They must exist on both servers. |
| Process checkers | None by default. Add the processes of the application, for example `myapp.exe`. If a monitored process stops, SafeKit restarts the application. |
| `start_prim.ps1` and `stop_prim.ps1` scripts | The same as in the other application modules: they start the services in the order of the SERVICES list and stop them in the reverse order. If a service does not start, SafeKit stops the module and logs the error. You can edit them in the web console. |

### Protecting the whole application {#windows-application-protection}

  * **Several services:** list all the services of the application in the SERVICES macro, for example a database service, then the application server, then a web front end. SafeKit starts them in this order and fails them over together.
  * **Applications that are not Windows services:** put their start and stop commands in the `start_prim` and `stop_prim` scripts.
  * **Application checkers:** in addition to the process checkers, add a TCP checker on the port of the application, or a custom checker: a script that you write to test the application, for example with an HTTP request or a SQL query. When a checker detects a failure, SafeKit restarts the application on the same server or fails it over to the other server.

## How does the SafeKit mirror cluster work for Windows? {#safekit-mirror-cluster}

  1. **Normal operation:** the application runs on the primary server. SafeKit replicates every write to the replicated folders to the secondary server in real time, synchronously (RPO = 0).
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If a checker detects an application failure, SafeKit first restarts the application on the same server.
  3. **Failover:** the secondary server takes the virtual IP address and runs `start_prim`, which starts the services of the application.
  4. **Recovery:** the application starts as after a power failure, with its up-to-date data. A database performs its normal crash recovery.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. The application keeps running during this time.

The failover time is the detection time plus the start time of the application.

For details on replication, heartbeats and split-brain protection, see the [mirror cluster architecture](/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native high availability for Windows vs. SafeKit {#native-windows-high-availability-vs-safekit}

Windows has native high availability options. They are the right choice in some cases, for example to run more than two nodes or to protect applications that are designed for a failover cluster. **SafeKit** is a simpler fit when you want a single 2-node product that protects the application together with its files, with no shared storage and no Active Directory.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
Windows Server Failover Clustering | Yes | 2 servers + quorum witness | Shared storage or replicated storage; Active Directory or workgroup  
SafeKit | Yes | 2 servers | Fails over the whole application: the application services and their data folders; no shared storage, no Active Directory  

Microsoft and Windows Server are trademarks of the Microsoft group of companies.

## When SafeKit is not the right choice for Windows {#safekit-ha-limitations}

  * **You need more than two nodes, or scale-out of the same application:** use a cluster stack or the native clustering of the application. A SafeKit mirror module runs on two servers.
  * **The application keeps no data:** several instances behind a load balancer can be enough. SafeKit also provides [farm clusters](/architectures/network-load-balancing-cluster/) with load balancing for stateless applications.
  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication.
  * **The data volumes are very large or hold millions of files:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s. It also takes longer with more than about 1,000,000 files.
  * **You need more than 32 independent modules:** a SafeKit cluster runs at most 32 mirror modules.

If you do not know the application well, VM-level high availability with the [hyperv.safe](/solutions/hyper-v-replication-automatic-failover-load-balancing/) module is an alternative: SafeKit replicates and fails over the whole virtual machine. The failover takes longer, because the whole virtual machine restarts.

See all the limits in the [Windows quick installation guide](/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/#safekit-ha-limitations).

## Windows high availability FAQ {#windows-ha-faq}

### Do I need to change my application? {#windows-application-changes}

No. The application stays in its usual folders. Clients connect to the virtual IP address instead of the address of a server.

### Do I need Active Directory or a domain? {#windows-active-directory}

No. The SafeKit cluster does not depend on Active Directory or LDAP. The two servers can be in a workgroup.

### Can I protect an application that is not a Windows service? {#windows-non-service-application}

Yes. Put its start and stop commands in the `start_prim.ps1` and `stop_prim.ps1` scripts of the module, from the web console.

### Can I protect several applications on the same two servers? {#windows-several-applications}

Yes. Create one mirror module per application, each with its own virtual IP address and folders. Each module can run on a different primary server, which gives an [active-active cluster](/architectures/active-active-cluster-real-time-replication/).

### Does it work in the cloud? {#windows-cloud}

Yes. In AWS, Azure or Google Cloud, a cloud load balancer replaces the virtual IP address. See [cloud high availability with a mirror cluster](/solutions/cloud-high-availability-cluster-synchronous-replication-failover/).

## Related pages {#related-pages}

  * [Quick installation guide: Windows (mirror.safe)](/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
  * [Linux high availability](/solutions/linux-high-availability-software-synchronous-replication-failover/)
  * [Windows load balancing and failover](/solutions/windows-load-balancing-failover/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Heartbeat, failover and quorum in a 2-node cluster](/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [All SafeKit high availability solutions](/solutions/)

{{%  insert-safekit-4-buttons-en  %}}