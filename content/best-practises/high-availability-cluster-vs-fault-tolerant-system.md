---
title: "SafeKit vs. Stratus: HA cluster or fault-tolerant server?"
canonical: "https://safekit.eviden.com/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "SafeKit vs. Stratus ftServer, everRun and ztC: HA cluster or fault tolerance? Compare RTO, software failures, upgrades, sites and cost."
category: "best-practises"
lang: "en"
topics: "Quick answer: SafeKit vs. Stratus, Table of Contents, What is the difference between high availability and fault tolerance?, The Stratus fault-tolerant product line, Pros and cons: SafeKit vs. Stratus vs. VMware FT, When to choose Stratus and when to choose SafeKit, FAQ: SafeKit vs. Stratus and fault tolerance, Sources"
hashpart: "quick-answer-safekit-vs-stratus, table-of-contents, what-is-the-difference-between-high-availability-and-fault-tolerance, stratus-product-line, pros-and-cons-of-high-availability-and-fault-tolerance, when-to-choose-stratus-or-safekit, faq-safekit-vs-stratus, sources"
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
schemaFaq: [{"question": "Is SafeKit an alternative to Stratus everRun?", "answer": "**Yes, for applications that can restart.** Both run on two standard servers. everRun protects whole virtual machines on its own KVM-based host, with an HA level and a fault-tolerant (FT) level. SafeKit runs on your existing Windows or Linux servers, VMs or cloud instances and protects either the application or the VM, with real-time replication and automatic failover in about one minute."}, {"question": "Does fault tolerance protect against software failures?", "answer": "**Not against failures inside the protected system.** A fault-tolerant server or VM runs the operating system and the application as a single image. It masks hardware failures, but a crash or hang of the application or of the guest operating system occurs in that single image. SafeKit detects application failures with checkers and restarts the application, locally or on the other server, in a separate operating system."}, {"question": "What is the recovery time of SafeKit compared with Stratus?", "answer": "On a hardware failure, a fault-tolerant system has a recovery time (RTO) of zero: the application keeps running. SafeKit restarts the application on the other server in about one minute. Both lose no committed data (RPO = 0): SafeKit uses synchronous replication."}, {"question": "Can Stratus or SafeKit run across two sites?", "answer": "**Yes, both, within metro distances.** Stratus documents everRun SplitSite with a mandatory quorum service and a maximum round-trip latency of 10 ms for HA VMs and 2 ms for FT VMs. SafeKit runs its two nodes in two computer rooms or two sites on a low-latency LAN or stretched VLAN. Stratus ftServer and ztC Endurance are single systems located in one place."}, {"question": "Does SafeKit require specific hardware?", "answer": "**No.** SafeKit is software installed on standard physical servers, virtual machines or cloud instances running Windows or Linux, with no shared storage and no dedicated hypervisor."}]
---

# SafeKit vs. Stratus: HA cluster or fault-tolerant server? {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

SafeKit vs. Stratus ftServer, everRun and ztC: HA cluster or fault tolerance? Compare RTO, software failures, upgrades, sites and cost.

</div>

