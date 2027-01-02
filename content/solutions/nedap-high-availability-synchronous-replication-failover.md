---
title: "Nedap AEOS redundancy: 2-node failover cluster, no SAN"
canonical: "https://safekit.eviden.com/solutions/nedap-high-availability-synchronous-replication-failover/"
description: "Nedap AEOS redundancy with SafeKit, validated by Nedap: 2-node cluster with synchronous replication of AEOS and SQL Server, virtual IP and automatic failover."
category: "solutions"
lang: "en"
topics: "What SafeKit protects in a Nedap AEOS deployment, How the nedap.safe module works, How does the SafeKit mirror cluster work for Nedap?, Protecting AEOS with other security applications, When SafeKit is not the right choice for Nedap, Nedap AEOS high availability FAQ, SafeKit a recognized solution on the security market, Related pages"
hashpart: "what-safekit-protects-nedap, nedap-safe-module, safekit-mirror-cluster, nedap-several-applications, safekit-ha-limitations, nedap-ha-faq, safekit-a-recognized-solution-on-the-security-market, related-pages"
image: "/images/en/safekit-high-availability-solutions-eacs.jpg"
display_image: "/images/en/safekit-high-availability-solutions-eacs.webp"
image_alt: "Electronic access control protected by SafeKit: badge reader and turnstile connected to two redundant servers with real-time replication"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Nedap"]
---

# Nedap AEOS redundancy: 2-node failover cluster, no SAN {#nedap-aeos-redundancy-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

SafeKit protects Nedap AEOS access control with a two-server mirror cluster: synchronous replication of the AEOS and SQL Server data, a virtual IP address and automatic failover, without shared storage.

The nedap.safe module has been validated by Nedap. Nedap France describes the full setup in the [Nedap AEOS cluster with SafeKit guide (PDF)](/downloads/docs/NEDAP_AEOS_CLUSTER_SAFEKIT.pdf).

</div>

![Electronic access control protected by SafeKit: badge reader and turnstile connected to two redundant servers with real-time replication](/images/en/safekit-high-availability-solutions-eacs.webp)

</div>

![SafeKit mirror cluster for Nedap: virtual IP, automatic failover, automatic failback and real-time replication](/images/en/safekit-nedap-1024.svg "w:512")

## What SafeKit protects in a Nedap AEOS deployment {#what-safekit-protects-nedap}

AEOS and SQL Server are installed on both servers, in the same folders. SafeKit does not replicate the software. It replicates only the folders that change while AEOS runs:

  * the **SQL Server DATA and Log folders**, with the AEOS database,
  * the **AEOS configuration folder**, `C:\AEOS\data\aemon\configurations`,
  * optionally, the folders of the virtual AEPU, Nedap SQL Import, Nedap SQL Export and AppVision.

Replication is synchronous and at byte level. A badge event or a change of access rights is acknowledged only when it is on both servers, so no data is lost (RPO = 0).

Client workstations, AEPU door controllers and connected systems use the **cluster name** or the **virtual IP address**. After a failover, they reconnect to the same address.

<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-nedap/">⚡ Quick installation guide: Nedap AEOS (nedap.safe) ></a>

## How the nedap.safe module works {#nedap-safe-module}

The **nedap.safe** module is a ready-to-use SafeKit configuration for AEOS on Windows:

| Setting | Value in nedap.safe |
|---|---|
| Services started by SafeKit (SERVICES macro) | `MSSQLSERVER, AEOS Application Server, AEOS Lookup Server`, in this order. Optional: `AEOS aepu service`, `NSI_Service`, `NSX_Service`, `AppVision Service`. SafeKit sets them to **Manual**. |
| Process checkers | `AEOS_appl.exe` and `sqlservr.exe`, checked every 10 seconds. Optional: `AEOS_aepu.exe`, `NSI_service.exe`, `NSX_service.exe`, `AppServer.exe`. If a process stops, SafeKit restarts the services. |
| Replicated folders | The SQL Server DATA and Log folders, for example `C:\Program Files\Microsoft SQL Server\MSSQL13.MSSQLSERVER\MSSQL\DATA` and `...\MSSQL\Log`, and `C:\AEOS\data\aemon\configurations`. Adapt them to your installation. |
| Virtual IP address | An address in the same subnet as the two servers, with a DNS or hosts entry for the cluster name, for example `cls.nedap.fr`. |

`start_prim.ps1` starts the services in the order of the SERVICES list and stops the module if a service does not start. `stop_prim.ps1` stops them in the reverse order.

### What to configure in AEOS {#nedap-aeos-configuration}

