---
title: "High availability vs fault tolerance: key differences"
canonical: "https://safekit.eviden.com/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
aliases:
  - "/high-availability-cluster-vs-fault-tolerant-system/"
  - "/products/high-availability-software-for-application-clustering/high-availability-cluster-vs-fault-tolerant-system/"
description: "How HA clusters and fault-tolerant servers differ on cost, recovery and software failures, with Stratus and vSphere FT."
category: "best-practises"
lang: "en"
topics: "What is the difference between high availability and fault tolerance?, Pros and cons of high availability and fault tolerance, FAQ: HA cluster vs. fault-tolerant system"
hashpart: "what-is-the-difference-between-high-availability-and-fault-tolerance, pros-and-cons-of-high-availability-and-fault-tolerance, faq-ha-cluster-vs-fault-tolerant-server"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "High availability cluster with failover between two servers versus a fault tolerant system running in lockstep"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Can a software HA cluster replace Stratus ftServer or VMware vSphere Fault Tolerance?", "answer": "**It depends on your main risk.** A fault-tolerant server such as Stratus ftServer, like VMware vSphere Fault Tolerance for a virtual machine, is designed to mask hardware or host failures without restarting the application (RTO = 0). Stratus ztC Edge and everRun let you choose, for each virtual machine, between a high availability mode, with a restart on the other node, and a fault-tolerant mode, without interruption. A software HA cluster such as SafeKit restarts the application on a second standard server in about one minute, with no data loss thanks to synchronous replication. It also covers software failures and lets you upgrade the servers one at a time."}]
schemaMentions: [{"name": "Stratus ftServer", "maker": "Stratus Technologies", "type": "Product"}, {"name": "VMware vSphere Fault Tolerance", "maker": "Broadcom"}, {"name": "Stratus ztC Edge", "maker": "Penguin Solutions", "type": "Product"}, {"name": "Stratus everRun", "maker": "Penguin Solutions", "type": "Product"}]
---

# High availability vs fault tolerance: key differences {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

HA cluster vs fault-tolerant system: compare costs, recovery and protection against software failures, and see how SafeKit works on standard servers.

</div>

![High availability cluster with failover between two servers versus a fault tolerant system running in lockstep](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

![SafeKit high availability cluster compared with a fault-tolerant system: application restart versus uninterrupted hardware failover](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

## What is the difference between high availability and fault tolerance? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

### Overview {#overview}

This article explores the pros and cons of a high availability cluster versus a fault tolerant system by looking at hardware constraints, software failures, RTO and RPO.

The following comparative tables explain in detail the difference between a fault tolerant system and the SafeKit high availability software.

Examples of fault-tolerant systems include fault-tolerant servers such as Stratus ftServer, which run redundant hardware components in lockstep within a single system. Stratus ztC Edge, a two-node platform for edge and industrial sites, and Stratus everRun, its software counterpart for standard x86 servers, protect virtual machines either in high availability mode, where the VM restarts on the other node, or in fault-tolerant mode, where the VM continues on the other node without interruption. VMware vSphere Fault Tolerance applies the same principle to a virtual machine: a secondary VM runs on another host and is kept continuously synchronized with the primary VM. SafeKit is a software high availability cluster that runs on two standard servers.

### What is high availability? {#what-is-high-availability}

A high availability cluster is based on two servers. The critical application is restarted in the event of hardware or software failures. There are 2 types of clusters: hardware clusters and software clusters.

Hardware clusters are based on shared disks resulting in dependencies between servers and their connections to shared disk arrays.

Software clusters like SafeKit are based on real-time data replication and are hardware-agnostic: they can be deployed on physical or virtual servers or in the cloud.

### What is fault tolerance? {#what-is-fault-tolerance}

A fault tolerant system relies on either specialized hardware or specialized hypervisor to detect a hardware failure and instantly switch to a redundant hardware component without application restart.

Fault-tolerant systems only deal with hardware failures and not software failures, by far the most common reason for system downtime.

## Pros and cons of high availability and fault tolerance {#pros-and-cons-of-high-availability-and-fault-tolerance}

When protecting critical applications against failures, two main approaches exist: **software clustering** and **fault-tolerant systems**. Each approach offers different trade-offs in terms of cost, flexibility, recovery time, and hardware requirements. Understanding these differences helps choose the right solution for your specific needs.

**Comparison of software clustering and fault-tolerant systems**

Criteria | Software high availability cluster | Fault-tolerant system  
---|---|---  
Product | [SafeKit on Windows and Linux](</>) | Fault tolerant products  
Hardware / hypervisor | No dedicated server, no dedicated hypervisor. Works with the standard and free hypervisor of Windows, Hyper-V, included in the Windows kernel for servers and PCs. Works with the standard and free hypervisor KVM (Kernel-based Virtual Machine) integrated in the mainline Linux kernel. Each [server can be the failover server of the other one for multiple applications](</architectures/active-active-cluster-real-time-replication/>). | Dedicated hardware or dedicated hypervisor. The secondary server is dedicated to the execution of the same application synchronized at the instruction level.  
Software failure | Supported: the application is restarted on the other server, in another OS environment. | Not supported: the same software exception occurs on both servers at the same time, on the same OS.  
Smooth upgrade/fix of application and OS | Yes — Smooth upgrade/fix of application and OS possible server by server. N and N+1 versions can coexist. | No — Same application and OS image on both servers.  
RTO/RPO | With SafeKit, the recovery time is about 1 minute: it is the time to detect the failure and to restart the application. See [RTO](</best-practises/what-is-rpo-and-rto-with-examples/>). With SafeKit, there is no data loss because the replication is synchronous. See [RPO](</best-practises/what-is-rpo-and-rto-with-examples/>). | The recovery time (RTO) of a fault tolerant system is zero. The application is not restarted in case of failure and continues its execution on the secondary server. The data loss (RPO) is also zero.  
Flexibility | Can run on any type of server with standard Windows and Linux OS | Depends on specific hardware or on specific hypervisors  
Suited for | [Software editors which want to add a simple high availability option to their application](</use-cases/application-clustering-software/>) | Environment where hardware failure is the main concern  
  
**In summary** , software high availability with SafeKit provides a cost-effective, flexible solution that runs on standard hardware and supports rolling upgrades, with near-zero downtime (RTO ~1 minute) and zero data loss. Fault-tolerant systems offer instant failover (RTO = 0) but require dedicated hardware and lack flexibility for independent software updates.

## FAQ: HA cluster vs. fault-tolerant system {#faq-ha-cluster-vs-fault-tolerant-server}

### Can a software HA cluster replace Stratus ftServer or VMware vSphere Fault Tolerance? {#can-a-software-ha-cluster-replace-a-fault-tolerant-server}

**It depends on your main risk.** A fault-tolerant server such as Stratus ftServer, like VMware vSphere Fault Tolerance for a virtual machine, is designed to mask hardware or host failures without restarting the application (RTO = 0). Stratus ztC Edge and everRun let you choose, for each virtual machine, between a high availability mode, with a restart on the other node, and a fault-tolerant mode, without interruption. A software HA cluster such as SafeKit restarts the application on a second standard server in about one minute, with no data loss thanks to synchronous replication. It also covers software failures and lets you upgrade the servers one at a time.

Stratus, ftServer, ztC Edge and everRun are trademarks of their respective owners. VMware and vSphere are trademarks of Broadcom Inc.


{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}