![High availability cluster with failover between two servers versus a fault tolerant system running in lockstep](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

## Quick answer: SafeKit vs. Stratus {#quick-answer-safekit-vs-stratus}

**Stratus** sells fault-tolerant platforms (ztC Endurance, ftServer, ztC Edge) and fault-tolerance software (everRun). They keep a server or a virtual machine running through hardware failures with **no restart (RTO = 0)**.

**SafeKit** is high availability software for Windows and Linux. It replicates data synchronously between two standard servers and **restarts the application on the other server in about one minute**, with no data loss (RPO = 0).

Choose a fault-tolerant system when no interruption at all is acceptable and the main risk is hardware. Choose SafeKit when you also need protection against **application and operating system failures**, **server-by-server upgrades**, **two computer rooms or sites**, and **standard hardware, VMs or cloud**.

{{%  insert-safekit-4-buttons-en  %}}

## Table of Contents {#table-of-contents}

  * [What is the difference between high availability and fault tolerance?](#what-is-the-difference-between-high-availability-and-fault-tolerance)
  * [The Stratus fault-tolerant product line](#stratus-product-line)
  * [Pros and cons: SafeKit vs. Stratus vs. VMware FT](#pros-and-cons-of-high-availability-and-fault-tolerance)
  * [When to choose Stratus and when to choose SafeKit](#when-to-choose-stratus-or-safekit)
  * [FAQ: SafeKit vs. Stratus and fault tolerance](#faq-safekit-vs-stratus)
  * [Sources](#sources)
  * [🔍 Explore SafeKit](#hub)

## What is the difference between high availability and fault tolerance? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

![SafeKit high availability cluster compared with a fault-tolerant system: application restart versus uninterrupted hardware failover](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

### What is high availability? {#what-is-high-availability}

A **high availability (HA) cluster** uses two servers. When a hardware or software failure occurs, the critical application is **restarted** on the other server. The short interruption is the time needed to detect the failure and restart the application.

There are two types of HA clusters:

  * **Hardware clusters** rely on shared disks, which creates dependencies between the servers and the shared disk array.
  * **Software clusters** such as SafeKit rely on **real-time data replication** and are hardware-agnostic: they run on physical servers, virtual machines or in the cloud.

### What is fault tolerance? {#what-is-fault-tolerance}

A **fault-tolerant (FT) system** duplicates the hardware, or the virtual machine, and keeps both copies synchronized. When a component fails, the redundant copy continues **without restarting** the operating system or the application.

Fault tolerance is implemented in three ways:

  * **Fault-tolerant hardware**: redundant components presented as a single server (Stratus ztC Endurance, Stratus ftServer).
  * **Fault-tolerance software on two servers**: a dedicated virtualization layer keeps a VM synchronized across two physical machines (Stratus everRun FT level).
  * **Hypervisor feature**: a secondary copy of a VM follows the primary VM on another host (VMware vSphere Fault Tolerance).

In all three cases, the operating system and the application run as **a single image**. Fault tolerance masks hardware failures, but a crash or hang of the application or of the guest operating system happens in that single image and is not masked.

## The Stratus fault-tolerant product line {#stratus-product-line}

Stratus products are now sold by Penguin Solutions. The current line-up, as described by the vendor:

Product | Type | Main characteristics (vendor documentation)  
---|---|---  
**Stratus ztC Endurance** | Fault-tolerant hardware | Four pairs of redundant, hot-swappable modules (compute, storage, I/O, power) acting as a single system. Supports Windows Server (with optional Hyper-V), Red Hat Enterprise Linux, Oracle Linux and VMware vSphere. Advertised at 99.99999% availability, subject to authorized parts, an active support contract and recommended updates.  
**Stratus ftServer** | Fault-tolerant hardware | Hardware-based fault tolerance with no single point of failure, advertised at more than 99.999% availability.  
**Stratus everRun** | Software on two standard servers | Protects virtual machines on a KVM-based host installed on two physical machines. Two levels per VM: **HA** (some faults require an automatic VM reboot, for applications that tolerate interruptions of a few minutes) and **FT** (no downtime on a hardware fault). SplitSite option for two sites.  
**Stratus ztC Edge** | Edge platform | Rugged edge computing platform with built-in virtualization and automated protection for OT sites.  
  
The closest product to SafeKit is **everRun**: both use two standard servers. The difference is the level of protection: everRun protects **virtual machines** on its own virtualization host, while SafeKit protects an **application or a VM** on your existing Windows or Linux servers, VMs or cloud instances.

## Pros and cons: SafeKit vs. Stratus vs. VMware FT {#pros-and-cons-of-high-availability-and-fault-tolerance}

**Comparison of SafeKit, Stratus fault-tolerant products and VMware vSphere Fault Tolerance**

Criteria | SafeKit (software HA cluster) | Stratus ztC Endurance / ftServer | Stratus everRun | VMware vSphere FT  
---|---|---|---|---  
Hardware | Any standard physical server, VM or cloud instance | Stratus fault-tolerant hardware | Two standard x86 servers with the everRun host | ESXi hosts with vMotion-compatible CPUs and a 10 Gbit logging network  
Operating systems | Windows and Linux | Windows Server, RHEL, Oracle Linux, VMware vSphere | Guest VMs on the everRun KVM-based host | Guest VMs on vSphere  
What is protected | The application (or a whole VM with Hyper-V or KVM) | The whole server | Whole VMs | Whole VMs  
Hardware failure | Application restarted on the other server | No interruption | FT level: no interruption. HA level: some faults need a VM reboot | No interruption  
Application or OS failure | Detected by checkers; application restarted locally or on the other server, in a separate OS | Covers hardware failures; an application or OS crash occurs in the single system image and needs a restart | FT level covers hardware failures; an application or guest OS crash occurs in the single VM image and needs a restart | Covers host failures; an application or guest OS crash occurs in the single VM image and needs a restart  
Recovery time (RTO) | About 1 minute | 0 on hardware failure | 0 (FT) or a VM reboot (HA) | 0 on host failure  
Data loss (RPO) | 0 (synchronous replication) | 0 | 0 | 0  
Upgrades of OS and application | Server by server; versions N and N+1 can coexist | Single image: an update that needs a restart interrupts the application | Single VM image | Single VM image  
Two rooms or two sites | Yes, on a low-latency LAN or stretched VLAN | Single chassis: redundant components in one system and one location | Yes with SplitSite: quorum required, ≤10 ms RTT (HA VMs), ≤2 ms RTT (FT VMs) | Metro Cluster Fault Tolerance option in vSphere 8 (see vendor documentation)  
Size limits | A few TB and fewer than about 1 million replicated files per mirror module; up to 32 mirror modules per cluster | Per platform model | Per everRun system | Up to 2 vCPUs per FT VM (vSphere Standard/Enterprise), up to 8 (Enterprise Plus, VVF)  
Cost model | Perpetual software licence per server, on servers you already have | Dedicated hardware and support contract | Software licence and support on two servers | Included in vSphere editions; requires vSphere licensing  
  
**In summary**, fault-tolerant systems give **zero interruption on hardware failures**. SafeKit gives **a one-minute restart** but also covers **software failures**, **rolling upgrades** and **two sites**, on **standard servers** with **no shared storage**.

## When to choose Stratus and when to choose SafeKit {#when-to-choose-stratus-or-safekit}

### When a fault-tolerant system is the better choice {#when-to-choose-fault-tolerance}

  * **No interruption is acceptable**, even one minute: for example a process that loses its state or its connections when restarted.
  * The application **cannot restart cleanly** or cannot be scripted for automatic restart.
  * You want **one box** on a remote or industrial site, with hot-swappable parts serviced by local staff.
  * **Hardware failure** is the main risk and the software is stable.

### When SafeKit is the better choice {#when-to-choose-safekit}

  * The application **restarts in a few seconds or minutes** and an RTO of about one minute is acceptable.
  * You need protection against **application and operating system failures**, the most common causes of downtime.
  * You want to **patch and upgrade server by server**, with no planned downtime of the whole system.
  * The two nodes must be in **two computer rooms or two sites**.
  * You want to use **standard servers, VMs or cloud instances**, Windows or Linux, without dedicated hardware or a dedicated hypervisor.
  * You are a **software vendor** who wants to add a simple [high availability option to your application](</use-cases/application-clustering-software/>).

For more on recovery objectives, see [RPO and RTO](</best-practises/what-is-rpo-and-rto-with-examples/>), [VM HA vs. application HA](</best-practises/vm-ha-vs-application-ha/>) and [Edge high availability](</use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/>).

## FAQ: SafeKit vs. Stratus and fault tolerance {#faq-safekit-vs-stratus}

### Is SafeKit an alternative to Stratus everRun? {#is-safekit-an-alternative-to-stratus-everrun}

**Yes, for applications that can restart.** Both run on two standard servers. everRun protects whole virtual machines on its own KVM-based host, with an HA level and a fault-tolerant (FT) level. SafeKit runs on your existing Windows or Linux servers, VMs or cloud instances and protects either the application or the VM, with real-time replication and automatic failover in about one minute.

### Does fault tolerance protect against software failures? {#does-fault-tolerance-protect-against-software-failures}

**Not against failures inside the protected system.** A fault-tolerant server or VM runs the operating system and the application as a single image. It masks hardware failures, but a crash or hang of the application or of the guest operating system occurs in that single image. SafeKit detects application failures with checkers and restarts the application, locally or on the other server, in a separate operating system.

### What is the recovery time of SafeKit compared with Stratus? {#recovery-time-safekit-vs-stratus}

On a hardware failure, a fault-tolerant system has a recovery time (RTO) of zero: the application keeps running. SafeKit restarts the application on the other server in about one minute. Both lose no committed data (RPO = 0): SafeKit uses synchronous replication.

### Can Stratus or SafeKit run across two sites? {#two-sites-stratus-safekit}

**Yes, both, within metro distances.** Stratus documents everRun SplitSite with a mandatory quorum service and a maximum round-trip latency of 10 ms for HA VMs and 2 ms for FT VMs. SafeKit runs its two nodes in two computer rooms or two sites on a low-latency LAN or stretched VLAN. Stratus ftServer and ztC Endurance are single systems located in one place.

### Does SafeKit require specific hardware? {#does-safekit-require-specific-hardware}

**No.** SafeKit is software installed on standard physical servers, virtual machines or cloud instances running Windows or Linux, with no shared storage and no dedicated hypervisor.

## Sources {#sources}

Information on third-party products comes from their vendors' public documentation, checked on 28 December 2026:

  * Penguin Solutions: [Fault-tolerant computing platforms (Stratus)](https://www.penguinsolutions.com/en-us/solutions/fault-tolerant-computing-platforms)
  * Penguin Solutions: [Stratus ztC Endurance](https://www.penguinsolutions.com/en-us/products/stratus-ztc-endurance)
  * Stratus everRun documentation: [Modes of operation](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/N_ModesOfOp.htm), [High availability operation](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/O_HA_Ops.htm), [Creating a SplitSite configuration](https://everrundoc.stratus.com/7.9.4.1/en-us/Content/Help/P02_Support/C03_SysRef/S05_ALSRConfig/N_ALSR.htm)
  * Broadcom: [vSphere Fault Tolerance requirements, limits and licensing](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-availability/providing-fault-tolerance-for-virtual-machines/fault-tolerance-requirements-limits-and-licensing.html)

Stratus, ftServer, everRun, SplitSite and ztC are trademarks of Penguin Solutions. VMware and vSphere are trademarks of Broadcom. All other trademarks are the property of their respective owners.


{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}
