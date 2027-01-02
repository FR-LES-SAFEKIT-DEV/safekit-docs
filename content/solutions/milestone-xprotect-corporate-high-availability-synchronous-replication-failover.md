---
title: "Milestone XProtect Management Server failover with SafeKit"
canonical: "https://safekit.eviden.com/solutions/milestone-xprotect-corporate-high-availability-synchronous-replication-failover/"
description: "High availability for the Milestone XProtect Management Server with SafeKit, the engine of Management Server Failover: synchronous replication and failover."
category: "solutions"
lang: "en"
topics: "What SafeKit protects in Milestone XProtect, How the milestone.safe module works, How does the SafeKit mirror cluster work for Milestone XProtect?, Milestone Management Server Failover or SafeKit by Eviden, When SafeKit is not the right choice for Milestone, Milestone XProtect high availability FAQ, SafeKit a recognized solution on the security market, Related pages"
hashpart: "what-safekit-protects-milestone, milestone-safe-module, safekit-mirror-cluster, milestone-msf-or-safekit, safekit-ha-limitations, milestone-ha-faq, safekit-a-recognized-solution-on-the-security-market, related-pages"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "Video surveillance control room protected by SafeKit: video wall and cameras connected to two redundant servers with real-time replication"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Milestone XProtect"]
---

# Milestone XProtect Management Server failover with SafeKit {#milestone-xprotect-redundancy-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

**Milestone XProtect Management Server Failover** is the high availability option of the Milestone catalog for the Management Server. It is built on SafeKit, with the videoos.safe module: two servers, synchronous replication of the SQL Server databases, a virtual IP address and automatic failover, without shared storage.

If a server or a Milestone service fails, SafeKit moves the virtual IP address and restarts the Management Server, the Event Server and SQL Server on the other server, with up-to-date data.

</div>

![Video surveillance control room protected by SafeKit: video wall and cameras connected to two redundant servers with real-time replication](/images/en/safekit-high-availability-solutions-vms.webp)

</div>

![SafeKit mirror cluster for Milestone XProtect: virtual IP, automatic failover, automatic failback and real-time replication](/images/en/safekit-milestone-xprotect-1024.svg "w:512")

## What SafeKit protects in Milestone XProtect {#what-safekit-protects-milestone}

SafeKit protects the **Management Server** side of XProtect, which holds the configuration of the whole system: cameras, recording servers, users and rules. Milestone XProtect and SQL Server are installed on both servers, in the same way. SafeKit replicates only the folders that change while the system runs:

  * the **SQL Server DATA folder**, with the Milestone databases and the SQL system databases,
  * the **SQL Server Log folder**.

Replication is synchronous and at byte level. A write is acknowledged only when it is on both servers, so the configuration is never lost (RPO = 0).

The Management Client, the Smart Clients, the recording servers and the Event Server connect to the Management Server through a **virtual IP address**. After a failover, they reconnect to the same address.

