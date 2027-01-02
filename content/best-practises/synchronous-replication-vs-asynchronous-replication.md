---
title: "Synchronous vs asynchronous replication: which to choose?"
canonical: "https://safekit.eviden.com/best-practises/synchronous-replication-vs-asynchronous-replication/"
aliases:
  - "/products/high-availability-software-for-application-clustering/synchronous-replication-vs-asynchronous-replication/"
  - "/synchronous-replication-vs-asynchronous-replication/"
description: "Synchronous replication loses no data on failover, asynchronous can lose the last writes. How each works, semi-synchronous and a comparison table."
category: "best-practises"
lang: "en"
topics: "Is Data Lost on Application Failover with Synchronous or Asynchronous Replication?, Table of Contents, How Does Asynchronous Replication Work?, How Does Synchronous Replication Work?, How Does Semi-Synchronous Replication Work?, Final Verdict: Choosing the Right Replication for High Availability, Comparison Table: Synchronous vs. Asynchronous vs. Semi-Synchronous, Video Guide: Configuring Synchronous Real-Time Replication and High Availability, FAQ: Replication Strategies in High Availability Clusters"
hashpart: "data-loss-risk-synchronous-vs-asynchronous-failover, table-of-contents, how-asynchronous-replication-works, how-synchronous-replication-works, how-semi-synchronous-replication-works, best-practices-synchronous-vs-asynchronous-replication, comparison-synchronous-asynchronous-replication, videoguide-synchronous-real-time-replication-ha, faq-replication-high-availability"
image: "/images/en/safekit-synchronous-vs-asynchronous-replication.jpg"
display_image: "/images/en/safekit-synchronous-vs-asynchronous-replication.webp"
image_alt: "Synchronous replication with no data loss versus asynchronous replication with missing data between two servers"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Does SafeKit send the full file over the network every time it is modified?", "answer": "**No.** SafeKit utilizes **byte-level replication**. It intercepts specific I/O modifications inside files and replicates only the changed bytes, minimizing network traffic."}, {"question": "Is the replication triggered every time the application writes to its files?", "answer": "**No.** Replication occurs only when the application requests an **I/O commit** to the local disk. SafeKit ensures this data is acknowledged by the secondary server before completing the write."}, {"question": "Does synchronous replication slow down my application?", "answer": "Latency is tied to the **Network Round Trip Time (RTT)**. On a LAN, the impact is negligible (similar to NAS/SAN storage). On high-latency WANs, asynchronous modes are often preferred to avoid performance bottlenecks and a backup solution (not SafeKit) is required."}, {"question": "When must I choose synchronous vs. asynchronous replication?", "answer": "Choose **Synchronous** for High Availability (automatic failover, zero data loss). Choose **Asynchronous** for Backup/DR where distance prevents real-time syncing and automatic failover is not required."}, {"question": "Does SafeKit support asynchronous replication?", "answer": "**No.** SafeKit is an HA solution requiring zero data loss for **automatic failover**. For purely asynchronous needs, look for Backup solutions."}, {"question": "Does High Availability remove the need for a backup solution?", "answer": "**No, high availability does not remove the need for a comprehensive backup solution.**\r\n\r\nReal-time replication solutions like SafeKit ensure business continuity. However, they serve a different purpose than backups. Real-time replication is designed to protect against hardware failure and server downtime, but it cannot protect against cyber threats like ransomware encrypting both nodes simultaneously. Only a backup solution with a retention policy can solve this issue."}, {"question": "How can I combine synchronous and asynchronous replication?", "answer": "You can use a **3-node hybrid architecture**: a 2-node local cluster with synchronous replication for HA, and a third remote copy via a backup solution with asynchronous replication for Disaster Recovery.\r\n\r\n**See for more information:** [SafeKit High Availability and Disaster Recovery (HADR)](</best-practises/high-availability-disaster-recovery-hadr/>)"}, {"question": "Which backup solutions complement SafeKit?", "answer": "**Backup and replication products that keep restore points according to a retention policy**, such as Veeam Backup & Replication, Commvault Cloud and Zerto. Veeam Backup & Replication keeps a configurable number of restore points for backups and for asynchronous VM replicas. Commvault Cloud applies retention rules based on days and backup cycles. Zerto replicates virtual machines asynchronously and continuously, with a journal history of up to 30 days. These products can recover data from a point in time before a deletion, a corruption or a ransomware attack, but the data written since the last restore point is lost. SafeKit adds synchronous replication and automatic failover with no data loss. The two approaches are complementary because they protect against different risks: SafeKit keeps the application running after a server failure with no data loss, but it also replicates a deletion or a ransomware encryption immediately to the second server, while a backup solution does not fail over automatically and loses the most recent data, but it can restore a clean copy from before the incident, often kept on a remote site."}]
schemaMentions: [{"name": "Veeam Backup & Replication", "maker": "Veeam Software"}, {"name": "Commvault Cloud", "maker": "Commvault"}, {"name": "Zerto", "maker": "Hewlett Packard Enterprise"}]
---

