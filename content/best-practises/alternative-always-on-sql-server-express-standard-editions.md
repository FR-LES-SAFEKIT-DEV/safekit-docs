---
title: "Always On alternative for SQL Server Standard"
canonical: "https://safekit.eviden.com/best-practises/alternative-always-on-sql-server-express-standard-editions/"
aliases:
  - "/alternative-always-on-sql-server-express-standard-editions/"
  - "/products/high-availability-software-for-application-clustering/alternative-always-on-sql-server-express-standard-editions/"
description: "SQL Server Always On alternative for Express and Standard: SafeKit vs basic availability groups and FCI, without a failover cluster."
category: "best-practises"
lang: "en"
topics: "Alternative to Always On SQL Server for Express and Standard editions, SafeKit compared with SQL Server Always On, How does the SafeKit mirror cluster work for Microsoft SQL Server?, Video Guide: Configuring a SafeKit HA mirror cluster for SQL Server, FAQ: SafeKit or SQL Server Always On"
hashpart: "alternative-to-always-on-sql-server-for-express-and-standard-editions, safekit-vs-sql-server-always-on, safekit-mirror-cluster, videoguide-safekit-mirror-cluster, faq-safekit-or-sql-server-always-on"
image: "/images/en/safekit-alternative-always-on-sql-server-express-standard.jpg"
display_image: "/images/en/safekit-alternative-always-on-sql-server-express-standard.webp"
image_alt: "Simple alternative to SQL Server Always On with SafeKit: two database servers with real-time replication and automatic failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "When is SQL Server Always On a better choice than SafeKit?", "answer": "**When you need readable secondary replicas, more than two copies of the databases or the fastest database failover.** Always On availability groups in Enterprise edition support readable secondary replicas and several secondary replicas, and a failover only changes the role of an already synchronized secondary database, while SafeKit restarts SQL Server on the secondary server. SafeKit is a better fit for the Express and Standard editions, when the whole instance and other application folders must be protected, or when you want to avoid a Windows failover cluster, a domain dependency and a quorum witness."}]
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
---

# Always On alternative for SQL Server Standard {#always-on-alternative-for-sql-server-standard}

<div class="hero">

<div class="hero-copy">

An alternative to SQL Server Always On for Express and Standard editions: SafeKit adds synchronous replication and failover, with no SAN or Active Directory.

</div>

![Simple alternative to SQL Server Always On with SafeKit: two database servers with real-time replication and automatic failover](/images/en/safekit-alternative-always-on-sql-server-express-standard.webp)

</div>

![SafeKit high availability for SQL Server Express and Standard with synchronous replication, virtual IP and automatic failover](/images/en/sql-server-always-on-safekit-alternative.svg "w:728")

## Alternative to Always On SQL Server for Express and Standard editions {#alternative-to-always-on-sql-server-for-express-and-standard-editions}

### The solution for Microsoft SQL Server {#the-solution-for-microsoft-sql-server}

SafeKit brings high availability to Microsoft SQL Server between two redundant nodes. It provides synchronous real-time data replication and automatic failover.

The solution does not depend on the Microsoft SQL Server edition. It works with the Express and Standard editions.

### A generic product {#a-generic-product}

SafeKit is a generic product. You can replicate more than SQL Server data and logs. Your SQL Server application may have specific folders for its configuration or other files. You can replicate them in the same way. You can also restart your own services in addition to the SQL Server services.

[SafeKit installation guide for Microsoft SQL Server Express and Standard editions](</quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/>)

### Replication of the whole SQL Server instance {#replication-of-the-whole-sql-server-instance}

Always On availability groups replicate user databases. Server-level objects stored in the master and msdb system databases, such as logins, permissions and SQL Server Agent jobs, must be kept consistent manually on each replica, except with the contained availability groups introduced in SQL Server 2022. SafeKit can replicate the folders of the whole SQL Server instance, including the system databases, so logins and jobs are available after a failover.

### Without a Microsoft failover cluster {#without-microsoft-failover-cluster}

