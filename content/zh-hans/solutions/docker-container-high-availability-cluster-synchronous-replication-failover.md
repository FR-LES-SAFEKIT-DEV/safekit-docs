---
title: "零数据丢失的 Docker 高可用性"
canonical: "https://safekit.eviden.com/zh-hans/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/"
description: "使用 SafeKit 实现 Docker 高可用性：Kubernetes 的简单替代方案，在 2 台服务器上提供同步复制、故障转移和双活。"
category: "solutions"
lang: "zh-hans"
topics: "无需 SAN 的 SafeKit mirror 集群如何与 Docker 配合工作, 适用于 Docker 的 SafeKit mirror 集群如何工作？, SafeKit 高可用性的限制, 比较：SafeKit 与容器编排器（Kubernetes/Docker Swarm/Nomad）, 比较：无需 SAN 的 SafeKit 集群与传统 Docker HA, 比较：SafeKit 与开源 Linux HA（Pacemaker/Corosync/DRBD）, Docker 高可用性总结, 常见问题：SafeKit 如何实现 Docker 的高可用性？"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-docker, safekit-mirror-cluster, safekit-ha-limitations, safekit-vs-container-orchestrators, safekit-docker-comparison, safekit-vs-linux-ha-stack, docker-ha-summary-quick-installation-guide, how-safekit-implements-docker-ha"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "SafeKit 容器高可用性：容器在两台服务器之间实时复制，并自动进行故障转移"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Docker"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# 零数据丢失的 Docker 高可用性 {#docker-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

使用 SafeKit 实现 Docker 高可用性：Kubernetes 的简单替代方案，在 2 台服务器上提供同步复制、故障转移和双活。

</div>

![SafeKit 容器高可用性：容器在两台服务器之间实时复制，并自动进行故障转移](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit Docker 双活集群：容器 1 在服务器 1 上为主节点，容器 2 在服务器 2 上为主节点，各自实时复制到另一台服务器](/images/zh-hans/safekit-docker-active-active-720-720.svg "w:512")

**采用 SafeKit 无 SAN 架构的 Docker 容器高可用性。**

您可以在同一个双节点集群中运行多个容器。以不同名称多次部署 **mirror.safe** 模块，每个容器或容器组对应一个模块。每个模块都有自己的虚拟 IP 地址、复制目录和重启脚本。

每个模块实时复制其容器的数据，并独立进行故障转移。容器 1 可以在服务器 1 上运行，同时容器 2 在服务器 2 上运行：两台服务器都处于活动状态并分担负载。这就是**双活集群**。如果一台服务器发生故障，另一台服务器将运行所有容器。

使用 SafeKit Web 控制台，您可以将每个模块从一台服务器移动到另一台服务器，以平衡负载。请确保每台服务器在故障转移后都能单独运行所有容器。一个集群最多可以运行 32 个 mirror 模块。

对于只有两台服务器的站点，这是 **Kubernetes** 的一种简单替代方案。它有明确的限制：负载分担是静态的（由您决定每个容器在哪台服务器上运行），集群只有 2 个节点，并且没有容器的自动调度或自动扩缩容。作为回报，它的部署和运维要简单得多：无需管理控制平面、3 节点 etcd 仲裁、Ingress 或分布式存储层。如果您需要在两台服务器上运行 Kubernetes，请参阅[仅需两个节点的 Kubernetes K3s 高可用性](</zh-hans/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>)。

## 无需 SAN 的 SafeKit mirror 集群如何与 Docker 配合工作 {#how-the-sanless-safekit-mirror-cluster-works-with-docker}

SafeKit 是一款简单的容器高可用性解决方案。它专为认为 **Kubernetes** 对本地或边缘工作负载而言过于繁重或复杂的组织而设计。

**SafeKit** 在 Linux 上以单一软件提供**适用于 Docker 的双节点高可用性集群**。它取代了需要您自行搭建的复杂 Linux HA 堆栈：用于节点成员管理的 **Corosync**、用于资源管理的 **Pacemaker** 以及用于块级复制的 **DRBD**。

