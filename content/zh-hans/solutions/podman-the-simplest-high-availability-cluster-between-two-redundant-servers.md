---
title: "零数据丢失的 Podman 高可用性"
canonical: "https://safekit.eviden.com/zh-hans/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "使用 SafeKit 实现 Podman 高可用性：Kubernetes 的简单替代方案，在 2 台服务器上提供同步复制、故障转移和双活。"
category: "solutions"
lang: "zh-hans"
topics: "无需 SAN 的 SafeKit mirror 集群如何与 Podman 配合工作, SafeKit 在 Podman 部署中保护什么, 如何为 Podman 配置 mirror.safe 模块, 适用于 Podman 的 SafeKit mirror 集群如何工作？, 比较：SafeKit 与容器编排器（Kubernetes/Docker Swarm/Nomad）, 比较：无需 SAN 的 SafeKit 集群与传统 Podman HA, 比较：SafeKit 与开源 Linux HA（Pacemaker/Corosync/DRBD）, SafeKit 何时不适合 Podman, 常见问题：SafeKit 如何实现 Podman 的高可用性？, 相关页面"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-podman, what-safekit-protects-podman, podman-mirror-safe-configuration, safekit-mirror-cluster, safekit-vs-container-orchestrators, safekit-podman-comparison, safekit-vs-linux-ha-stack, safekit-ha-limitations, how-safekit-implements-podman-ha, related-pages"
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
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# 零数据丢失的 Podman 高可用性 {#podman-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

使用 SafeKit 实现 Podman 高可用性：Kubernetes 的简单替代方案，在 2 台服务器上提供同步复制、故障转移和双活。

</div>

![SafeKit 容器高可用性：容器在两台服务器之间实时复制，并自动进行故障转移](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit Podman 双活集群：容器 1 在服务器 1 上为主节点，容器 2 在服务器 2 上为主节点，各自实时复制到另一台服务器](/images/zh-hans/safekit-podman-active-active-720-720.svg "w:512")

**采用 SafeKit 无 SAN 架构的 Podman 容器高可用性。**

您可以在同一个双节点集群中运行多个容器。以不同名称多次部署 **mirror.safe** 模块，每个容器或容器组对应一个模块。每个模块都有自己的虚拟 IP 地址、复制目录和重启脚本。

每个模块实时复制其容器的数据，并独立进行故障转移。容器 1 可以在服务器 1 上运行，同时容器 2 在服务器 2 上运行：两台服务器都处于活动状态并分担负载。这就是**双活集群**。如果一台服务器发生故障，另一台服务器将运行所有容器。

使用 SafeKit Web 控制台，您可以将每个模块从一台服务器移动到另一台服务器，以平衡负载。请确保每台服务器在故障转移后都能单独运行所有容器。一个集群最多可以运行 32 个 mirror 模块。

对于只有两台服务器的站点，这是 **Kubernetes** 的一种简单替代方案。它有明确的限制：负载分担是静态的（由您决定每个容器在哪台服务器上运行），集群只有 2 个节点，并且没有容器的自动调度或自动扩缩容。作为回报，它的部署和运维要简单得多：无需管理控制平面、3 节点 etcd 仲裁、Ingress 或分布式存储层。如果您需要在两台服务器上运行 Kubernetes，请参阅[仅需两个节点的 Kubernetes K3s 高可用性](</zh-hans/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>)。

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

## SafeKit 在 Podman 部署中保护什么 {#what-safekit-protects-podman}

Podman 安装在两台服务器上。Podman 没有守护进程：每个容器都作为普通进程运行，因此没有需要故障转移的引擎服务。SafeKit 只复制容器的**持久数据**：

  * **Podman 卷**，对于由 root 运行的容器，位于 `/var/lib/containers/storage/volumes/<volume>/_data`；
  * 挂载到容器中的**主机文件夹**（绑定挂载）；
  * 可选：您的 **Quadlet 文件**、Compose 文件或配置文件（如果将它们保存在复制文件夹中）。

请勿复制整个容器存储（`/var/lib/containers/storage`）：其中保存的是每台服务器的镜像和状态。

容器**镜像**不会被复制。请在两台服务器上拉取相同标签的镜像，也可以从同一个镜像仓库拉取。在两台服务器上创建容器但不启动它们，例如使用 `podman create`。

