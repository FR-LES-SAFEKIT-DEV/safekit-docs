---
title: "SAN vs. NAS for a failover cluster"
canonical: "https://safekit.eviden.com/best-practises/san-vs-nas-shared-storage-for-a-failover-cluster/"
aliases:
  - "/products/high-availability-software-for-application-clustering/san-vs-nas-shared-storage-for-a-failover-cluster/"
  - "/san-vs-nas-shared-storage-for-a-failover-cluster/"
description: "SAN vs NAS shared storage for failover clusters: limits, costs and risks, and why SafeKit replication removes the need for shared storage."
category: "best-practises"
lang: "en"
topics: "SAN or NAS shared storage: which is simpler for a failover cluster?"
hashpart: "what-is-the-simplest-solution-between-a-san-vs-a-nas-shared-storage-for-a-failover-cluster"
image: "/images/en/safekit-san-vs-nas-shared-storage-failover-cluster.jpg"
display_image: "/images/en/safekit-san-vs-nas-shared-storage-failover-cluster.webp"
image_alt: "SAN shared storage with fibre channel versus NAS shared storage for a failover cluster"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# SAN vs. NAS for a failover cluster {#san-vs-nas-for-a-failover-cluster}

<div class="hero">

<div class="hero-copy">

SAN vs NAS shared storage for failover clusters: limits, costs and risks, and why SafeKit replication removes the need for shared storage.

</div>

![SAN shared storage with fibre channel versus NAS shared storage for a failover cluster](/images/en/safekit-san-vs-nas-shared-storage-failover-cluster.webp)

</div>

![SAN and NAS shared storage compared with SafeKit replication in a failover cluster](/images/en/san-vs-nas-failover-cluster.svg "w:728")

## SAN or NAS shared storage: which is simpler for a failover cluster? {#what-is-the-simplest-solution-between-a-san-vs-a-nas-shared-storage-for-a-failover-cluster}

###  SAN shared storage or NAS iSCSI shared storage for a failover cluster {#san-shared-storage-or-nas-iscsi-shared-storage-for-a-failover-cluster}


![SAN shared storage or NAS iSCSI shared storage for a failover cluster](/images/en/raw-disk-shared-storage.png "w:200")


Several elements make this architecture complex to implement:

  * On failover, switching the shared storage requires low-level commands. These commands depend on the storage manufacturer.
  * A file system recovery procedure must run before the application restarts.
  * If the file systems on both nodes access the same raw disk at the same time, the whole file system is corrupted.
  * To avoid this double access, you must configure a quorum disk.


###  NAS SMB shared storage or NAS NFS shared storage for a failover cluster {#nas-smb-shared-storage-or-nas-nfs-shared-storage-for-a-failover-cluster}


![NAS SMB shared storage or NAS NFS shared storage for a failover cluster](/images/en/nas-shared-storage-1.png "w:200")


Several elements make this architecture simple to implement:

  * On failover, switching the shared storage only requires remounting the external file system.
  * No file system recovery procedure is required before the application restarts.
  * If both nodes access the same shared file system at the same time, the file system is not corrupted.
  * However, when nodes are isolated, the same application can still run on both nodes. This double execution can corrupt the application data in the shared storage.


###  Real-time replication and failover with Eviden SafeKit {#real-time-replication-and-failover-with-eviden-safekit}


![Real-time replication and failover with SafeKit](/images/en/no-shared-storage.png "w:200")


SafeKit does not have these issues. With SafeKit, replication and failover do not require shared storage.

However, if SafeKit must manage shared storage:

  * Use NAS SMB or NAS NFS shared storage.
  * Put the mount and umount commands for the external file system in the restart scripts.
  * Configure the SafeKit [split-brain checker](</best-practises/heartbeat-failover-quorum-windows-linux-cluster/>). It prevents a double execution of the same application on the shared storage when nodes are isolated.



{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}