---
title: "High availability and disaster recovery with SafeKit"
canonical: "https://safekit.eviden.com/best-practises/high-availability-disaster-recovery-hadr/"
aliases:
  - "/high-availability-disaster-recovery-hadr/"
  - "/products/high-availability-software-for-application-clustering/high-availability-disaster-recovery-hadr/"
description: "Combine SafeKit high availability (synchronous replication, RPO 0) with asynchronous backups for off-site disaster recovery on Windows and Linux."
category: "best-practises"
lang: "en"
topics: "Synchronous SafeKit Replication for HA vs. Asynchronous Backup Replication for DR, Table of Contents, Synchronous HADR: Zero Data Loss over Fast Networks (LAN/VLAN), Asynchronous HADR: Disaster Recovery over Slow Networks (WAN), How to Combine HADR and Backup for Total System Resilience, Comparison of HADR Architectures: Fast vs. Slow Networks, Video Guide: How to Implement HADR with SafeKit"
hashpart: "synchronous-safekit-replication-for-ha-vs-asynchronous-backup-replication-for-dr, table-of-contents, synchronous-hadr-fast-network, asynchronous-hadr-slow-network, hadr-resilience-strategy, hadr-architectures-comparison, videoguide-hadr-safekit"
image: "/images/en/safekit-high-availability-disaster-recovery-hadr.jpg"
display_image: "/images/en/safekit-high-availability-disaster-recovery-hadr.webp"
image_alt: "SafeKit high availability with synchronous replication on the main site, combined with asynchronous backup to a remote disaster recovery site"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Veeam Backup & Replication", "maker": "Veeam Software"}, {"name": "Commvault Cloud", "maker": "Commvault"}, {"name": "Zerto", "maker": "Hewlett Packard Enterprise"}]
trainingui:
  part_of: ""
videos:
  - id: "g5zcTjiY7T4"
    name: "SafeKit: How to implement High Availability and Disaster Recovery (HADR)"
    description: "Combine high availability and disaster recovery in a single HADR strategy with SafeKit: synchronous mirroring, failover and slow WAN design."
    uploadDate: "2026-03-04T00:00:00+01:00"
    duration: 460
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Introduction to SafeKit HADR over Stretched VLANs"
        start: 0
      - name: "How Synchronous Mirroring & Double-Acknowledgment Works"
        start: 65
      - name: "Failover Mechanics: Gratuitous ARP (GARP) & Virtual IP"
        start: 166
      - name: "Designing for Slow WAN: HA vs. Backup Strategies"
        start: 296
---

# High availability and disaster recovery with SafeKit {#high-availability-and-disaster-recovery-with-safekit}

<div class="hero">

<div class="hero-copy">

Combine SafeKit high availability (synchronous replication, RPO 0) with asynchronous backups for off-site disaster recovery on Windows and Linux.

</div>

![SafeKit high availability with synchronous replication on the main site, combined with asynchronous backup to a remote disaster recovery site](/images/en/safekit-high-availability-disaster-recovery-hadr.webp)

</div>

![A technical diagram showing why High Availability (SafeKit) and Backups are complementary: SafeKit handles hardware/software failover via synchronous replication, while asynchronous backup protects against ransomware and logical errors.](/images/en/safekit-backup-3-nodes-5-1024.svg "w:512")

## Synchronous SafeKit Replication for HA vs. Asynchronous Backup Replication for DR {#synchronous-safekit-replication-for-ha-vs-asynchronous-backup-replication-for-dr}

SafeKit provides a flexible, software-based **High Availability and Disaster Recovery (HADR) architecture** that eliminates the need for expensive shared storage. By implementing **synchronous replication** across a stretched VLAN between Server 1 and Server 2, SafeKit ensures that your critical applications remain "live" and consistent between two redundant sites.

To address the constraints of lower-bandwidth WANs, SafeKit is designed to be paired with **backup and recovery solutions**. This allows organizations to maintain 24/7 uptime through automatic failover while securing historical data for offsite disaster recovery.