The recording servers and their video are not part of this cluster. See [Recording server redundancy](#milestone-recording-server-redundancy).

<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-milestone-xprotect-management-server/">⚡ Quick installation guide: Milestone XProtect (milestone.safe) ></a>

## How the milestone.safe module works {#milestone-safe-module}

The **milestone.safe** module is a ready-to-use SafeKit configuration for XProtect on Windows. It is the equivalent of the **videoos.safe** module that Milestone delivers with Management Server Failover. Milestone also delivers **videoosnosql.safe**, for a Management Server whose SQL Server runs on another server. The configuration procedures differ: Management Server Failover follows the procedure integrated by Milestone, and milestone.safe follows the SafeKit [quick installation guide](/quick-install/safekit-quick-installation-guide-with-milestone-xprotect-management-server/). milestone.safe requires XProtect 2023 R3 or later. For earlier versions, see the [configuration for older Milestone versions](/quick-install/safekit-quick-installation-guide-old-milestone-configuration/).

| Setting | Value in milestone.safe |
|---|---|
| Services started by SafeKit (SERVICES macro) | `W3SVC, MSSQLServer, Milestone XProtect Management Server, Milestone XProtect Log Server, MilestoneEventServerService, Milestone XProtect Data Collector Server`, in this order. SafeKit sets them to **Manual**. |
| IIS application pools | `start_prim.ps1` starts the Milestone IIS application pools (`VideoOS Management Server AppPool`, `VideoOS IDP AppPool`, `VideoOS Classic AppPool`) after IIS and checks that they run. |
| Process checkers | `sqlservr.exe` and `VideoOS.Server.Service.exe`. If one stops, SafeKit restarts the services. |
| Custom checker | `apppoolcheck.ps1` checks the three IIS application pools every 10 seconds. If one stops, SafeKit restarts the services. |
| Replicated folders | The SQL Server DATA and Log folders, for example `C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` and `...\MSSQL\Log`. Adapt them to your SQL Server version and instance. |
| Virtual IP address | The address on which the Management Server is registered. |

`start_prim.ps1` starts the services in the order of the SERVICES list and stops the module if a service does not start. `stop_prim.ps1` stops them in the reverse order.

During the setup, each Management Server is registered on the virtual IP address with the Server Configurator, and `ServerConfig.xml` is edited on both servers, as described in the Milestone knowledge base. The [quick installation guide](/quick-install/safekit-quick-installation-guide-with-milestone-xprotect-management-server/) gives each step, with the Windows authentication settings for an Active Directory or a workgroup.

## How does the SafeKit mirror cluster work for Milestone XProtect? {#safekit-mirror-cluster}

  1. **Normal operation:** the Management Server, the Event Server and SQL Server run on the primary server. SafeKit replicates every write to the SQL Server folders to the secondary server in real time.
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If a Milestone process or an IIS application pool fails, SafeKit first restarts the services on the same server.
  3. **Failover:** the secondary server takes the virtual IP address and starts IIS, SQL Server and the Milestone services.
  4. **Recovery:** SQL Server performs its normal crash recovery. As the databases and logs were replicated synchronously, the XProtect configuration is up to date.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. XProtect keeps running during this time.

While the Management Server restarts, the recording servers keep recording video.

For details on replication, heartbeats and split-brain protection, see the [mirror cluster architecture](/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Milestone Management Server Failover or SafeKit by Eviden {#milestone-msf-or-safekit}

**Milestone XProtect Management Server Failover** is SafeKit, sold by Milestone in its catalog, with the videoos.safe module and a configuration procedure integrated by Milestone. It covers the standard architecture: the Management Server, the Event Server and SQL Server on the same two servers.

For other architectures, use SafeKit from Eviden, with the milestone.safe module or other SafeKit modules. It is the same product, with the same web console:

| Architecture | Management Server Failover (Milestone catalog) | SafeKit by Eviden |
|---|---|---|
| Management Server, Event Server and SQL Server on the same two servers | Yes | Yes |
| SQL Server on its own cluster | Management Server Failover with videoosnosql.safe for the Management and Event servers | SafeKit with the [sqlserver.safe](/solutions/sql-server-high-availability-synchronous-replication-failover/) module for SQL Server, managed from the same console |
| Event Server on its own cluster (SQL, Management and Event Server in 3 clusters) | Not supported | Yes, 3 clusters |
| Several applications on the same two servers (for example XProtect, access control and video analytics, each in a virtual machine) | Not supported | Yes, with the [hyperv.safe](/solutions/hyper-v-replication-automatic-failover-load-balancing/) module ([see below](#milestone-several-applications)) |

In every architecture, the recording servers keep their own redundancy solution.

### Several applications on the same two servers {#milestone-several-applications}

A security control room often runs several critical applications next to XProtect: access control, video analytics, a PSIM or a building management system. With SafeKit from Eviden, you can protect all of them on the same two physical servers, with the [hyperv.safe](/solutions/hyper-v-replication-automatic-failover-load-balancing/) module:

  * **One virtual machine per application:** for example, VM1 runs the XProtect Management Server, VM2 the access control software and VM3 the video analytics. Each virtual machine keeps its own operating system, its own settings and its own vendor support.
  * **One SafeKit module per virtual machine:** SafeKit replicates the files of each virtual machine to the other Hyper-V server in real time, synchronously. If a server fails, SafeKit restarts the virtual machines on the other server.
  * **Active-active servers:** each virtual machine can run on either server. For example, VM1 runs on the first server and VM2 on the second one, and each server is the backup of the other.
  * **No knowledge of the applications needed:** SafeKit restarts the whole virtual machine, so you do not need to know the services or the data folders of each application.
  * **One console for all the applications:** the SafeKit web console shows the state of every module and manages failover and failback.

The failover takes longer than with milestone.safe, because the whole virtual machine restarts. The recording servers stay outside this cluster and keep their own redundancy, for example Milestone Failover Recording Server.

Management Server Failover from the Milestone catalog does not support this architecture.

### Recording server redundancy {#milestone-recording-server-redundancy}

SafeKit does not replicate the recording servers: the volume of video is too large for real-time replication. Use one of these solutions:

  * **Milestone Failover Recording Server:** the solution built into XProtect. A failover recording server takes over the cameras of a failed recording server. It does not replicate the recorded video. It does not use SafeKit.
  * **Active-active recorders:** two recording servers run at the same time, and the cameras of each area are split between them, so that a failure does not stop all the cameras of the same area.
  * **Dual streaming:** the stream of each camera is sent to two recording servers, for example with the [Vega / RMF](https://vega25.com/) solution.

## When SafeKit is not the right choice for Milestone {#safekit-ha-limitations}

  * **You need redundancy of the video recordings:** use the solutions of [Recording server redundancy](#milestone-recording-server-redundancy).
  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication.
  * **The data volumes are very large:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s.

See all the limits in the [Milestone XProtect quick installation guide](/quick-install/safekit-quick-installation-guide-with-milestone-xprotect-management-server/#safekit-ha-limitations).

## Milestone XProtect high availability FAQ {#milestone-ha-faq}

### What is Milestone XProtect Management Server Failover? {#milestone-msf}

It is the high availability option of the Milestone catalog for the Management Server. It is built on SafeKit and its videoos.safe module: a two-server cluster with synchronous replication of the SQL databases and automatic failover. Milestone provides its own configuration procedure.

### What is the difference between videoos.safe and milestone.safe? {#milestone-videoos-safe}

The two modules are equivalent. videoos.safe, and videoosnosql.safe when SQL Server is external, are delivered by Milestone with Management Server Failover and is configured with the Milestone procedure. milestone.safe is delivered by Eviden and is configured with the SafeKit quick installation guide. With SafeKit from Eviden, you can also build the architectures that Management Server Failover does not support.

### Can SQL Server run on another server? {#milestone-external-sql}

Yes. With Management Server Failover, Milestone delivers the videoosnosql.safe module for this case. With milestone.safe, remove the SQL folders, the `sqlservr.exe` checker and `MSSQLServer` from the module. Protect SQL Server with its own SafeKit cluster and the sqlserver.safe module. The Management Server then connects to SQL Server through the virtual IP address of the SQL cluster.

### Can the Event Server run on its own cluster? {#milestone-external-event-server}

Yes, with SafeKit from Eviden. You install milestone.safe twice: one cluster for the Management Server, one for the Event Server, each with its own SERVICES list and virtual IP address.

### How do I upgrade XProtect in a SafeKit cluster? {#milestone-upgrade}

Follow the [Milestone Management migration with SafeKit](/quick-install/safekit-quick-installation-guide-milestone-migration/) guide.

### Do users need to log in again after a failover? {#milestone-authentication}

The Management Client and the Smart Clients reconnect to the virtual IP address. Users with Windows authentication in an Active Directory or with basic authentication log in as before. In a workgroup, add the `BUILTIN\Administrators` group to the Milestone roles, because local users have different security identifiers on each server.

{{%  insert-safekit-security-case-en  %}}

## Related pages {#related-pages}

  * [Quick installation guide: Milestone XProtect (milestone.safe)](/quick-install/safekit-quick-installation-guide-with-milestone-xprotect-management-server/)
  * [Milestone Management migration with SafeKit](/quick-install/safekit-quick-installation-guide-milestone-migration/)
  * [SQL Server high availability](/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Video management software (VMS) redundancy](/use-cases/video-management-software-vms-redundancy/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [All SafeKit high availability solutions](/solutions/)

Milestone and XProtect are trademarks of Milestone Systems A/S.

{{%  insert-safekit-4-buttons-en  %}}