# Synchronous vs asynchronous replication: which to choose? {#synchronous-vs-asynchronous-replication}

<div class="hero">

<div class="hero-copy">

Synchronous vs asynchronous replication: why synchronous replication gives zero data loss (RPO 0) in a SafeKit cluster and when asynchronous fits better.

</div>

![Synchronous replication with no data loss versus asynchronous replication with missing data between two servers](/images/en/safekit-synchronous-vs-asynchronous-replication.webp)

</div>

![Comparison diagram of synchronous vs asynchronous replication showing data loss risk during failover](/images/en/synchronous-asynchronous-replication-3-1024.svg "w:512")

## Is Data Lost on Application Failover with Synchronous or Asynchronous Replication? {#data-loss-risk-synchronous-vs-asynchronous-failover}

There is a significant difference between **synchronous replication vs. asynchronous replication**. Depending on the choice, you may experience data loss during an application failover. 

  * **Synchronous replication**, as implemented by SafeKit, is essential for **High Availability (HA)**. It ensures the failover of transactional applications without losing a single byte: all committed data on the primary server's disk is also present on the secondary server's disk.
  * **Asynchronous replication** is typically used for **Backup and Disaster Recovery (DR)**. With asynchronous replication, committed data on the primary server's disk can be lost in the event of a failure. This data was not yet copied to the remote site.
  * **Semi-synchronous replication** is an alternative solution where committed data reaches the secondary server but is not necessarily written to its disk.


It is important to understand that these solutions are **complementary**. Synchronous replication with SafeKit protects your environment against hardware or software failures and maintains 24/7 uptime. A backup solution secures your historical data against logical errors and cyber threats like ransomware. Examples include Veeam Backup & Replication, Commvault Cloud and Zerto, which use asynchronous replication or scheduled backups with retention policies to keep restore points over days or weeks.

To help you choose the best architecture for your needs, this article explains the technical mechanisms and their impact on application failover.




{{%  insert-safekit-4-buttons-en  %}}
 