SafeKit 使用实时同步复制和**自动切换的虚拟 IP 地址**。其结果是一个**无需 SAN 的集群**：不需要昂贵的共享存储。客户端透明地重新连接，故障转移快速且自动，并且**不会丢失数据（RPO=0）**。

  * ✅ **Kubernetes 替代方案**：为容器提供高可用性，无需 Kubernetes 的网络（Ingress、负载均衡器）和编排。
  * ✅ **简单的架构**：单一软件即可取代 Corosync、Pacemaker 和 DRBD。
  * ✅ **无需共享存储**：采用本地磁盘和字节级复制的无 SAN 架构。
  * ✅ **虚拟 IP（VIP）自动故障转移**：故障转移后，客户端透明地重新连接。
  * ✅ **同步复制**：两个节点之间不会丢失数据（RPO=0）。
  * ✅ **自动故障转移和回切**：应用程序在另一个节点上快速重启，无需手动脚本。



<a class="btn-quick-install" href="/zh-hans/quick-install/safekit-quick-installation-guide-with-docker/">⚡ Docker HA 快速安装指南 ></a>

{{%  insert-safekit-mirror-zh-hans app="Docker"  %}}

{{%  insert-safekit-usage-zh-hans  %}}
 

## 比较：SafeKit 与容器编排器（Kubernetes/Docker Swarm/Nomad） {#safekit-vs-container-orchestrators}

标准 | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
实现 HA 的最少节点数 | 2 | 3 个控制平面节点（etcd 仲裁） | 3 个管理节点（Raft 仲裁） | 3 台服务器（Raft 仲裁）  
持久数据复制 | 内置：同步复制 | 独立存储层：SAN/NAS 或分布式存储（CSI） | 外部存储（卷插件或 CSI） | 外部存储（CSI 插件）  
负载分担 | 静态：由您选择每个容器的服务器 | 自动调度和扩缩容 | 自动调度复制服务 | 自动调度  
部署和运维 | 简单：一个产品和一个 Web 控制台 | 复杂：需要管理控制平面、网络和存储 | 比 Kubernetes 更简单 | 比 Kubernetes 更简单  

Kubernetes 是 The Linux Foundation 的注册商标。Docker 和 Docker Swarm 是 Docker, Inc. 的商标。HashiCorp 和 Nomad 是 HashiCorp, Inc. 的商标。DRBD 是 LINBIT 的注册商标。

## 比较：无需 SAN 的 SafeKit 集群与传统 Docker HA {#safekit-docker-comparison}

功能 | 传统 HA（Kubernetes / 共享存储） | SafeKit（无 SAN 的 mirror）  
---|---|---  
存储架构 | 需要昂贵的 **SAN 或 NAS**（共享磁盘） | 无共享：仅使用本地磁盘  
复制类型 | 通常为块级（配置复杂） | 字节级文件复制（透明）  
数据一致性 | 取决于外部存储的可靠性 | 同步复制（RPO=0）  
网络设置 | 复杂（负载均衡器、Ingress 等） | 虚拟 IP（VIP）自动故障转移  
所需技能 | 专家（Kubernetes 和集群专家） | 简单：无需特殊技能  
回切 | 手动或复杂的重新同步 | 自动重新同步已修改的数据  
  
## 比较：SafeKit 与开源 Linux HA（Pacemaker/Corosync/DRBD） {#safekit-vs-linux-ha-stack}

