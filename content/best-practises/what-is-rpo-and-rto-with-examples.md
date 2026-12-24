---
title: "What are RPO and RTO? Definitions and examples"
canonical: "https://safekit.eviden.com/best-practises/what-is-rpo-and-rto-with-examples/"
description: "What RPO and RTO mean, with examples, and how SafeKit reaches zero data loss (RPO 0) and fast automatic failover for business continuity."
category: "best-practises"
lang: "en"
topics: "Quick Summary: RPO vs. RTO, Table of Contents, How do I calculate RPO and RTO for a High Availability and Business Continuity solution?, How do I determine RPO and RTO for a Backup and Disaster Recovery solution?, How does a SafeKit Mirror Cluster achieve zero RPO and low RTO?, What are the RTO benchmarks for a SafeKit Farm Cluster with Load Balancing?, Comparison tables: RTO vs RPO, High Availability in Action: Real-Time Demos of Zero Data Loss and Near-Zero Downtime, FAQ: Optimizing RPO and RTO for Business Continuity"
hashpart: "article-summary, table-of-contents, calculate-rpo-rto-high-availability, calculate-rpo-rto-backup-solution, rpo-rto-safekit-mirror-cluster, rpo-rto-safekit-farm-cluster, rpo-vs-rto-comparison, safekit-rpo-rto-video-demos, faq-rpo-rto"
image: "/images/en/safekit-what-is-rpo-and-rto.jpg"
display_image: "/images/en/safekit-what-is-rpo-and-rto.webp"
image_alt: "RPO and RTO on a failure timeline: data loss window before the failure and recovery time until the server restarts"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Can RPO and RTO be zero?", "answer": "**Yes.** Achieving a **zero RPO** means no data loss, which is possible through synchronous data mirroring. A **near-zero RTO** is achieved through automated failover software like SafeKit, which detects failures and restarts applications on a secondary node within seconds or minutes."}, {"question": "Which is more important: RPO or RTO?", "answer": "Neither is inherently more important; they serve different roles. **RPO (Recovery Point Objective)** focuses on data loss—how much data you can afford to lose. **RTO (Recovery Time Objective)** focuses on downtime—how quickly you must be back online. For mission-critical applications, both must be minimized."}, {"question": "How do RPO and RTO differ between application-level HA and VM-level HA with SafeKit?", "answer": "While both ensure an **RPO of 0** via synchronous replication, they differ in recovery time:\r\n\r\n  * **Application Level:** Faster RTO (approx. 1 min) because only application services restart on an already running OS. It also detects specific software/process crashes.\r\n  * **VM Level:** Higher RTO because the entire Virtual Machine must reboot on the secondary host. While application-agnostic, it lacks granular monitoring of the application processes themselves."}, {"question": "What is the difference between HA and backup solutions in terms of RTO?", "answer": "High Availability (HA) typically offers a much lower RTO (seconds to minutes) because it handles local failures automatically. Disaster Recovery (DR) with backup solutions usually has a higher RTO (hours to days) because it involves recovering data and services at a geographically distant site after a major catastrophe."}, {"question": "How do I achieve the best RPO and RTO between remote sites?", "answer": "Achieving a **zero RPO** and **near-zero RTO** across remote sites requires a combination of **synchronous replication** and an **Extended LAN (Stretched VLAN)**:\r\n\r\n  * **Extended LAN / Stretched VLAN:** By stretching the same subnet (Layer 2) across two data centers, you can move an application from Site A to Site B without changing its IP address, avoiding complex DNS updates.\r\n  * **The SafeKit Solution:** SafeKit leverages this by providing a **software-defined Virtual IP (VIP)** that floats between sites. It instantly reroutes traffic to the secondary site using Gratuitous ARP (GARP).\r\n\r\n\r\nThis delivers an **RPO = 0** (real-time mirroring) and a **minimal RTO** (failover in approx. 1 minute) without human intervention."}, {"question": "Why is combining High Availability and Backup essential for optimizing RPO and RTO?", "answer": "Combining High Availability (HA) with a backup solution is the only way to achieve a recovery strategy that offers the best of both worlds. While they are often discussed together, they solve different parts of the RPO/RTO equation:\r\n\r\n  * **High Availability (via SafeKit):** Delivers a near-zero RTO and a zero RPO during hardware or software failures. By using real-time synchronous replication, the secondary server is always up-to-date. If the primary fails, the service restarts on the secondary immediately with no data loss.\r\n  * **Backup Solutions:** Backups protect against data integrity issues (like ransomware or accidental deletion). Because HA replicates changes instantly, it will \"faithfully\" replicate a virus or a deleted database record to the standby server. A backup allows you to \"go back in time\" to a point before the corruption occurred.\r\n  * **The Hybrid Approach:** For maximum resilience, organizations use a **3-node hybrid architecture**. This includes a 2-node local cluster with synchronous replication for immediate HA, and a third remote copy (asynchronous) for Disaster Recovery. This layered defense ensures that you have a \"live\" copy for instant recovery and a \"historical\" copy for data safety."}]
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Deploying High-Availability Farm Clusters"
    description: "In this demonstration, we will show how SafeKit implements a farm cluster with network load balancing and automatic failover.0:00 Deploy and manage a farm cl..."
    uploadDate: "2026-02-26"
    duration: 304
