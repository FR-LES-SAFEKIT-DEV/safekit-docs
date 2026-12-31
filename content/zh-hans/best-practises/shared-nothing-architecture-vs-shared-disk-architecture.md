---
title: "无共享与共享磁盘架构对比"
canonical: "https://safekit.eviden.com/zh-hans/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/"
aliases:
  - "/high-availability-software-for-application-clustering/shared-nothing-architecture-vs-shared-disk-architecture/"
  - "/shared-nothing-architecture-vs-shared-disk-architecture/"
description: "无共享与共享磁盘集群：SafeKit 与 Windows 故障转移集群、Pacemaker、Veritas InfoScale 和 NEC EXPRESSCLUSTER 的比较。"
category: "best-practises"
lang: "zh-hans"
topics: "无共享架构与共享磁盘架构在高可用性集群中的比较, 无共享架构与共享磁盘架构：优缺点, 常见问题：无共享集群与共享磁盘集群"
hashpart: "shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters, shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons, faq-shared-nothing-vs-shared-disk-cluster"
translation: "translate_md 2026-11-20.7 | glossaire 2026-11-20.14 | Translation LLM | 54 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.jpg"
display_image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp"
image_alt: "复制本地磁盘的无共享架构，与使用单个磁盘阵列的共享磁盘架构比较"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "SafeKit 能否取代 Windows Server Failover Clustering 或 Pacemaker 等共享磁盘故障转移集群？", "answer": "**可以，适用于在两台服务器上运行且数据可以复制的应用程序**。Windows Server Failover Clustering、Pacemaker 和 Veritas InfoScale 通常依赖共享磁盘阵列 (SAN) 或单独的磁盘复制产品来存放应用程序数据。SafeKit 在两台标准服务器的本地磁盘之间实时复制应用程序目录，并将故障转移、虚拟 IP 地址和应用程序监控集成在一个产品中，无需 SAN，也无需仲裁磁盘。如果已经部署了 SAN，并且 IT 团队管理着非常大的数据库，共享磁盘集群仍然是合适的选择。"}]
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "SIOS DataKeeper Cluster Edition", "maker": "SIOS Technology"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Red Hat Enterprise Linux High Availability", "maker": "Red Hat"}, {"name": "SUSE Linux Enterprise High Availability", "maker": "SUSE"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Veritas InfoScale", "maker": "Arctera"}, {"name": "NEC EXPRESSCLUSTER X", "maker": "NEC"}, {"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "Dell PowerEdge", "maker": "Dell", "type": "Product"}]
---

# 无共享与共享磁盘架构对比 {#shared-nothing-vs-shared-disk-architecture}

<div class="hero">

<div class="hero-copy">

高可用性的无共享架构与共享磁盘架构对比：SafeKit 如何在服务器间复制数据，省去 SAN 成本并简化故障转移。

</div>

![复制本地磁盘的无共享架构，与使用单个磁盘阵列的共享磁盘架构比较](/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp)

</div>

![使用本地存储复制的SafeKit无共享架构与共享磁盘集群对比](/images/zh-hans/shared-nothing-vs-shared-disk-architecture.svg "w:728")

## 无共享架构与共享磁盘架构在高可用性集群中的比较 {#shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters}

### 概述 {#overview}

本文比较了两种高可用性集群架构：无共享架构和共享磁盘架构。它解释了它们的优缺点。它涵盖了硬件限制、对应用程序数据组织的影响、恢复时间和实施的简易性。


下表详细介绍了共享磁盘架构和 SafeKit 之间的区别。该软件集群产品实现了无共享架构。

### 什么是共享磁盘架构？ {#what-is-a-shared-disk-architecture}

共享磁盘架构基于两台共享磁盘的服务器。如果发生硬件或软件故障，应用程序会在另一台服务器上自动重启。Microsoft 故障转移集群是共享磁盘架构的一个示例。有关详细信息，请参阅[故障转移集群硬件要求](<https://learn.microsoft.com/en-us/windows-server/failover-clustering/clustering-requirements>)。

其他常见的共享磁盘故障转移集群包括 Red Hat Enterprise Linux High Availability 和 SUSE Linux Enterprise High Availability 等 Pacemaker 集群、Veritas InfoScale、NEC EXPRESSCLUSTER X，以及使用共享数据存储的 VMware vSphere HA。Dell 等服务器厂商也提供了 PowerEdge 集群配置文档，将其服务器和共享存储阵列与 Microsoft 故障转移集群结合使用。有关整个虚拟机的高可用性，请参阅[虚拟机 HA 与应用程序 HA](</zh-hans/best-practises/vm-ha-vs-application-ha/>)。

这些产品大多还提供无需共享存储的磁盘复制选项：

产品 | 共享磁盘配置 | 磁盘复制选项
---|---|---
Windows Server Failover Clustering | SAN 或 Cluster Shared Volumes | Storage Replica、Storage Spaces Direct 或 SIOS DataKeeper Cluster Edition
Pacemaker | 共享 LVM 卷或 GFS2 | DRBD
Veritas InfoScale | 共享磁盘组 | Veritas InfoScale Volume Replicator
NEC EXPRESSCLUSTER X | 共享磁盘上的磁盘资源 | 镜像磁盘资源，或将共享磁盘镜像到另一站点的混合磁盘资源

这些选项在块级复制数据。它们与 SafeKit 字节级文件复制的区别，请参阅[字节级文件复制与块级磁盘复制](</zh-hans/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>)。

此架构通常具有硬件限制：服务器内部有特定的外部共享存储、特定的卡，以及服务器和共享存储之间的特定交换机。

共享磁盘架构对应用程序数据的组织有很大影响。所有应用程序数据都必须位于共享磁盘上，以便在故障转移后重新启动应用程序。

此外，在故障转移时，通常会在共享磁盘上运行文件系统恢复过程。这会增加恢复时间目标 (RTO)。

最后，该解决方案不易配置。配置特定硬件需要硬件技能。将应用程序数据放置在共享磁盘上还需要应用程序技能。

### 什么是无共享架构？ {#what-is-a-shared-nothing-architecture-}

无共享架构基于两台服务器，这两台服务器实时复制数据。如果发生硬件或软件故障，应用程序会在另一台服务器上自动重启。SafeKit 是无共享架构的一个例子。

数据复制有两种类型：字节级文件复制和块级磁盘复制。有关详细信息，请参阅[字节级文件复制与块级磁盘复制](</zh-hans/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>)。本文将重点介绍字节级文件复制，因为它比块级磁盘复制具有许多优势。

无共享架构没有硬件限制。服务器可以是物理的或虚拟的，具有任何类型的磁盘组织。实时文件复制在服务器之间的标准网络上运行。[同步复制](</zh-hans/best-practises/synchronous-replication-vs-asynchronous-replication/>)可确保零数据丢失。

此架构对应用程序数据组织没有影响。例如，即使应用程序数据位于系统磁盘上，实时文件复制也能正常工作。

发生故障转移时，恢复时间目标 (RTO) 将缩短至应用程序重启时间。应用程序将在辅助服务器的复制文件上重启。

最后，该解决方案的配置非常简单。您只需配置要复制的目录路径。

## 无共享架构与共享磁盘架构：优缺点 {#shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons}


{{%  insert-safekit-shared-nothing-vs-shared-disk-table-zh-hans  %}}

## 常见问题：无共享集群与共享磁盘集群 {#faq-shared-nothing-vs-shared-disk-cluster}

### SafeKit 能否取代 Windows Server Failover Clustering 或 Pacemaker 等共享磁盘故障转移集群？ {#can-safekit-replace-a-shared-disk-failover-cluster}

**可以，适用于在两台服务器上运行且数据可以复制的应用程序**。Windows Server Failover Clustering、Pacemaker 和 Veritas InfoScale 通常依赖共享磁盘阵列 (SAN) 或单独的磁盘复制产品来存放应用程序数据。SafeKit 在两台标准服务器的本地磁盘之间实时复制应用程序目录，并将故障转移、虚拟 IP 地址和应用程序监控集成在一个产品中，无需 SAN，也无需仲裁磁盘。如果已经部署了 SAN，并且 IT 团队管理着非常大的数据库，共享磁盘集群仍然是合适的选择。

Microsoft 和 Windows Server 是 Microsoft Corporation 的商标。Red Hat 是 Red Hat, Inc. 的商标。SUSE 是 SUSE LLC 的商标。Veritas 和 InfoScale 是其各自所有者的商标。VMware 和 vSphere 是 Broadcom Inc. 的商标。DRBD 是 LINBIT 的商标。EXPRESSCLUSTER 是 NEC Corporation 的商标。Dell 和 PowerEdge 是 Dell Inc. 的商标。SIOS DataKeeper 是 SIOS Technology Corp. 的商标。


{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}