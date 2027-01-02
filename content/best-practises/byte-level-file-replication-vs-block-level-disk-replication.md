---
title: "File vs block-level replication software for HA"
canonical: "https://safekit.eviden.com/best-practises/byte-level-file-replication-vs-block-level-disk-replication/"
aliases:
  - "/byte-level-file-replication-vs-block-level-disk-replication/"
  - "/products/high-availability-software-for-application-clustering/byte-level-file-replication-vs-block-level-disk-replication/"
description: "Byte-level file replication vs block-level disk replication: pros and cons, and SafeKit vs DRBD, Storage Replica, SIOS DataKeeper and Double-Take."
category: "best-practises"
lang: "en"
topics: "Byte-level file replication vs block-level disk replication in a high availability cluster, Pros and cons of byte-level file replication vs block-level disk replication, FAQ: file replication vs. block replication"
hashpart: "byte-level-file-replication-vs-block-level-disk-replication-in-a-high-availability-cluster, pros-and-cons-of-byte-level-file-replication-vs-block-level-disk-replication, faq-file-replication-vs-block-replication"
image: "/images/en/safekit-byte-level-file-replication-vs-block-level-disk-replication.jpg"
display_image: "/images/en/safekit-byte-level-file-replication-vs-block-level-disk-replication.webp"
image_alt: "Byte-level file replication versus block-level disk replication in a high availability cluster"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Is SafeKit an alternative to DRBD, Storage Replica, SIOS DataKeeper, NEC EXPRESSCLUSTER, Veritas InfoScale, OpenText (Double-Take), Arcserve or Neverfail?", "answer": "**Yes, for synchronous replication and automatic failover between two servers.** DRBD, Storage Replica and SIOS DataKeeper rely on a separate cluster manager (Pacemaker, Windows Server Failover Clustering or SIOS LifeKeeper), NEC EXPRESSCLUSTER X and Veritas InfoScale include their own cluster manager, and OpenText Availability, Arcserve RHA and Neverfail Continuous replicate files and take over the server identity on failover. SafeKit replicates the application directories at file level, even on the system disk, with no dedicated volume of the same size on each server, and integrates failover, virtual IP and application monitoring in the same product, and only fails over to a server whose data is synchronized. Block-level replication remains a good fit when a whole volume must be replicated regardless of its content, or when the data set contains millions of files."}, {"question": "How is split brain handled with block replication and with SafeKit?", "answer": "**With block-level replication, split brain is handled by the cluster manager.** A two-node Windows Server Failover Clustering cluster is normally configured with a witness (disk, file share or cloud) to keep quorum, and Pacemaker clusters rely on fencing or a quorum device. NEC EXPRESSCLUSTER X resolves network partitions with a ping or HTTP target, or with a witness server. SafeKit handles split brain itself, without a third machine, a quorum disk or a special heartbeat line: after a network isolation, the application runs on a single server and the data stays consistent."}, {"question": "How does SafeKit compare with OpenText Availability (Double-Take, Carbonite), Arcserve RHA or Neverfail?", "answer": "**These products also replicate byte-level file changes and fail over automatically, with different trade-offs.** OpenText Availability, formerly Double-Take and then Carbonite Availability, and Arcserve RHA replicate asynchronously on Windows and Linux: the most recent writes not yet sent to the replica server can be lost on failover. Neverfail Continuous replicates file and registry changes and clones the server identity, with the same name and IP address on both servers. SafeKit also keeps the full identity of a machine with its Hyper-V and KVM modules (hyperv.safe and kvm.safe): the whole virtual machine is replicated synchronously, with its operating system, host name, IP address and Windows registry, and restarted on the other server. Each virtual machine runs in its own module, so both servers can be active: you choose which virtual machines to replicate and on which server each one runs, which is more flexible than an active/passive standby server. SafeKit replicates the application directories synchronously on Windows and Linux, so a failover loses no committed data, and the same product also provides farm clusters with network load balancing and active/active mirror clusters with two application modules. Asynchronous replication products remain a good fit for disaster recovery over long distances, where latency rules out synchronous replication."}]
schemaMentions: [{"name": "DRBD", "maker": "LINBIT"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "SIOS DataKeeper", "maker": "SIOS Technology"}, {"name": "SIOS LifeKeeper", "maker": "SIOS Technology"}, {"name": "NEC EXPRESSCLUSTER X", "maker": "NEC"}, {"name": "Veritas InfoScale Volume Replicator", "maker": "Arctera"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "OpenText Availability", "maker": "OpenText"}, {"name": "Double-Take Availability", "maker": "OpenText"}, {"name": "Arcserve Replication and High Availability", "maker": "Arcserve"}, {"name": "Neverfail Continuous", "maker": "Neverfail"}]
---

# File vs block-level replication software for HA {#file-replication-vs-disk-replication-for-ha}

<div class="hero">

<div class="hero-copy">