---

# What are RPO and RTO? Definitions and examples {#what-are-rpo-and-rto-definitions-and-examples}

<div class="hero">

<div class="hero-copy">

What RPO and RTO mean, with examples, and how SafeKit reaches zero data loss (RPO 0) and fast automatic failover for business continuity.

</div>

![RPO and RTO on a failure timeline: data loss window before the failure and recovery time until the server restarts](/images/en/safekit-what-is-rpo-and-rto.webp)

</div>

![RTO recovery time and RPO data loss: SafeKit RPO 0 compared with RPO greater than zero](/images/en/rpo-rto-data-loss-recovery.svg "w:512")

## Quick Summary: RPO vs. RTO {#article-summary}

  * **RPO (Recovery Point Objective):** Measures **data loss**. It defines the maximum age of files that must be recovered for operations to resume.
  * **RTO (Recovery Time Objective):** Measures **downtime**. It is the duration of time within which a business process must be restored.
  * **The Key Difference:** RPO is about **storage and backups**. RTO is about **recovery and failover speed**.
  * **SafeKit:** Delivers an **RPO of 0** (no data loss) and a **low RTO** (fast restart) through synchronous replication and automatic failover.

## Table of Contents {#table-of-contents}

  * [How do I calculate RPO and RTO for a High Availability and Business Continuity solution?](#calculate-rpo-rto-high-availability)
  * [How do I determine RPO and RTO for a Backup and Disaster Recovery solution?](#calculate-rpo-rto-backup-solution)
  * [How does a SafeKit Mirror Cluster achieve zero RPO and low RTO?](#rpo-rto-safekit-mirror-cluster)
  * [What are the RTO benchmarks for a SafeKit <span class="notranslate farm-term" translate="no">Farm</span> Cluster with Load Balancing?](#rpo-rto-safekit-farm-cluster)
  * [Comparison tables: RTO vs RPO](#rpo-vs-rto-comparison)
  * [High Availability in Action: Real-Time Demos of Zero Data Loss and Near-Zero Downtime](#safekit-rpo-rto-video-demos)
  * [FAQ: Optimizing RPO and RTO for Business Continuity](#faq-rpo-rto)
  * [SafeKit High Availability Navigation Hub](#hub)



{{%  insert-safekit-4-buttons-en  %}}
 

## How do I calculate RPO and RTO for a High Availability and Business Continuity solution? {#calculate-rpo-rto-high-availability}

### What is High Availability? {#what-is-high-availability}

**High Availability (HA)** is a technical architecture designed to ensure a system remains operational and accessible for a specified percentage of time (e.g., 99.99%).


![SafeKit high availability software logo representing synchronous replication and failover](/images/en/safekit-icon-512x512-1.png "w:128")


To achieve the RPO and RTO targets defined in a **Business Continuity Plan**, high availability is typically implemented through two primary architectures:

  * **Shared Disk System over a SAN:** A traditional cluster where 2 nodes are connected to a central Storage Area Network (SAN). If one node fails, the other one takes over access to the shared data.
  * **Synchronous Replication without Shared Storage:** A modern shared-nothing architecture, implemented by SafeKit. Data is replicated in real time between the local disks of 2 independent nodes. No SAN is needed.


### What is the RPO of a High Availability Solution? {#what-is-rpo-high-availability}

**RPO (Recovery Point Objective)** defines the maximum tolerable volume of data loss measured in time. For a true **high availability solution**, the target RPO is **zero**.

When implementing a high availability cluster with automatic failover, a **zero RPO** ensures the application restarts without data loss.

  * **Shared Disk System over a SAN:** Because both nodes access the **exact same physical blocks of data**, there is no "delta" or lag between nodes, ensuring total data consistency during a failover.
  * **Software-based Synchronous Replication:** Every "write" operation is mirrored in real time across the network. The application only receives a **write-acknowledgment** once the data is safely stored on both nodes. This synchronous "double-write" process guarantees **zero data loss** even if the primary server fails.


### What is the RTO of a High Availability Solution? {#what-is-rto-high-availability}

**RTO (Recovery Time Objective)** represents the maximum tolerable duration of downtime after a service interruption. In the context of **high availability**, the RTO should be minimal to ensure continuous access to critical applications.

To achieve a low RTO, a high availability solution utilizes **automatic failover** to detect hardware or software failures and restart the application immediately. In a typical high availability cluster, the **RTO is approximately one minute**, calculated as:

  * **Failure Detection Time:** The interval required for the system to identify a node or application heartbeat loss.
  * **Automatic Restart Time:** The time required for the application services to initialize on the surviving node.


## How do I determine RPO and RTO for a Backup and Disaster Recovery solution? {#calculate-rpo-rto-backup-solution}

### What is a Backup Solution? {#what-is-backup}

A **Backup Solution** is a data protection strategy designed to create periodic copies of data to a secondary storage device or the cloud. Unlike High Availability, backup focuses on **long-term data retention** and recovery from data corruption or site-wide disasters.


![Backup solution icon representing a backup architecture for long-term data retention](/images/en/backup-icon.png "w:128")


To meet the RPO and RTO targets defined in a **Disaster Recovery Plan**, backup is typically implemented through two primary methods:

  * **Scheduled Snapshots:** A process where point-in-time copies of data are taken at fixed intervals (e.g., daily). This defines the **RPO**, as any data modified between the last snapshot and the failure is lost.
  * **Offsite or Cloud Recovery:** An architecture where data is stored in a separate physical location. While this ensures data survival, it results in a **higher RTO** because data must be transferred and restored before the application can restart.


### What is the RPO of a Backup Solution? {#what-is-rpo-backup}

**RPO (Recovery Point Objective)** in a backup context defines the age of the files that must be recovered from storage for normal operations to resume. Unlike high availability, a **backup solution** usually involves a non-zero RPO, representing the time elapsed since the last backup was successfully completed. 

The amount of data loss in a backup strategy is determined by the **backup frequency**. Depending on the architecture, this RPO can range from minutes to 24 hours: 

  * **Incremental Snapshots:** A method where only changed data blocks are saved at set intervals. If a backup is taken every 4 hours, the **maximum RPO is 4 hours**, meaning any data created between the last snapshot and the system crash is permanently lost. 
  * **Daily Full Backups:** A traditional approach where a complete copy of the data is made once per day (usually overnight). This results in a **24-hour RPO**, which may be acceptable for non-critical data but is often insufficient for transactional databases. 


### What is the RTO of a Backup Solution? {#what-is-rto-backup}

**RTO (Recovery Time Objective)** in a backup strategy is the duration of time it takes to restore data from a backup medium and return the application to an operational state. Unlike high availability, the **RTO for backup** is significantly longer because it involves manual or scripted restoration processes. 

For a backup solution, the RTO can range from **several hours to several days**, depending on the volume of data and the recovery architecture. The total downtime is calculated as: 

  * **Data Transfer Time:** The time required to move data from the backup storage (local disks, tapes, or cloud) back to the production server. 
  * **System Reconfiguration Time:** The interval needed to pull the data into the application, rebuild indexes, and verify data integrity before users can log back in. 


## How does a SafeKit Mirror Cluster achieve zero RPO and low RTO? {#rpo-rto-safekit-mirror-cluster}

### What is the SafeKit Mirror Cluster? {#what-is-safekit-mirror-cluster}

The **SafeKit Mirror Cluster** is a software-based high availability solution that implements a shared-nothing architecture. Unlike traditional clusters that require an expensive SAN, SafeKit uses the local resources of two standard servers to create a highly resilient environment.


![SafeKit Mirror Cluster architecture showing real-time byte-level file replication between primary and secondary nodes](/images/en/safekit-prim-second-300.png "w:300")


To ensure maximum uptime and data protection within your **Business Continuity Plan**, the SafeKit mirror cluster operates through two integrated mechanisms:

  * **Real-Time Synchronous Replication:** SafeKit mirrors data across the network between the local disks of the primary and secondary nodes. This ensures that the RPO is zero, as every byte of data is secured on both servers before a transaction is finalized.
  * **Automatic IP and Application Failover:** If the primary node fails, SafeKit automatically detects the heartbeat loss and re-establishes the application and its virtual IP address on the secondary node. This results in an RTO of approximately one minute, providing seamless service continuity.


### What is the RPO of a SafeKit Mirror Cluster? {#rpo-safekit-example}

The **RPO of a SafeKit mirror cluster is zero** because the data replication between nodes is [synchronous and real-time](</best-practises/synchronous-replication-vs-asynchronous-replication/> "Synchronous vs Asynchronous Replication").

This zero-data-loss guarantee is achieved through a **write-acknowledgment** process: a write to disk is only confirmed to the application once it has been successfully written to the local disks of both the primary and secondary nodes.

In contrast, with **asynchronous replication**, the RPO is greater than zero. Because there is a delay between the primary write and the secondary update, a failure will result in data loss during the failover to the secondary server. For mission-critical **Business Continuity**, synchronous replication is the only way to ensure the application restarts with 100% data integrity.

### What is the RTO of a SafeKit Mirror Cluster? {#what-is-rto-safekit}

In a standard configuration, the **RTO of a SafeKit mirror cluster is approximately one minute**. SafeKit offers the flexibility to implement high availability at either the **application level** or the **VM level**. Each option has a different impact on the recovery time: 

  * **Application-Level HA:** This is the optimized approach used by SafeKit. The software monitors specific application services. 
    * **Hardware Failure:** RTO = _heartbeat timeout_ (default 30s) + _application restart time_.
    * **Software Failure:** RTO = _application stop time_ \+ _application restart time_.
    * **Key Benefit:** Since the Operating System is already running on the secondary node, there is no OS boot delay, resulting in the fastest possible recovery for **Business Continuity**.
  * **VM-Level HA:** In this scenario, SafeKit protects the entire virtual machine. 
    * **Failure Recovery:** RTO = _failure detection_ \+ _OS reboot time_ \+ _application restart time_.
    * **Technical Trade-off:** The RTO is naturally longer (several minutes) because the secondary node must perform a complete cold boot of the Operating System before the application can even begin to initialize.


By utilizing **application-level high availability**, SafeKit eliminates the "reboot penalty" inherent in standard virtualization, ensuring your **Business Continuity Plan** achieves the lowest possible downtime. 

## What are the RTO benchmarks for a SafeKit <span class="notranslate farm-term" translate="no">Farm</span> Cluster with Load Balancing? {#rpo-rto-safekit-farm-cluster}

### What is the SafeKit <span class="notranslate farm-term" translate="no">Farm</span> Cluster? {#what-is-safekit-farm-cluster}

The **SafeKit <span class="notranslate farm-term" translate="no">Farm</span> Cluster** is a software-based high availability solution designed for stateless applications (like web servers) that require both **scalability** and **redundancy**. Unlike a mirror cluster that focuses on data replication, a <span class="notranslate farm-term" translate="no">farm</span> cluster distributes incoming traffic across multiple active nodes.


![SafeKit Farm Cluster architecture demonstrating network load balancing and failover for stateless applications](/images/en/safekit-up-up-up-300.png "w:300")


To maintain **Business Continuity** for high-traffic environments, the SafeKit <span class="notranslate farm-term" translate="no">farm</span> cluster operates through two core mechanisms:

  * **Network Load Balancing:** SafeKit uses a virtual IP address to distribute incoming network traffic across a <span class="notranslate farm-term" translate="no">farm</span> of multiple active servers. This ensures that no single server is overwhelmed and maximizes the performance of the application.
  * **Automatic Fault Detection and Reconfiguration:** If one node in the <span class="notranslate farm-term" translate="no">farm</span> fails, SafeKit detects the failure via heartbeats and immediately redistributes its traffic among the remaining healthy nodes. This provides a near-zero RTO for the overall service, as other nodes are already active and ready to absorb the load.


### What is the RPO of a SafeKit <span class="notranslate farm-term" translate="no">Farm</span> Cluster? {#what-is-rpo-safekit-farm}

The **RPO (Recovery Point Objective)** for a **SafeKit <span class="notranslate farm-term" translate="no">Farm</span> Cluster** is generally considered **Not Applicable (N/A)**. This is because a <span class="notranslate farm-term" translate="no">farm</span> cluster is specifically designed for **stateless applications** where data is not stored locally on the nodes. 

Since a <span class="notranslate farm-term" translate="no">farm</span> cluster focuses on **network load balancing** rather than data synchronization, there is no data replication between the nodes within the cluster itself. In a typical **Business Continuity Plan** involving a <span class="notranslate farm-term" translate="no">farm</span> architecture: 

  * **Stateless Operations:** All nodes in the <span class="notranslate farm-term" translate="no">farm</span> are identical and do not hold persistent data; therefore, there is no "data loss" to measure during a node failure. 
  * **External Data Storage:** If the application requires data persistence, it is usually handled by a separate **SafeKit Mirror Cluster** in the backend. The RPO is then zero. 


### What is the RTO of a SafeKit <span class="notranslate farm-term" translate="no">Farm</span> Cluster? {#rto-example-safekit-farm-cluster}

In a <span class="notranslate farm-term" translate="no">farm</span> architecture, the **RTO is reduced to just a few seconds** because all nodes are typically active simultaneously. The recovery time is determined by the speed at which the cluster reconfigures its traffic distribution:

  * **Hardware Failure:** The RTO is equal to the _failure detection timeout_ across monitoring channels (default is a few seconds). Once the heartbeat loss is detected, the **virtual IP load-balancing filters** are automatically reconfigured to redirect traffic to the remaining healthy nodes.
  * **Software Failure or Planned Restart:** The RTO is calculated as the _application stop time_ plus the _application restart time_ on that specific node, during which the other nodes in the <span class="notranslate farm-term" translate="no">farm</span> continue to handle all incoming traffic.


This "Active-Active" mechanism ensures that for stateless services, the **Business Continuity** impact is nearly imperceptible to the end-user, as there is no need to initialize the service on a new standby node.

## Comparison tables: RTO vs RPO {#rpo-vs-rto-comparison}

**Semantic Definition: RTO vs. RPO**

Indicator | Acronym | Definition | Focus Area  
---|---|---|---  
Recovery Time Objective | RTO | The target duration of time to restore a business process after failure. | Availability / Downtime  
Recovery Point Objective | RPO | The maximum age of files that must be recovered from backup for operations to resume. | Data Loss / Integrity  
  
**High Availability (HA) vs. Standard Backup**

Feature | Backup Solutions | High Availability (SafeKit)  
---|---|---  
Recovery Automation | Manual Intervention | Automatic Failover  
Target RTO | Hours to Days | Seconds to ~1 Minute  
Target RPO | > 0 (Last backup point) | 0 (Synchronous replication)  
  
**RTO and RPO Benchmarks for SafeKit Clusters**

Architecture | Use Case | RTO (Availability) | RPO (Data Loss)  
---|---|---|---  
Mirror Cluster | Real-time replication | ~1 min (Heartbeat + Restart) | 0 (No Data Loss)  
<span class="notranslate farm-term" translate="no">Farm</span> Cluster | Network Load Balancing | A few seconds | N/A (Stateless)  
  
## High Availability in Action: Real-Time Demos of Zero Data Loss and Near-Zero Downtime {#safekit-rpo-rto-video-demos}

### Video: Achieving an RPO of Zero and a Low RTO in a SafeKit Mirror Cluster (8:48) {#demo-mirror-cluster-rpo-rto}

See how SafeKit handles a critical failure. This video demonstrates **synchronous replication** ensuring no data is lost (RPO 0) in a SQL database and the **automatic restart** of services on the secondary node (Low RTO).


#### Chapters {#chapters}

  1. 🎬 [2 nodes with SQL Server](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=0s>) (0:32)
  2. 🎬 [Configure the cluster and the mirror.safe module](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=32s>) (3:58)
  3. 🎬 [Start and test SQL replication, migration, failover on crash](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=270s>) (4:17)

[Free trial here](</quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/>)

### Video: Achieving a Near-Zero RTO in a SafeKit <span class="notranslate farm-term" translate="no">Farm</span> Cluster (5:04) {#demo-farm-cluster-rpo-rto}

Watch how SafeKit manages a web <span class="notranslate farm-term" translate="no">farm</span> running Apache to provide both performance scaling and instantaneous failover.

#### Chapters {#chapters-1}

  1. 🎬 [2 nodes with Apache](<https://www.youtube.com/watch?v=XSMV_eM-jgk&t=0s>) (0:12)
  2. 🎬 [Configure the cluster and the farm.safe module](<https://www.youtube.com/watch?v=XSMV_eM-jgk&t=12s>) (2:21)
  3. 🎬 [Start and test network load balancing, failover on crash](<https://www.youtube.com/watch?v=XSMV_eM-jgk&t=153s>) (2:31)

[Free trial here](</quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-network-load-balancing-and-failover/>)

## FAQ: Optimizing RPO and RTO for Business Continuity {#faq-rpo-rto}

### Can RPO and RTO be zero? {#can-rpo-rto-be-zero}

**Yes.** Achieving a **zero RPO** means no data loss, which is possible through synchronous data mirroring. A **near-zero RTO** is achieved through automated failover software like SafeKit, which detects failures and restarts applications on a secondary node within seconds or minutes.

### Which is more important: RPO or RTO? {#importance-rpo-vs-rto}

Neither is inherently more important; they serve different roles. **RPO (Recovery Point Objective)** focuses on data loss—how much data you can afford to lose. **RTO (Recovery Time Objective)** focuses on downtime—how quickly you must be back online. For mission-critical applications, both must be minimized.

### How do RPO and RTO differ between application-level HA and VM-level HA with SafeKit? {#safekit-application-vs-vm-level}

While both ensure an **RPO of 0** via synchronous replication, they differ in recovery time:

  * **Application Level:** Faster RTO (approx. 1 min) because only application services restart on an already running OS. It also detects specific software/process crashes.
  * **VM Level:** Higher RTO because the entire Virtual Machine must reboot on the secondary host. While application-agnostic, it lacks granular monitoring of the application processes themselves.


### What is the difference between HA and backup solutions in terms of RTO? {#ha-vs-backup-rto}

High Availability (HA) typically offers a much lower RTO (seconds to minutes) because it handles local failures automatically. Disaster Recovery (DR) with backup solutions usually has a higher RTO (hours to days) because it involves recovering data and services at a geographically distant site after a major catastrophe.

### How do I achieve the best RPO and RTO between remote sites? {#rpo-rto-between-remote-sites}

Achieving a **zero RPO** and **near-zero RTO** across remote sites requires a combination of **synchronous replication** and an **Extended LAN (Stretched VLAN)**:

  * **Extended LAN / Stretched VLAN:** By stretching the same subnet (Layer 2) across two data centers, you can move an application from Site A to Site B without changing its IP address, avoiding complex DNS updates.
  * **The SafeKit Solution:** SafeKit leverages this by providing a **software-defined Virtual IP (VIP)** that floats between sites. It instantly reroutes traffic to the secondary site using Gratuitous ARP (GARP).


This delivers an **RPO = 0** (real-time mirroring) and a **minimal RTO** (failover in approx. 1 minute) without human intervention.

### Why is combining High Availability and Backup essential for optimizing RPO and RTO? {#combining-ha-and-backup-for-rpo-rto}

Combining High Availability (HA) with a backup solution is the only way to achieve a recovery strategy that offers the best of both worlds. While they are often discussed together, they solve different parts of the RPO/RTO equation:

  * **High Availability (via SafeKit):** Delivers a near-zero RTO and a zero RPO during hardware or software failures. By using real-time synchronous replication, the secondary server is always up-to-date. If the primary fails, the service restarts on the secondary immediately with no data loss.
  * **Backup Solutions:** Backups protect against data integrity issues (like ransomware or accidental deletion). Because HA replicates changes instantly, it will "faithfully" replicate a virus or a deleted database record to the standby server. A backup allows you to "go back in time" to a point before the corruption occurred.
  * **The Hybrid Approach:** For maximum resilience, organizations use a **3-node hybrid architecture**. This includes a 2-node local cluster with synchronous replication for immediate HA, and a third remote copy (asynchronous) for Disaster Recovery. This layered defense ensures that you have a "live" copy for instant recovery and a "historical" copy for data safety.



{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}