The Nedap guide describes these settings:

  * **AEOS licence:** it must be issued for the virtual IP address of the cluster.
  * **Certificates:** with the Nedap self-signed certificates, add the cluster name and the names of both servers to the AEOS certificate, on both servers. With your own certificate authority, use a certificate request.
  * **SQL connection:** when SQL Server is on the same servers, AEOS connects to SQL Server through the virtual IP address, not the address of a server.
  * **Clients and controllers:** AEOS Classic, the Dashboard, AEOS Capture, AEOS Cardprinter, the Socket Interface and the physical or virtual AEPUs use the cluster name. Declare both servers as lookup servers in AEmon.

## How does the SafeKit mirror cluster work for Nedap? {#safekit-mirror-cluster}

  1. **Normal operation:** AEOS and SQL Server run on the primary server. SafeKit replicates every write to the replicated folders to the secondary server in real time.
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If `AEOS_appl.exe` or `sqlservr.exe` stops, SafeKit first restarts the services on the same server.
  3. **Failover:** the secondary server takes the virtual IP address and starts SQL Server, the AEOS Application Server and the AEOS Lookup Server.
  4. **Recovery:** SQL Server performs its normal crash recovery. As the database was replicated synchronously, the access rights and events are up to date. The AEPUs reconnect to the cluster name.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. AEOS keeps running during this time.

The failover time is the detection time plus the start time of SQL Server and AEOS.

For details on replication, heartbeats and split-brain protection, see the [mirror cluster architecture](/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Protecting AEOS with other security applications {#nedap-several-applications}

AEOS often runs next to other critical applications: video management software, video analytics, a PSIM or a building management system. With SafeKit, you can protect all of them on the same two physical servers, with the [hyperv.safe](/solutions/hyper-v-replication-automatic-failover-load-balancing/) module:

  * **One virtual machine per application:** for example, VM1 runs AEOS and SQL Server, VM2 the video management server and VM3 the video analytics. Each virtual machine keeps its own operating system, its own settings and its own vendor support.
  * **One SafeKit module per virtual machine:** SafeKit replicates the files of each virtual machine to the other Hyper-V server in real time, synchronously. If a server fails, SafeKit restarts the virtual machines on the other server.
  * **Active-active servers:** each virtual machine can run on either server, and each server is the backup of the other.
  * **No knowledge of the applications needed:** SafeKit restarts the whole virtual machine, so you do not need to know the services or the data folders of each application.
  * **One console for all the applications:** the SafeKit web console shows the state of every module and manages failover and failback.

The failover takes longer than with nedap.safe, because the whole virtual machine restarts. Use nedap.safe when AEOS runs on its own servers, and hyperv.safe when several applications share the same two servers.

## When SafeKit is not the right choice for Nedap {#safekit-ha-limitations}

  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication.
  * **The data volumes are very large:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s.

See all the limits in the [Nedap quick installation guide](/quick-install/safekit-quick-installation-guide-with-nedap/#safekit-ha-limitations).

## Nedap AEOS high availability FAQ {#nedap-ha-faq}

### Is the SafeKit solution validated by Nedap? {#nedap-validation}

Yes. The nedap.safe module has been validated by Nedap support. Nedap France wrote the [step-by-step guide for an AEOS and SQL Server cluster with SafeKit (PDF)](/downloads/docs/NEDAP_AEOS_CLUSTER_SAFEKIT.pdf), with the cluster tests: manual failover and server failure.

### Can SQL Server run on another server? {#nedap-external-sql}

Yes. Remove the SQL folders, the `sqlservr.exe` checker and `MSSQLSERVER` from the module, and protect SQL Server with its own SafeKit cluster and the [sqlserver.safe](/solutions/sql-server-high-availability-synchronous-replication-failover/) module. AEOS then connects to SQL Server through the virtual IP address of the SQL cluster.

### Can I protect a virtual AEPU, Nedap SQL Import or Export, or AppVision? {#nedap-optional-components}

Yes. Add their services to the SERVICES list, their folders to the replicated folders and their processes to the checkers. These lines are already in nedap.safe, as comments.

### What happens to the door controllers during a failover? {#nedap-door-controllers}

The AEPUs reconnect to the cluster name when AEOS restarts on the other server. Declare both servers as lookup servers, so that each AEPU finds the active one.

{{%  insert-safekit-security-case-en  %}}

## Related pages {#related-pages}

  * [Quick installation guide: Nedap AEOS (nedap.safe)](/quick-install/safekit-quick-installation-guide-with-nedap/)
  * [Nedap AEOS cluster with SafeKit: guide by Nedap France (PDF)](/downloads/docs/NEDAP_AEOS_CLUSTER_SAFEKIT.pdf)
  * [Electronic access control software (EACS) redundancy](/use-cases/electronic-access-control-software-eacs-redundancy/)
  * [SQL Server high availability](/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [All SafeKit high availability solutions](/solutions/)

Nedap and AEOS are trademarks of Nedap N.V.

{{%  insert-safekit-4-buttons-en  %}}