客户端通过**虚拟 IP 地址**连接应用程序。故障转移后，客户端重新连接到另一台服务器上的同一地址。

## 如何为 Podman 配置 mirror.safe 模块 {#podman-mirror-safe-configuration}

Podman 使用 SafeKit 自带的通用 **mirror.safe** 模块。您只需在 SafeKit Web 控制台中设置几个值：

| 设置 | Podman 的值 |
|---|---|
| 虚拟 IP 地址 | 客户端使用的地址。在主机的所有地址上发布容器端口（默认的 `-p 8080:80`），使容器在虚拟 IP 地址上响应。 |
| 复制文件夹 | Podman 卷的 `_data` 文件夹（使用 `podman volume inspect <volume>` 获取路径）以及绑定挂载的主机文件夹。 |
| `start_prim` 脚本 | 启动容器，例如 `podman start <container>`、`podman pod start <pod>`，对于使用 Quadlet 定义的容器，则使用 `systemctl start <container>.service`。 |
| `stop_prim` 脚本 | 停止容器，例如 `podman stop <container>`、`podman pod stop <pod>` 或 `systemctl stop <container>.service`。 |
| 开机启动 | 容器不得在开机时启动：由 SafeKit 仅在主服务器上启动它们。使用 Quadlet 时，请勿将容器添加到开机启动目标中。 |
| SELinux | 如果 SELinux 阻止访问绑定挂载的文件夹，请使用 `--security-opt label=disable` 启动容器，或在两台服务器上使用 `:Z` 选项重新标记该文件夹。 |

SafeKit 在主服务器上运行 `start_prim`，并在故障转移或切换之前运行 `stop_prim`。您可以在这些脚本中放入任何命令，例如按指定顺序启动多个容器或 Pod。

**无根（rootless）容器**：用户的卷位于 `~/.local/share/containers/storage/volumes/`。复制这些文件夹，并在 `start_prim` 中以该用户身份启动容器，例如使用 `runuser -l <user> -c "podman start <container>"`。

### 保护容器中运行的应用程序 {#podman-application-checkers}

  * **每个应用程序一个模块**：将一个应用程序的容器或 Pod（例如 Web 服务器及其数据库）连同其卷放在同一个模块中。SafeKit 会一起启动、停止这些容器，并将它们一起故障转移。
  * **应用程序检测器**：在虚拟 IP 地址和应用程序端口上添加 TCP 检测器，或添加自定义检测器，即用于测试应用程序的脚本，例如通过 HTTP 请求或 SQL 查询进行测试，或使用 `podman ps` 检查容器是否正在运行。当检测器发现故障时，SafeKit 会在同一台服务器上重启容器，或将其故障转移到另一台服务器。

## 适用于 Podman 的 SafeKit mirror 集群如何工作？ {#safekit-mirror-cluster}

  1. **正常运行**：容器在主服务器上运行。SafeKit 将对其卷和文件夹的每一次写入实时、同步地复制到备服务器（RPO = 0）。
  2. **故障**：如果主服务器停止，备服务器会检测到（默认 30 秒）。如果检测器发现应用程序故障，SafeKit 会先在同一台服务器上重启容器。
  3. **故障转移**：备服务器接管虚拟 IP 地址并运行 `start_prim`。容器从其最新的卷启动。
  4. **恢复**：容器中的应用程序像断电后一样启动。由于每一次写入都是同步复制的，已提交的数据不会丢失。
  5. **回切**：当第一台服务器恢复后，SafeKit 在后台仅重新同步已修改的数据。在此期间容器持续运行。

故障转移时间等于检测时间加上容器的启动时间。

有关复制、心跳和脑裂保护的详细信息，请参阅 [mirror 集群架构](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)。

## 比较：SafeKit 与容器编排器（Kubernetes/Docker Swarm/Nomad） {#safekit-vs-container-orchestrators}