Byte-level file replication vs block-level disk replication: how SafeKit replicates only changed data in files for zero data loss and fast failover.

</div>

![Byte-level file replication versus block-level disk replication in a high availability cluster](/images/en/safekit-byte-level-file-replication-vs-block-level-disk-replication.webp)

</div>

![Byte-level file replication with SafeKit compared with block-level disk replication](/images/en/file-replication-vs-disk-replication.svg "w:728")

## Byte-level file replication vs block-level disk replication in a high availability cluster {#byte-level-file-replication-vs-block-level-disk-replication-in-a-high-availability-cluster}

### Overview {#overview}

This article compares the pros and cons of byte-level file replication and block-level disk replication in a high availability cluster. It looks at four criteria: the volume of replicated data, the impact on application data organization, the recovery time and the simplicity of implementation.


The comparison table below explains in detail the byte-level file replication implemented by SafeKit. SafeKit is a high availability software product.

Examples of block-level disk replication products include DRBD on Linux, Microsoft Storage Replica and SIOS DataKeeper on Windows, and NEC EXPRESSCLUSTER (mirror disks) and Veritas InfoScale Volume Replicator on both Windows and Linux.

Examples of byte-level file replication products with failover include SafeKit, OpenText Availability (formerly Double-Take and then Carbonite Availability), Arcserve Replication and High Availability (RHA) and Neverfail Continuous.

### What is byte-level file replication? {#what-is-byte-level-file-replication}

With byte-level file replication, only the modifications inside files are replicated. This technology is used by the [SafeKit high availability software](</>).

To avoid any data loss in case of failure, a high availability cluster requires [synchronous replication](</best-practises/synchronous-replication-vs-asynchronous-replication/>). Asynchronous replication is suited for backup solutions.

Only the data modified by applications inside their files is replicated. No extra data is replicated.

There is no impact on the data organization of an application. For example, byte-level file replication works even if the application data is on the system disk.

In the event of a failover, the recovery time (RTO) is only the time needed to restart the application on the secondary server. The application uses the replicated files.

Finally, the solution is very simple to configure. You only configure the paths of the directories to replicate.

### What is block-level disk replication? {#what-is-block-level-disk-replication}