功能 | Linux HA 堆栈（Pacemaker + Corosync + DRBD） | SafeKit（无 SAN 的 mirror）  
---|---|---  
架构 | 模块化：需要管理 3 个或更多独立工具和内核模块。 | 一体化：单一软件实现复制和故障转移。  
复制级别 | 块级（DRBD）：复制整个分区或磁盘卷。 | 字节级（SafeKit）：仅复制文件中已修改的数据。  
配置 | 复杂：需要命令行专业知识来编写顺序约束（虚拟 IP、挂载）、恢复脚本以及仲裁/隔离规则。 | 简单：Web 控制台和即用型应用程序模块。  
隔离（STONITH） | 为防止数据损坏而必需：STONITH（Shoot The Other Node In The Head）通过隔离设备关闭或重启故障服务器，例如服务器管理板（IPMI/iDRAC/iLO）、配合 SBD 的看门狗或云 API。 | 基于软件：[无需额外硬件即可解决脑裂。](</zh-hans/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
回切 | 手动且技术性强：重新同步期间存在数据不一致或脑裂的风险。 | 自动且透明：后台重新同步和安全回切。  
维护 | 更新每个组件和排除故障需要专业技能。 | 系统管理员可通过 Web 控制台轻松维护。  
  
## Docker 高可用性总结 {#docker-ha-summary-quick-installation-guide}

**SafeKit** 提供简单的**适用于 Docker 的双节点 HA 集群**。它是面向关键工作负载的轻量级 **Kubernetes 替代方案**。它取代了复杂的 **Corosync、Pacemaker 和 DRBD** 堆栈，并且不需要昂贵的 **SAN/NAS** 共享存储。

借助**实时同步复制**和**虚拟 IP（VIP）自动故障转移**，SafeKit 确保<strong>零数据丢失（RPO=0）</strong>和透明的应用程序恢复。对于需要以较少配置和管理工作实现**无需 SAN 的高可用性**的组织，它是理想的解决方案。

## 常见问题：SafeKit 如何实现 Docker 的高可用性？ {#how-safekit-implements-docker-ha}

### 如何在两台服务器上实现 Docker 的高可用性？ {#how-can-i-achieve-high-availability-for-docker-on-two-servers}

**SafeKit** 在两台冗余服务器之间提供高可用性，无需共享磁盘。您只需配置包含容器持久数据的目录的**实时复制**。如果一台服务器发生故障，SafeKit 会自动执行故障转移，并在几秒钟内于另一台服务器上重启容器。

### Docker 容器的自动网络故障转移如何工作？ {#how-does-automatic-network-failover-work-for-docker-containers}

SafeKit 使用**自动切换的虚拟 IP（VIP）地址**。客户端连接到这一个地址。如果主服务器发生故障，SafeKit 会通过<strong>免费 ARP（Gratuitous ARP）</strong>将虚拟 IP 移到另一台服务器。然后，客户端透明地重新连接到同一 IP 地址，即应用程序已重启的服务器。

### 什么是适用于 Docker 的“无 SAN”集群？ {#what-is-a-sanless-cluster-for-docker}

**无 SAN 集群**无需昂贵的存储区域网络（SAN）或网络附加存储（NAS）即可提供高可用性。**SafeKit** 使用**同步复制**在两台服务器的本地磁盘之间复制数据。共享存储不再是单点故障，**恢复点目标（RPO）为零**：故障转移期间不会丢失任何数据。

### 没有 Kubernetes 技能可以搭建 Docker 集群吗？ {#is-it-possible-to-set-up-a-docker-cluster-without-kubernetes-skills}

可以。本文介绍如何在没有集群技能、也不使用 Kubernetes 的情况下[快速搭建 Docker 集群](</zh-hans/quick-install/safekit-quick-installation-guide-with-docker/>)。SafeKit 的**重启脚本**会自动启动和停止容器。与 Kubernetes 相比，该解决方案的部署和维护要简单得多。

### SafeKit 复制与 DRBD 等块级解决方案有何不同？ {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-docker}

大多数无 SAN 解决方案（如 DRBD）使用**块级复制**。**SafeKit** 使用**文件级复制**。这对应用程序是透明的：您无需将数据迁移到新的复制磁盘卷。只需配置要复制的现有应用程序文件夹即可，即使它们位于**系统盘**上。高可用性在应用程序已安装的位置实现，无需重新配置磁盘，也无需修改应用程序。

### SafeKit 能否为其他应用程序提供高可用性？ {#can-safekit-provide-high-availability-for-applications-beyond-docker}

可以。**SafeKit** 是适用于 **Windows 和 Linux** 的通用高可用性软件。它可为任何目录、服务或数据库提供**实时复制和自动故障转移**。它支持多种技术：**Hyper-V 和 KVM 虚拟机**、**Docker**、**K3s** 以及**云应用程序**。SafeKit 无需专用硬件，即可在任何 IT 环境中保护关键工作负载。

### 我可以在双活集群中运行多个 Docker 容器吗？ {#can-i-run-several-docker-containers-in-an-active-active-cluster}

可以。为每个容器以不同名称部署一个 **mirror.safe** 模块。每个模块使用自己的虚拟 IP 地址，独立复制并重启其容器。部分容器在服务器 1 上运行，其他容器在服务器 2 上运行，因此两台服务器都处于活动状态。使用 SafeKit 控制台，您可以将每个容器从一台服务器移动到另一台服务器，以平衡负载。


{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}