Unlike Always On SQL Server, SafeKit does not need a Microsoft failover cluster. SafeKit is an all-in-one solution. It provides a virtual IP address, synchronous real-time replication of folders, and automatic failover and failback. SafeKit needs no shared disk, unlike a SQL Server failover cluster instance (FCI), and it protects the whole instance with the Express or Standard edition. With Standard edition, Always On is limited to basic availability groups: 2 replicas, 1 database per group and no read access on the secondary replica.

### Without a domain controller or Active Directory {#without-domain-controller-and-active-directory}

SafeKit does not need a domain controller or Active Directory. Always On availability groups normally run on a Windows Server Failover Clustering cluster joined to a domain. Since Windows Server 2016, a workgroup cluster can host a domain-independent availability group, but it requires certificates for the endpoints, a common DNS suffix on all nodes, and SQL Server authentication for the applications, because the listener does not support Kerberos. SafeKit is easy to deploy and does not require any specific skills.

### No quorum witness {#without-3-nodes-for-quorum}

The Windows Server Failover Clustering cluster used by Always On needs a quorum witness in addition to the two nodes: a disk, a file share or a cloud witness. In a workgroup cluster, a file share witness requires Windows Server 2019 or later and a local account on the share. SafeKit needs only the 2 nodes. In case of network isolation, SafeKit uses a split-brain checker that pings a router acting as a witness. Multiple heartbeats are also easy to configure.

### Other redundancy and high availability solutions {#other-redundancy-and-high-availability-solutions}

With SafeKit, you can implement real-time replication and failover on Windows and Linux. This applies to any folders and services, databases, complete Hyper-V or KVM virtual machines, Docker, Kubernetes and cloud applications.

### A complete solution {#a-complete-solution}

SafeKit solves three types of problems:

  * **Hardware failures**, even the complete failure of a computer room.
  * **Software failures**, with automatic restart of critical processes.
  * **Human errors**, reduced by its ease of use and its web console.

## SafeKit compared with SQL Server Always On {#safekit-vs-sql-server-always-on}

The table below compares SafeKit with the two Always On features of SQL Server: availability groups and failover cluster instances.

| Criterion | SafeKit | Always On basic availability groups (Standard) | Always On availability groups (Enterprise) | Always On failover cluster instance (FCI) |
|---|---|---|---|---|
| SQL Server editions | Express, Standard and Enterprise | Standard | Enterprise | Standard (2 nodes) and Enterprise |
| Protected data | Whole instance and other application folders | 1 user database per group | Groups of user databases | Whole instance |
| Storage | Local disks, synchronous file replication | Local disks, database replication | Local disks, database replication | Shared storage (SAN, Storage Spaces Direct or SMB file share) |
| Cluster infrastructure | SafeKit only | Windows Server Failover Clustering (Pacemaker on Linux) | Windows Server Failover Clustering (Pacemaker on Linux) | Windows Server Failover Clustering (Pacemaker on Linux) |
| Readable secondary | No | No | Yes | No |
| Failover | SQL Server restarts on the secondary server | The synchronized secondary database becomes primary | The synchronized secondary database becomes primary | SQL Server restarts on the other node |


{{%  insert-safekit-mirror-en app="Microsoft SQL Server"  %}}
 

## Video Guide: Configuring a SafeKit HA mirror cluster for SQL Server {#videoguide-safekit-mirror-cluster}


{{%  insert-safekit-mirror-video-en  %}}

## FAQ: SafeKit or SQL Server Always On {#faq-safekit-or-sql-server-always-on}

### When is SQL Server Always On a better choice than SafeKit? {#when-is-sql-server-always-on-a-better-choice-than-safekit}

**When you need readable secondary replicas, more than two copies of the databases or the fastest database failover.** Always On availability groups in Enterprise edition support readable secondary replicas and several secondary replicas, and a failover only changes the role of an already synchronized secondary database, while SafeKit restarts SQL Server on the secondary server. SafeKit is a better fit for the Express and Standard editions, when the whole instance and other application folders must be protected, or when you want to avoid a Windows failover cluster, a domain dependency and a quorum witness.

Microsoft, SQL Server and Windows Server are trademarks of Microsoft Corporation.

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}