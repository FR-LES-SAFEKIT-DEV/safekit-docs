---
title: "零数据丢失的 Podman 高可用性"
canonical: "https://safekit.eviden.com/zh-hans/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "使用 SafeKit 实现 Podman 高可用性：在两台 Linux 服务器之间同步复制容器数据并自动故障转移，无需 SAN。"
category: "solutions"
lang: "zh-hans"
topics: "无需 SAN 的 SafeKit mirror 集群如何与 Podman 配合工作, 适用于 Podman 的 SafeKit mirror 集群如何工作？, SafeKit 高可用性的限制, 比较：无需 SAN 的 SafeKit 集群与传统 Podman HA, 比较：SafeKit 与开源 Linux HA（Pacemaker/Corosync/DRBD）, Podman 高可用性总结, 常见问题：SafeKit 如何实现 Podman 的高可用性？"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-podman, safekit-mirror-cluster, safekit-ha-limitations, safekit-podman-comparison, safekit-vs-linux-ha-stack, podman-ha-summary-quick-installation-guide, how-safekit-implements-podman-ha"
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
schemaApplications: ["Podman"]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# 零数据丢失的 Podman 高可用性 {#podman-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

使用 SafeKit 实现 Podman 高可用性：在两台 Linux 服务器之间同步复制容器数据并自动故障转移，无需 SAN。

</div>