Consequently, the environment is protected against hardware or software failures via SafeKit, and secured against logical errors and cyber threats like ransomware through the backup solution.
## Table of Contents {#table-of-contents}

  * [Synchronous HADR: Zero Data Loss over Fast Networks (LAN/VLAN)](#synchronous-hadr-fast-network)
  * [Asynchronous HADR: Disaster Recovery over Slow Networks (WAN)](#asynchronous-hadr-slow-network)
  * [How to Combine HADR and Backup for Total System Resilience](#hadr-resilience-strategy)
  * [Comparison of HADR Architectures: Fast vs. Slow Networks](#hadr-architectures-comparison)
  * [Video Guide: How to Implement HADR with SafeKit](#videoguide-hadr-safekit)
  * [🔍 Explore SafeKit](#hub)



{{%  insert-safekit-4-buttons-en  %}}
 

## Synchronous HADR: Zero Data Loss over Fast Networks (LAN/VLAN) {#synchronous-hadr-fast-network}

### How to implement HADR over a fast network? {#hadr-fast-network-architecture}


![Architecture combining High Availability and Disaster Recovery (HADR) without shared disks](/images/en/remote-datacenters.png "w:256")


To implement HADR over a fast network, deploy two nodes across remote sites to provide High Availability and Disaster Recovery simultaneously. This setup ensures that your application remains available even if an entire site fails, without the complexity of a shared storage infrastructure.

### Why use a SANless HADR solution for fast networks? {#sanless-hadr-solution}

A SANless solution like SafeKit is essential because it replicates data synchronously and in real-time between two nodes without shared disks. Because synchronous replication ensures zero data loss (RPO=0), the software can trigger an automatic application failover instantly if a hardware or software failure occurs.

### What are the network requirements for synchronous HADR? {#extended-lan-vlan-requirements}

Synchronous HADR requires an extended LAN or a stretched VLAN for three critical reasons:

  * **Virtual IP Failover:** A single subnet is required. The [virtual IP address](</best-practises/how-a-virtual-ip-address-works/>) can then move automatically between nodes.
  * **Low Latency:** [Synchronous replication](</best-practises/synchronous-replication-vs-asynchronous-replication/>) with no data loss typically requires a network round-trip time of less than 5ms.
  * **High Bandwidth:** A connection of 1 Gb/s or more is required to ensure rapid data resynchronization during a failback.


## Asynchronous HADR: Disaster Recovery over Slow Networks (WAN) {#asynchronous-hadr-slow-network}

### How to implement HADR over a slow network? {#hadr-slow-network-architecture}


![HADR architecture separating High Availability from Disaster Recovery](/images/en/hadr-slow-network-1.png "w:256")


To implement HADR over a slow network (WAN), the architecture typically separates **High Availability** from **Disaster Recovery**. In this scenario, two nodes are deployed at the primary site for local redundancy, while a separate backup or asynchronous replication strategy is used to protect data at a distant remote site.

### What is the best HADR solution for low-bandwidth connections? {#sanless-ha-with-remote-dr}

The optimal solution involves deploying **SafeKit** at the primary site for local High Availability using synchronous real-time replication and automatic failover. For the disaster recovery site, data is protected via asynchronous replication or scheduled backups through the slow network, ensuring that local uptime is maintained without being bottlenecked by WAN latency. To achieve this architecture, a dedicated **backup solution** (other than SafeKit) is required to manage the data transfer and restoration at the remote site. 

### How does failover work with a remote Disaster Recovery site? {#dr-site-failover-process}

Because asynchronous replication over a slow network involves potential data loss (RPO > 0), the failover process to a disaster recovery site is typically manual and managed by an administrator:

  * **Data Restoration:** Backups are restored onto secondary servers at the DR site. Modern solutions restore virtual machines (VMs) quickly to reduce recovery time. An example is **Veeam**.
  * **DNS Rerouting:** Traffic is redirected to the DR site at the DNS level. The recovery time depends on DNS cache timeouts (TTL), and some client applications may require a restart to pick up the new IP address.
  * **Manual Decision:** An administrator must verify data integrity at the remote site before authorizing the switch to the secondary data center.


## How to Combine HADR and Backup for Total System Resilience {#hadr-resilience-strategy}

### Comparing High Availability and Data Backup {#ha-vs-backup-comparison}


![SafeKit high availability software logo](/images/en/safekit-icon-512x512-1.png "w:64")

 

![Data Backup strategy icon](/images/en/backup-icon.png "w:64")


Although both are critical for data protection, **High Availability (HA)** and **Backup Solutions** target different risks. **High Availability** , powered by SafeKit, provides a "live" failover mechanism to keep applications accessible during server outages or hardware failures. Conversely, a **Backup Solution** acts as a "historical" archive. While HA ensures 99.99% system availability by replicating data in real-time, backup focuses on data integrity, providing the necessary restoration points to recover from logical errors, accidental deletions, or ransomware attacks.

### Is High Availability a substitute for a Backup strategy? {#ha-vs-backup-ransomware}

No, High Availability and backups are complementary, not interchangeable. While **SafeKit** ensures **business continuity** by keeping applications running during a hardware crash, it does not guard against logical errors, accidental deletions, or ransomware attacks. For example, because real-time replication mirrors every change instantly, a ransomware attack on the primary node will be immediately duplicated on the secondary node. To recover from such cyber threats or accidental deletions, you need a dedicated **backup solution** with a robust retention policy. This allows you to "rewind" your environment to a healthy state from before the corruption occurred. Backup solutions with retention policies, such as Veeam Backup & Replication, Commvault Cloud and Zerto, are compared with SafeKit in [Synchronous vs. asynchronous replication](</best-practises/synchronous-replication-vs-asynchronous-replication/#which-backup-solutions-complement-safekit>).

Veeam is a trademark of Veeam Software. Commvault and Commvault Cloud are trademarks of Commvault Systems, Inc. Zerto is a trademark of Hewlett Packard Enterprise.

### Optimizing RTO and RPO: The Synergy Between HA and Backup {#ha-backup-rpo-rto}

To build a truly resilient infrastructure, you must integrate both High Availability and backup into a unified strategy. These two technologies address different dimensions of the Recovery Time Objective (RTO) and the Recovery Point Objective (RPO). For more details, see [RTO and RPO with examples](</best-practises/what-is-rpo-and-rto-with-examples/>).

  * **High Availability (via SafeKit):** Its goal is **Instant Recovery**. SafeKit maintains a live, synchronous copy of your environment. Its RTO is close to zero. Its RPO is zero. If a server fails, the application resumes on the secondary node immediately, ensuring no service interruption or data loss during the transition.
  * **Backup Solutions:** Their goal is **Data Resilience**. While HA keeps the service "live," backup creates an "immutable" history. Backup is your safety net when the live data itself is compromised. It allows you to restore a clean version of your database from a specific point in time, before a virus or an accidental deletion occurred.


## Comparison of HADR Architectures: Fast vs. Slow Networks {#hadr-architectures-comparison}

Criteria | Fast Network (LAN/VLAN) | Slow Network (WAN)  
---|---|---  
Primary Scope | Local Redundancy & High Availability | Site-to-Site Disaster Recovery  
Use Case | Same Data Center or Campus | Remote Data Centers or Cloud Regions  
Replication Type | Synchronous (Real-time) | Asynchronous / Backup  
RPO (Data Loss) | Zero (RPO = 0) | Potential data loss (RPO > 0)  
Failover Process | Automatic | Manual (Admin decision)  
Traffic Rerouting | Virtual IP Address (VIP) | DNS Level (TTL dependent)  
Latency Requirement | Low (typically < 5ms) | Supports high latency  
Primary Recovery Goal | Immediate Business Continuity | Data Safety & Retention  
  
## Video Guide: How to Implement HADR with SafeKit {#videoguide-hadr-safekit}

###  How to Implement HADR with SafeKit: Synchronous Replication & Failover {#how-to-implement-hadr-with-safekit-synchronous-replication--failover}

Learn how to combine **High Availability (HA)** and **Disaster Recovery (DR)** into a single HADR strategy using SafeKit. This video guide explores the architecture required for 100% application uptime without the need for shared disks.

### Video Highlights {#video-highlights}

  1. 🎬 [Introduction to SafeKit HADR over Stretched VLANs](<https://www.youtube.com/watch?v=g5zcTjiY7T4&t=0s>) (1:06)
  2. 🎬 [How Synchronous Mirroring & Double-Acknowledgment Works](<https://www.youtube.com/watch?v=g5zcTjiY7T4&t=65s>) (1:41)
  3. 🎬 [Failover Mechanics: Gratuitous ARP (GARP) & Virtual IP](<https://www.youtube.com/watch?v=g5zcTjiY7T4&t=166s>) (2:10)
  4. 🎬 [Designing for Slow WAN: HA vs. Backup Strategies](<https://www.youtube.com/watch?v=g5zcTjiY7T4&t=296s>) (2:45)


### SafeKit Video: How to implement High Availability and Disaster Recovery (HADR) with SafeKit (7:40) {#safekit-video-how-to-implement-high-availability-and-disaster-recovery-hadr-with-safekit-740}

{{< safekit-video >}}




{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}