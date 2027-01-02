---
title: "Shared-nothing vs shared-disk architecture: pros and cons"
canonical: "https://safekit.eviden.com/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/"
aliases:
  - "/products/high-availability-software-for-application-clustering/shared-nothing-architecture-vs-shared-disk-architecture/"
  - "/shared-nothing-architecture-vs-shared-disk-architecture/"
description: "Shared-disk vs shared-nothing cluster architecture: how each works, pros and cons, and SafeKit vs Windows failover clustering, Pacemaker, Veritas."
category: "best-practises"
lang: "en"
topics: "Shared nothing architecture vs shared disk architecture for high availability clusters, Shared Nothing Architecture vs Shared Disk Architecture: Pros and Cons, FAQ: shared-nothing vs. shared-disk cluster"
hashpart: "shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters, shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons, faq-shared-nothing-vs-shared-disk-cluster"
image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.jpg"
display_image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp"
image_alt: "Shared nothing architecture with replicated local disks versus shared disk architecture with a single disk array"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Can SafeKit replace a shared-disk failover cluster such as Windows Server Failover Clustering or Pacemaker?", "answer": "**Yes, for an application that runs on two servers and whose data can be replicated.** Windows Server Failover Clustering, Pacemaker and Veritas InfoScale usually rely on a shared disk array (SAN), or on a separate disk replication product, for the application data. SafeKit replicates the application directories in real time between the local disks of two standard servers and includes failover, virtual IP and application monitoring in a single product, with no SAN and no quorum disk. A shared-disk cluster remains relevant when a SAN is already in place and an IT team manages very large databases."}]
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "SIOS DataKeeper Cluster Edition", "maker": "SIOS Technology"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Red Hat Enterprise Linux High Availability", "maker": "Red Hat"}, {"name": "SUSE Linux Enterprise High Availability", "maker": "SUSE"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Veritas InfoScale", "maker": "Arctera"}, {"name": "NEC EXPRESSCLUSTER X", "maker": "NEC"}, {"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "Dell PowerEdge", "maker": "Dell", "type": "Product"}]
---

# Shared-nothing vs shared-disk architecture: pros and cons {#shared-nothing-vs-shared-disk-architecture}

<div class="hero">

<div class="hero-copy">

Shared-nothing vs shared-disk architecture for high availability: how SafeKit replicates data between servers to avoid SAN costs and simplify failover.

</div>

![Shared nothing architecture with replicated local disks versus shared disk architecture with a single disk array](/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp)

</div>

![SafeKit shared-nothing architecture with replicated local storage compared with a shared-disk cluster](/images/en/shared-nothing-vs-shared-disk-architecture.svg "w:728")

## Shared nothing architecture vs shared disk architecture for high availability clusters {#shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters}

### Overview {#overview}

This article compares two architectures for high availability clusters: the shared nothing architecture and the shared disk architecture. It explains their pros and cons. It covers hardware constraints, the impact on application data organization, recovery time and simplicity of implementation.


The comparison tables below detail the differences between a shared disk architecture and SafeKit. This software clustering product implements a shared nothing architecture.

### What is a shared disk architecture? {#what-is-a-shared-disk-architecture}

A shared disk architecture is based on two servers that share a disk. In case of hardware or software failure, the application automatically restarts on the other server. Microsoft failover clustering is an example of a shared disk architecture. For details, see [Failover clustering hardware requirements](<https://learn.microsoft.com/en-us/windows-server/failover-clustering/clustering-requirements>).

Other common shared-disk failover clusters include Pacemaker clusters such as Red Hat Enterprise Linux High Availability and SUSE Linux Enterprise High Availability, Veritas InfoScale, NEC EXPRESSCLUSTER X and VMware vSphere HA with shared datastores. Server vendors such as Dell also document PowerEdge cluster configurations that combine their servers and shared storage arrays with Microsoft failover clustering. For the high availability of whole virtual machines, see [VM HA vs. application HA](</best-practises/vm-ha-vs-application-ha/>).

Most of these products also offer a disk replication option that avoids shared storage:

Product | Shared-disk configuration | Disk replication option
---|---|---
Windows Server Failover Clustering | SAN or Cluster Shared Volumes | Storage Replica, Storage Spaces Direct or SIOS DataKeeper Cluster Edition
Pacemaker | Shared LVM volumes or GFS2 | DRBD
Veritas InfoScale | Shared disk groups | Veritas InfoScale Volume Replicator
NEC EXPRESSCLUSTER X | Disk resources on a shared disk | Mirror disk resources, or hybrid disk resources that mirror a shared disk to another site

These options replicate data at block level. The differences with the byte-level file replication of SafeKit are explained in [Byte-level file replication vs. block-level disk replication](</best-practises/byte-level-file-replication-vs-block-level-disk-replication/>).

This architecture usually has hardware constraints: specific external shared storage, specific cards inside the servers, and specific switches between the servers and the shared storage.

A shared disk architecture has a strong impact on the organization of application data. All application data must be located on the shared disk, so that the application can restart after a failover.

Moreover, on failover, a file system recovery procedure usually runs on the shared disk. This increases the recovery time objective (RTO).

Finally, the solution is not easy to configure. Hardware skills are required to configure the specific hardware. Application skills are also required to place application data on the shared disk.

### What is a shared nothing architecture ? {#what-is-a-shared-nothing-architecture-}

A shared nothing architecture is based on two servers that replicate data in real time. In case of hardware or software failure, the application automatically restarts on the other server. SafeKit is an example of a shared nothing architecture.

There are two types of data replication: byte-level file replication and block-level disk replication. For details, see [Byte-level file replication vs. block-level disk replication](</best-practises/byte-level-file-replication-vs-block-level-disk-replication/>). This article considers byte-level file replication, because it has many advantages over block-level disk replication.

The shared nothing architecture has no hardware constraints. The servers can be physical or virtual, with any type of disk organization. Real-time file replication runs over the standard network between the servers. [Synchronous replication](</best-practises/synchronous-replication-vs-asynchronous-replication/>) ensures zero data loss.

This architecture has no impact on application data organization. For instance, real-time file replication works even if the application data is on the system disk.

In the event of a failover, the recovery time objective (RTO) is reduced to the application restart time. The application restarts on the replicated files of the secondary server.

Finally, the solution is very simple to configure. You only configure the paths of the directories to replicate.

## Shared Nothing Architecture vs Shared Disk Architecture: Pros and Cons {#shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons}


{{%  insert-safekit-shared-nothing-vs-shared-disk-table-en  %}}

## FAQ: shared-nothing vs. shared-disk cluster {#faq-shared-nothing-vs-shared-disk-cluster}

### Can SafeKit replace a shared-disk failover cluster such as Windows Server Failover Clustering or Pacemaker? {#can-safekit-replace-a-shared-disk-failover-cluster}

**Yes, for an application that runs on two servers and whose data can be replicated.** Windows Server Failover Clustering, Pacemaker and Veritas InfoScale usually rely on a shared disk array (SAN), or on a separate disk replication product, for the application data. SafeKit replicates the application directories in real time between the local disks of two standard servers and includes failover, virtual IP and application monitoring in a single product, with no SAN and no quorum disk. A shared-disk cluster remains relevant when a SAN is already in place and an IT team manages very large databases.

Microsoft and Windows Server are trademarks of Microsoft Corporation. Red Hat is a trademark of Red Hat, Inc. SUSE is a trademark of SUSE LLC. Veritas and InfoScale are trademarks of their respective owners. VMware and vSphere are trademarks of Broadcom Inc. DRBD is a trademark of LINBIT. EXPRESSCLUSTER is a trademark of NEC Corporation. Dell and PowerEdge are trademarks of Dell Inc. SIOS DataKeeper is a trademark of SIOS Technology Corp.


{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}