![SafeKit 容器高可用性：容器在两台服务器之间实时复制，并自动进行故障转移](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![适用于 Podman 的 SafeKit 高可用性集群架构：虚拟 IP、自动故障转移、自动回切和实时复制](/images/zh-hans/safekit-podman-5-1024.svg "w:512")

**采用 SafeKit 无 SAN 架构的 Podman 容器高可用性。**

## 无需 SAN 的 SafeKit mirror 集群如何与 Podman 配合工作 {#how-the-sanless-safekit-mirror-cluster-works-with-podman}

SafeKit 是一款简单的容器高可用性解决方案。它专为认为 **Kubernetes** 对本地或边缘工作负载而言过于繁重或复杂的组织而设计。

**SafeKit** 在 Linux 上以单一软件提供**适用于 Podman 的双节点高可用性集群**。它取代了需要您自行搭建的复杂 Linux HA 堆栈：用于节点成员管理的 **Corosync**、用于资源管理的 **Pacemaker** 以及用于块级复制的 **DRBD**。

SafeKit 使用实时同步复制和**自动切换的虚拟 IP 地址**。其结果是一个**无需 SAN 的集群**：不需要昂贵的共享存储。客户端透明地重新连接，故障转移快速且自动，并且**不会丢失数据（RPO=0）**。

  * ✅ **Kubernetes 替代方案**：为容器提供高可用性，无需 Kubernetes 的网络（Ingress、负载均衡器）和编排。
  * ✅ **简单的架构**：单一软件即可取代 Corosync、Pacemaker 和 DRBD。
  * ✅ **无需共享存储**：采用本地磁盘和字节级复制的无 SAN 架构。
  * ✅ **虚拟 IP（VIP）自动故障转移**：故障转移后，客户端透明地重新连接。
  * ✅ **同步复制**：两个节点之间不会丢失数据（RPO=0）。
  * ✅ **自动故障转移和回切**：应用程序在另一个节点上快速重启，无需手动脚本。



<a class="btn-quick-install" href="/zh-hans/quick-install/safekit-quick-installation-guide-with-podman/">⚡ Podman HA 快速安装指南 ></a>

{{%  insert-safekit-mirror-zh-hans app="Podman"  %}}

{{%  insert-safekit-usage-zh-hans  %}}
 

## 比较：无需 SAN 的 SafeKit 集群与传统 Podman HA {#safekit-podman-comparison}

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
隔离（STONITH） | 为防止数据损坏而必需：STONITH（Shoot The Other Node In The Head）需要专用硬件（IPMI/iDRAC）来关闭或重启故障服务器。 | 基于软件：[无需额外硬件即可解决脑裂。](</zh-hans/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
回切 | 手动且技术性强：重新同步期间存在数据不一致或脑裂的风险。 | 自动且透明：后台重新同步和安全回切。  
维护 | 更新每个组件和排除故障需要专业技能。 | 系统管理员可通过 Web 控制台轻松维护。  
  
## Podman 高可用性总结 {#podman-ha-summary-quick-installation-guide}

**SafeKit** 提供简单的**适用于 Podman 的双节点 HA 集群**。它是面向关键工作负载的轻量级 **Kubernetes 替代方案**。它取代了复杂的 **Corosync、Pacemaker 和 DRBD** 堆栈，并且不需要昂贵的 **SAN/NAS** 共享存储。

借助**实时同步复制**和**虚拟 IP（VIP）自动故障转移**，SafeKit 确保<strong>零数据丢失（RPO=0）</strong>和透明的应用程序恢复。对于需要以较少配置和管理工作实现**无需 SAN 的高可用性**的组织，它是理想的解决方案。

## 常见问题：SafeKit 如何实现 Podman 的高可用性？ {#how-safekit-implements-podman-ha}

### 如何在两台服务器上实现 Podman 的高可用性？ {#how-can-i-achieve-high-availability-for-podman-on-two-servers}

**SafeKit** 在两台冗余服务器之间提供高可用性，无需共享磁盘。您只需配置包含容器持久数据的目录的**实时复制**。如果一台服务器发生故障，SafeKit 会自动执行故障转移，并在几秒钟内于另一台服务器上重启容器。

### Podman 容器的自动网络故障转移如何工作？ {#how-does-automatic-network-failover-work-for-podman-containers}

SafeKit 使用**自动切换的虚拟 IP（VIP）地址**。客户端连接到这一个地址。如果主服务器发生故障，SafeKit 会通过<strong>免费 ARP（Gratuitous ARP）</strong>将虚拟 IP 移到另一台服务器。然后，客户端透明地重新连接到同一 IP 地址，即应用程序已重启的服务器。

### 什么是适用于 Podman 的“无 SAN”集群？ {#what-is-a-sanless-cluster-for-podman}

**无 SAN 集群**无需昂贵的存储区域网络（SAN）或网络附加存储（NAS）即可提供高可用性。**SafeKit** 使用**同步复制**在两台服务器的本地磁盘之间复制数据。共享存储不再是单点故障，**恢复点目标（RPO）为零**：故障转移期间不会丢失任何数据。

### 没有 Kubernetes 技能可以搭建 Podman 集群吗？ {#is-it-possible-to-set-up-a-podman-cluster-without-kubernetes-skills}

可以。本文介绍如何在没有集群技能、也不使用 Kubernetes 的情况下[快速搭建 Podman 集群](</zh-hans/quick-install/safekit-quick-installation-guide-with-podman/>)。SafeKit 的**重启脚本**会自动启动和停止容器。与 Kubernetes 相比，该解决方案的部署和维护要简单得多。

### SafeKit 复制与 DRBD 等块级解决方案有何不同？ {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-podman}

大多数无 SAN 解决方案（如 DRBD）使用**块级复制**。**SafeKit** 使用**文件级复制**。这对应用程序是透明的：您无需将数据迁移到新的复制磁盘卷。只需配置要复制的现有应用程序文件夹即可，即使它们位于**系统盘**上。高可用性在应用程序已安装的位置实现，无需重新配置磁盘，也无需修改应用程序。

### SafeKit 能否为其他应用程序提供高可用性？ {#can-safekit-provide-high-availability-for-applications-beyond-podman}

可以。**SafeKit** 是适用于 **Windows 和 Linux** 的通用高可用性软件。它可为任何目录、服务或数据库提供**实时复制和自动故障转移**。它支持多种技术：**Hyper-V 和 KVM 虚拟机**、**Podman**、**K3s** 以及**云应用程序**。SafeKit 无需专用硬件，即可在任何 IT 环境中保护关键工作负载。


{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}
