---
title: "HA 集群与容错系统对比"
canonical: "https://safekit.eviden.com/zh-hans/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "HA 集群与容错系统：从成本、恢复和软件故障方面比较 SafeKit 与 Stratus ftServer 和 VMware vSphere FT。"
category: "best-practises"
lang: "zh-hans"
topics: "高可用性和容错性之间有什么区别？, 高可用性和容错性的优缺点, 常见问题：HA 集群与容错系统"
hashpart: "what-is-the-difference-between-high-availability-and-fault-tolerance, pros-and-cons-of-high-availability-and-fault-tolerance, faq-ha-cluster-vs-fault-tolerant-server"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.25 | Translation LLM | 54 expressions"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "两台服务器之间进行故障转移的高可用性集群，与锁步运行的容错系统比较"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "软件 HA 集群能否取代 Stratus ftServer 或 VMware vSphere Fault Tolerance？", "answer": "**取决于您的主要风险**。Stratus ftServer 等容错服务器以及面向虚拟机的 VMware vSphere Fault Tolerance 旨在屏蔽硬件或主机故障，而无需重新启动应用程序（RTO = 0）。Stratus ztC Edge 和 everRun 允许为每个虚拟机选择高可用性模式（在另一节点上重新启动）或容错模式（不中断）。SafeKit 等软件 HA 集群可在大约 1 分钟内在第二台标准服务器上重新启动应用程序，并且由于采用同步复制，不会丢失数据。它还能应对软件故障，并允许逐台升级服务器。"}]
schemaMentions: [{"name": "Stratus ftServer", "maker": "Stratus Technologies", "type": "Product"}, {"name": "VMware vSphere Fault Tolerance", "maker": "Broadcom"}, {"name": "Stratus ztC Edge", "maker": "Penguin Solutions", "type": "Product"}, {"name": "Stratus everRun", "maker": "Penguin Solutions", "type": "Product"}]
---

# HA 集群与容错系统对比 {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

HA 集群与容错系统对比：成本、恢复能力及软件故障防护，了解 SafeKit 如何在标准服务器上运行。

</div>