标准 | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
实现 HA 的最少节点数 | 2 | 3 个控制平面节点（etcd 仲裁） | 3 个管理节点（Raft 仲裁） | 3 台服务器（Raft 仲裁）  
持久数据复制 | 内置：同步复制 | 独立存储层：SAN/NAS 或分布式存储（CSI） | 外部存储（卷插件或 CSI） | 外部存储（CSI 插件）  
负载分担 | 静态：由您选择每个容器的服务器 | 自动调度和扩缩容 | 自动调度复制服务 | 自动调度  
部署和运维 | 简单：一个产品和一个 Web 控制台 | 复杂：需要管理控制平面、网络和存储 | 比 Kubernetes 更简单 | 比 Kubernetes 更简单  

Kubernetes 是 The Linux Foundation 的注册商标。Docker 和 Docker Swarm 是 Docker, Inc. 的商标。HashiCorp 和 Nomad 是 HashiCorp, Inc. 的商标。DRBD 是 LINBIT 的注册商标。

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
隔离（STONITH） | 为防止数据损坏而必需：STONITH（Shoot The Other Node In The Head）通过隔离设备关闭或重启故障服务器，例如服务器管理板（IPMI/iDRAC/iLO）、配合 SBD 的看门狗或云 API。 | 基于软件：[无需额外硬件即可解决脑裂。](</zh-hans/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
回切 | 手动且技术性强：重新同步期间存在数据不一致或脑裂的风险。 | 自动且透明：后台重新同步和安全回切。  
维护 | 更新每个组件和排除故障需要专业技能。 | 系统管理员可通过 Web 控制台轻松维护。  

## SafeKit 何时不适合 Podman {#safekit-ha-limitations}

  * **您需要自动调度、自动扩缩容或两个以上节点**：请使用 Kubernetes 等编排器。使用 SafeKit 时，由您选择每组容器在哪台服务器上运行。
  * **容器是无状态的**：如果容器不保存数据，在负载均衡器后面运行多个实例可能就足够了。SafeKit 还为无状态应用程序提供带负载均衡的 [farm 集群](/zh-hans/architectures/network-load-balancing-cluster/)。
  * **两个站点相距很远**：同步复制需要低延迟，通常往返时间低于 5 ms。对于高延迟，请使用异步复制。
  * **数据卷非常大或包含数百万个文件**：故障后，在 1 Gb/s 网络上重新同步每 TB 约需 3 小时，在 10 Gb/s 网络上每 TB 约需 1 小时。文件数超过约 1,000,000 个时，重新同步所需的时间也会更长。
  * **您需要超过 32 个独立模块**：一个 SafeKit 集群最多运行 32 个 mirror 模块。

所有限制请参阅 [Podman 快速安装指南](/zh-hans/quick-install/safekit-quick-installation-guide-with-podman/#safekit-ha-limitations)。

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

### 我可以在双活集群中运行多个 Podman 容器吗？ {#can-i-run-several-podman-containers-in-an-active-active-cluster}

可以。为每个容器以不同名称部署一个 **mirror.safe** 模块。每个模块使用自己的虚拟 IP 地址，独立复制并重启其容器。部分容器在服务器 1 上运行，其他容器在服务器 2 上运行，因此两台服务器都处于活动状态。使用 SafeKit 控制台，您可以将每个容器从一台服务器移动到另一台服务器，以平衡负载。

### SafeKit 是否支持无根（rootless）Podman？ {#podman-rootless}

是的。复制存储在用户主文件夹中的卷，并在 `start_prim` 脚本中以该用户身份启动容器。该用户及其配置必须在两台服务器上都存在。

### 能否使用 Quadlet 和 systemd 管理容器？ {#podman-quadlet-systemd}

可以。在两台服务器上使用 Quadlet 文件定义容器，但不要将其设为开机启用。然后将生成的服务的 `systemctl start` 和 `systemctl stop` 分别放入 `start_prim` 和 `stop_prim`。

## 相关页面 {#related-pages}

  * [快速安装指南：Podman (mirror.safe)](/zh-hans/quick-install/safekit-quick-installation-guide-with-podman/)
  * [Docker 高可用性](/zh-hans/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [双节点 Kubernetes K3s 高可用性](/zh-hans/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/)
  * [mirror 集群架构：实时复制和故障转移](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [KVM 高可用性](/zh-hans/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [所有 SafeKit 高可用性解决方案](/zh-hans/solutions/)

{{%  insert-safekit-4-buttons-zh-hans  %}}