## Table of Contents {#table-of-contents}

  * [Is Data Lost on Application Failover with Synchronous or Asynchronous Replication?](#data-loss-risk-synchronous-vs-asynchronous-failover)
  * [How Does Asynchronous Replication Work?](#how-asynchronous-replication-works)
  * [How Does Synchronous Replication Work?](#how-synchronous-replication-works)
  * [How Does Semi-Synchronous Replication Work?](#how-semi-synchronous-replication-works)
  * [Final Verdict: Choosing the Right Replication for High Availability](#best-practices-synchronous-vs-asynchronous-replication)
  * [Comparison Table: Synchronous vs. Asynchronous vs. Semi-Synchronous](#comparison-synchronous-asynchronous-replication)
  * [Video Guide: Configuring Synchronous Real-Time Replication and High Availability](#videoguide-synchronous-real-time-replication-ha)
  * [FAQ: Replication Strategies in High Availability Clusters](#faq-replication-high-availability)
  * [SafeKit High Availability Navigation Hub](#hub)


## How Does Asynchronous Replication Work? {#how-asynchronous-replication-works}

In **asynchronous replication**, the primary server acknowledges write operations immediately, updating replicas later in **scheduled batches** with delay. This decoupling overcomes the latency issues of **long-distance replication**, making it a preferred strategy for **backups and disaster recovery** across remote sites.

However, this efficiency introduces the challenge of **consistency**, where the secondary server may hold outdated information. Because the secondary update occurs after the primary write is finalized, any failure of the primary server will result in the loss of **in-flight data**.

## How Does Synchronous Replication Work? {#how-synchronous-replication-works}

With **synchronous replication** as implemented by SafeKit, when a disk I/O operation is performed by the application or the file system cache on the primary server, the system ensures data consistency through a double-acknowledgment process.

SafeKit waits for the **I/O acknowledgment** from both the local disk and the secondary server before sending the final acknowledgment back to the application or the file system cache. This synchronous mechanism is essential for the **failover of transactional applications**, ensuring that transactions are fully secured on both nodes before they are considered committed.

## How Does Semi-Synchronous Replication Work? {#how-semi-synchronous-replication-works}

**Semi-synchronous replication** serves as a hybrid approach to data integrity. Like synchronous replication, SafeKit waits for an acknowledgment from both the primary and secondary servers before confirming the I/O operation to the application or file system cache.

The critical difference lies in the **secondary server's response timing**. In the semi-synchronous case, the secondary server sends an acknowledgment to the primary immediately upon **receiving the data in memory**, committing it to disk afterward. In contrast, **synchronous replication** requires the secondary server to write the I/O to the physical disk before sending the acknowledgment.

## Final Verdict: Choosing the Right Replication for High Availability {#best-practices-synchronous-vs-asynchronous-replication}

The choice between **synchronous vs. asynchronous replication** is a trade-off between absolute data integrity and network performance. For mission-critical infrastructures, this decision directly determines your **Recovery Point Objective (RPO)**.

**In summary:**

  * **Asynchronous Replication:** The gold standard for **backup** but not for **high availability**. It supports long-distance connectivity. However, there is an inherent risk of data loss, because the secondary node data lags behind the primary node data.
  * **Synchronous Replication:** The gold standard for **high availability** but not for **backup**. It ensures the secondary node files are a real-time clone of the primary, guaranteeing **zero-data-loss failover**. 
  * **Semi-Synchronous Replication:** Provides a high-performance middle ground for **high availability**. By confirming data at the memory level before the disk write, it minimizes latency while maintaining superior data protection compared to asynchronous methods. 


**⭐ SafeKit Recommendation:** For critical applications, always prioritize **synchronous or semi-synchronous replication** to guarantee business continuity, maximize performance, and eliminate the risks associated with inconsistent failover.

## Comparison Table: Synchronous vs. Asynchronous vs. Semi-Synchronous {#comparison-synchronous-asynchronous-replication}

Feature | Synchronous | Semi-Synchronous | Asynchronous  
---|---|---|---  
RPO (Potential Data Loss) | Zero | Zero | Not Zero (Data loss: depends on last asynchronous copy)  
Remote I/O Acknowledgment | After remote disk write | After remote RAM write | Does not wait for acknowledgment  
Performance Impact | Requires a low latency network - Depends on Round Trip Time (typically RTT<5ms) | Requires a low latency network - Depends on Round Trip Time (typically RTT<5ms) | Supports high-latency networks  
Distance Limits | Local / Stretched VLAN | Local / Stretched VLAN | Wide Area Network (WAN)  
Best For | High Availability (Automatic failover) | High Availability (Automatic failover) | Backup Solutions (Manual Failover)  
  
## Video Guide: Configuring Synchronous Real-Time Replication and High Availability {#videoguide-synchronous-real-time-replication-ha}


{{%  insert-safekit-mirror-video-en  %}}
 

## FAQ: Replication Strategies in High Availability Clusters {#faq-replication-high-availability}

### Replication Technology & Mechanics {#replication-technology--mechanics}

#### Does SafeKit send the full file over the network every time it is modified? {#safekit-byte-level-replication-vs-full-file-transfer}

**No.** SafeKit utilizes **byte-level replication**. It intercepts specific I/O modifications inside files and replicates only the changed bytes, minimizing network traffic.

#### Is the replication triggered every time the application writes to its files? {#safekit-synchronous-replication-timing}

**No.** Replication occurs only when the application requests an **I/O commit** to the local disk. SafeKit ensures this data is acknowledged by the secondary server before completing the write.

#### Does synchronous replication slow down my application? {#synchronous-replication-performance-impact}

Latency is tied to the **Network Round Trip Time (RTT)**. On a LAN, the impact is negligible (similar to NAS/SAN storage). On high-latency WANs, asynchronous modes are often preferred to avoid performance bottlenecks and a backup solution (not SafeKit) is required.

* * *

### Deployment Strategy: HA vs. Backup {#deployment-strategy-ha-vs-backup}

#### When must I choose synchronous vs. asynchronous replication? {#choosing-sync-vs-async}

Choose **Synchronous** for High Availability (automatic failover, zero data loss). Choose **Asynchronous** for Backup/DR where distance prevents real-time syncing and automatic failover is not required.

#### Does SafeKit support asynchronous replication? {#safekit-support-asynchronous}

**No.** SafeKit is an HA solution requiring zero data loss for **automatic failover**. For purely asynchronous needs, look for Backup solutions.

#### Does High Availability remove the need for a backup solution? {#high-availability-vs-backup}

**No, high availability does not remove the need for a comprehensive backup solution.**

Real-time replication solutions like SafeKit ensure business continuity. However, they serve a different purpose than backups. Real-time replication is designed to protect against hardware failure and server downtime, but it cannot protect against cyber threats like ransomware encrypting both nodes simultaneously. Only a backup solution with a retention policy can solve this issue.

#### Which backup solutions complement SafeKit? {#which-backup-solutions-complement-safekit}

**Backup and replication products that keep restore points according to a retention policy**, such as Veeam Backup & Replication, Commvault Cloud and Zerto. Veeam Backup & Replication keeps a configurable number of restore points for backups and for asynchronous VM replicas. Commvault Cloud applies retention rules based on days and backup cycles. Zerto replicates virtual machines asynchronously and continuously, with a journal history of up to 30 days. These products can recover data from a point in time before a deletion, a corruption or a ransomware attack, but the data written since the last restore point is lost. SafeKit adds synchronous replication and automatic failover with no data loss. The two approaches are complementary because they protect against different risks: SafeKit keeps the application running after a server failure with no data loss, but it also replicates a deletion or a ransomware encryption immediately to the second server, while a backup solution does not fail over automatically and loses the most recent data, but it can restore a clean copy from before the incident, often kept on a remote site.

**See for more information:** [SafeKit High Availability and Disaster Recovery (HADR)](</best-practises/high-availability-disaster-recovery-hadr/>)

Veeam is a trademark of Veeam Software. Commvault and Commvault Cloud are trademarks of Commvault Systems, Inc. Zerto is a trademark of Hewlett Packard Enterprise.

#### How can I combine synchronous and asynchronous replication? {#combining-synchronous-asynchronous-replication}

You can use a **3-node hybrid architecture**: a 2-node local cluster with synchronous replication for HA, and a third remote copy via a backup solution with asynchronous replication for Disaster Recovery.

**See for more information:** [SafeKit High Availability and Disaster Recovery (HADR)](</best-practises/high-availability-disaster-recovery-hadr/>)


{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}