![两台服务器之间进行故障转移的高可用性集群，与锁步运行的容错系统比较](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

![SafeKit高可用集群与容错系统对比：应用程序重启与硬件故障时无中断切换](/images/zh-hans/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

## 高可用性和容错性之间有什么区别？ {#what-is-the-difference-between-high-availability-and-fault-tolerance}

### 概述 {#overview}

本文通过探讨硬件限制、软件故障、RTO 和 RPO，来分析高可用性集群与容错系统之间的优缺点。

以下比较表详细解释了容错系统和 SafeKit 高可用性软件之间的区别。

容错系统的例子包括 Stratus ftServer 等容错服务器，其冗余硬件组件在单一系统内以锁步（lockstep）方式运行。面向边缘和工业现场的双节点平台 Stratus ztC Edge，以及适用于标准 x86 服务器的软件版本 Stratus everRun，可以在高可用性模式（虚拟机在另一节点上重新启动）或容错模式（虚拟机在另一节点上不中断地继续运行）下保护虚拟机。VMware vSphere Fault Tolerance 将同样的原理应用于虚拟机：辅助虚拟机在另一台主机上运行，并与主虚拟机持续保持同步。SafeKit 是一款在两台标准服务器上运行的软件高可用性集群。

### 什么是高可用性？ {#what-is-high-availability}

高可用性集群基于两台服务器。在发生硬件或软件故障时，关键应用程序会重新启动。集群分为两种类型：硬件集群和软件集群。

硬件集群基于共享磁盘，导致服务器之间以及服务器与共享磁盘阵列之间的连接存在依赖关系。

像 SafeKit 这样的软件集群基于实时数据复制，并且与硬件无关：它们可以部署在物理服务器、虚拟服务器或云中。

### 什么是容错？ {#what-is-fault-tolerance}

容错系统依赖于专用硬件或专用虚拟机管理程序来检测硬件故障，并在不重新启动应用程序的情况下立即切换到冗余硬件组件。

容错系统只处理硬件故障，而不处理软件故障，而软件故障是迄今为止导致系统停机最常见的原因。

## 高可用性和容错性的优缺点 {#pros-and-cons-of-high-availability-and-fault-tolerance}

在保护关键应用程序免受故障影响时，主要有两种方法：**软件集群**和**容错系统**。每种方法在成本、灵活性、恢复时间和硬件要求方面都有不同的权衡。了解这些差异有助于为您的特定需求选择正确的解决方案。

**软件集群与容错系统比较**

标准 | 软件高可用性集群 | 容错系统  
---|---|---  
产品 | [SafeKit 在 Windows 和 Linux 上的应用](</zh-hans/>) | 容错产品  
硬件/虚拟机管理程序 | 无需专用服务器，也无需专用虚拟机管理程序。它可与 Windows 内核中包含的 Windows 标准免费虚拟机管理程序 Hyper-V 配合使用，适用于服务器和 PC。它还可与主线 Linux 内核中集成的标准免费虚拟机管理程序 KVM（基于内核的虚拟机）配合使用。每个[服务器都可以是多个应用程序的另一个服务器的故障转移服务器](</zh-hans/architectures/active-active-cluster-real-time-replication/>)。 | 专用硬件或专用虚拟机管理程序。辅助服务器专门用于执行在指令级别同步的同一应用程序。  
软件故障 | 支持：应用程序在另一台服务器上的另一个操作系统环境中重新启动。 | 不支持：同一软件异常同时发生在两台服务器上，且操作系统相同。  
平滑升级/修复应用程序和操作系统 | 是的——可以逐台服务器平滑升级/修复应用程序和操作系统。N 和 N+1 版本可以共存。 | 否 — 两台服务器上的应用程序和操作系统映像相同。  
RTO/RPO | 使用 SafeKit，恢复时间约为 1 分钟：这是检测故障和重新启动应用程序所需的时间。请参阅[RTO](</zh-hans/best-practises/what-is-rpo-and-rto-with-examples/>)。使用 SafeKit，由于复制是同步的，因此不会丢失数据。请参阅[RPO](</zh-hans/best-practises/what-is-rpo-and-rto-with-examples/>)。 | 容错系统的恢复时间 (RTO) 为零。发生故障时，应用程序不会重新启动，而是继续在辅助服务器上执行。数据丢失 (RPO) 也为零。  
灵活性 | 可在任何类型的服务器上运行，支持标准 Windows 和 Linux 操作系统 | 取决于具体的硬件或具体的虚拟机管理程序  
适用于 | [希望为其应用程序添加简单高可用性选项的软件厂商](</zh-hans/use-cases/application-clustering-software/>) | 硬件故障是主要顾虑的环境  
  
**总之**，SafeKit 软件高可用性提供了一种经济高效的灵活解决方案，可在标准硬件上运行并支持滚动升级，实现近乎零停机时间（RTO 约 1 分钟）和零数据丢失。容错系统提供即时故障转移（RTO = 0），但需要专用硬件，并且在独立软件更新方面缺乏灵活性。

## 常见问题：HA 集群与容错系统 {#faq-ha-cluster-vs-fault-tolerant-server}

### 软件 HA 集群能否取代 Stratus ftServer 或 VMware vSphere Fault Tolerance？ {#can-a-software-ha-cluster-replace-a-fault-tolerant-server}

**取决于您的主要风险**。Stratus ftServer 等容错服务器以及面向虚拟机的 VMware vSphere Fault Tolerance 旨在屏蔽硬件或主机故障，而无需重新启动应用程序（RTO = 0）。Stratus ztC Edge 和 everRun 允许为每个虚拟机选择高可用性模式（在另一节点上重新启动）或容错模式（不中断）。SafeKit 等软件 HA 集群可在大约 1 分钟内在第二台标准服务器上重新启动应用程序，并且由于采用同步复制，不会丢失数据。它还能应对软件故障，并允许逐台升级服务器。

Stratus、ftServer、ztC Edge 和 everRun 是其各自所有者的商标。VMware 和 vSphere 是 Broadcom Inc. 的商标。


{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}