With block-level disk replication, all the modifications inside a disk are replicated. This technology is used by the [DRBD open source software](<https://linbit.com/drbd/>).

The replicated data is not limited to the information modified by applications. Extra data is also replicated, such as the metadata that manages the disk. Examples are the list of free blocks and the internal information of the file system.

There is a strong impact on the organization of application data. All data must be stored on the replicated disk. This requires at least a reconfiguration of the application. It is usually impossible if some data to replicate is on the system disk, because each server must keep its own system disk.

After a failover, the file system on the replicated disk must be recovered. This recovery procedure increases the recovery time (RTO).

Finally, the solution is not easy to configure. Configuring a special disk with a file system requires specific skills. Moving the application data to the replicated disk also requires good knowledge of the application.

## Pros and cons of byte-level file replication vs block-level disk replication {#pros-and-cons-of-byte-level-file-replication-vs-block-level-disk-replication}

Criteria | **Cluster with byte-level file replication** | **Cluster with block-level disk replication**  
---|---|---  
Product |  • [SafeKit on Windows and Linux](/)  |  • Disk replication products such as [DRBD](https://linbit.com/drbd/)   
Application data organization |  • No impact on application data organization with SafeKit.<br>• [You only define the directories to replicate in real time](/architectures/file-replication-byte-level-with-failover-mirror-cluster/).<br>• Even directories inside the system disk can be replicated.  |  • Impact on application data organization.<br>• The application needs a special configuration to put its data on the replicated disk.<br>• Data on the system disk usually cannot be replicated.   
Data replication |  • Synchronous byte-level file replication.<br>• The file modification operations generated by the application are replicated.<br>• Metadata is not replicated. Only the data modified inside files is replicated, not entire files.<br>• [Synchronous replication to avoid data loss on failure](/best-practises/synchronous-replication-vs-asynchronous-replication/).  |  • All data modified on the replicated disk is replicated.<br>• Both application data and metadata are replicated.<br>• For example, the last access time of a file is replicated. This time changes each time the file is read.   
Complexity of deployment |  • Simple: install the software on 2 servers.  |  • Complex: specific IT skills are required to configure the OS and the replicated disk.   
Failover |  • The application is simply restarted on the secondary server.  |  • The file system is remounted on the replicated disk.<br>• A recovery procedure checks and repairs the file system.<br>• Then the application is restarted.   
Failback |  • Automatic failback.<br>• Resynchronization of data on the secondary server without stopping the application on the primary server.<br>• Failover is not possible until the data is resynchronized.  |  • Features vary from one product to another.   
Quorum and split brain |  • After a network isolation (split brain), the application runs on a single server.<br>• Data stays consistent after a split brain.<br>• Split brain is managed without a third machine, a quorum disk or a special heartbeat line.<br>• [More information on heartbeat, failover and quorum](/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)  |  • A special quorum disk or a third quorum server is usually required to manage split brain.   
Suited for |  • [Software vendors who want to add a simple high availability option to their application](/use-cases/application-clustering-software/)  |  • Companies with clustering experts in their IT teams.   
  

## FAQ: file replication vs. block replication {#faq-file-replication-vs-block-replication}

### Is SafeKit an alternative to DRBD, Storage Replica, SIOS DataKeeper, NEC EXPRESSCLUSTER, Veritas InfoScale, OpenText (Double-Take), Arcserve or Neverfail? {#is-safekit-an-alternative-to-drbd-storage-replica-or-sios-datakeeper}

**Yes, for synchronous replication and automatic failover between two servers.** These products differ in what they replicate and in what triggers the failover:

Product | Replication | Failover  
---|---|---  
DRBD | Block, synchronous (protocol C) or asynchronous | Separate cluster manager, usually Pacemaker with fencing  
Microsoft Storage Replica | Block (volume), synchronous or asynchronous | Windows Server Failover Clustering in a stretch cluster; manual between two standalone servers  
SIOS DataKeeper | Block (volume), synchronous or asynchronous | Windows Server Failover Clustering (Cluster Edition) or SIOS LifeKeeper  
NEC EXPRESSCLUSTER X | Block (mirror disks), synchronous or asynchronous | Built-in cluster manager: mirror disks, application and floating IP address fail over together  
Veritas InfoScale Volume Replicator | Block (volumes), synchronous or asynchronous | InfoScale Availability (Cluster Server)  
OpenText Availability (Double-Take, Carbonite) | File (byte level), asynchronous | Built-in, automatic or manual: the target server takes the identity of the source (IP address or DNS update)  
Arcserve RHA | File (byte level), asynchronous | Built-in, automatic or manual: IP address move, DNS redirection or computer name switch  
Neverfail Continuous | File and registry changes | Built-in: a cloned standby server takes over the whole server identity (active/passive)  
**SafeKit** | **File (bytes changed in files), synchronous** | **Built-in: application restart with a virtual IP, application checkers, split brain handling without a third machine; whole virtual machines with hyperv.safe and kvm.safe, in active/active**  

SafeKit replicates the application directories at file level, even on the system disk, with no dedicated volume of the same size on each server, and integrates failover, virtual IP and application monitoring in the same product, and only fails over to a server whose data is synchronized. Block-level replication remains a good fit when a whole volume must be replicated regardless of its content, or when the data set contains millions of files.

### How is split brain handled with block replication and with SafeKit? {#how-is-split-brain-handled-with-block-replication-and-safekit}

**With block-level replication, split brain is handled by the cluster manager.** A two-node Windows Server Failover Clustering cluster is normally configured with a witness (disk, file share or cloud) to keep quorum, and Pacemaker clusters rely on fencing or a quorum device. NEC EXPRESSCLUSTER X resolves network partitions with a ping or HTTP target, or with a witness server. SafeKit handles split brain itself, without a third machine, a quorum disk or a special heartbeat line: after a network isolation, the application runs on a single server and the data stays consistent.

### How does SafeKit compare with OpenText Availability (Double-Take, Carbonite), Arcserve RHA or Neverfail? {#how-does-safekit-compare-with-opentext-availability-arcserve-rha-or-neverfail}

**These products also replicate byte-level file changes and fail over automatically, with different trade-offs.** OpenText Availability, formerly Double-Take and then Carbonite Availability, and Arcserve RHA replicate asynchronously on Windows and Linux: the most recent writes not yet sent to the replica server can be lost on failover. Neverfail Continuous replicates file and registry changes and clones the server identity, with the same name and IP address on both servers. SafeKit also keeps the full identity of a machine with its Hyper-V and KVM modules (hyperv.safe and kvm.safe): the whole virtual machine is replicated synchronously, with its operating system, host name, IP address and Windows registry, and restarted on the other server. Each virtual machine runs in its own module, so both servers can be active: you choose which virtual machines to replicate and on which server each one runs, which is more flexible than an active/passive standby server. SafeKit replicates the application directories synchronously on Windows and Linux, so a failover loses no committed data, and the same product also provides farm clusters with network load balancing and active/active mirror clusters with two application modules. Asynchronous replication products remain a good fit for disaster recovery over long distances, where latency rules out synchronous replication.

DRBD and LINBIT are trademarks of LINBIT. Microsoft and Windows Server are trademarks of Microsoft Corporation. SIOS DataKeeper and SIOS LifeKeeper are trademarks of SIOS Technology Corp. OpenText, Carbonite and Double-Take are trademarks of Open Text Corporation or its affiliates. Arcserve is a trademark of Arcserve, LLC. Neverfail is a trademark of Neverfail LLC.


{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}