---
title: "仅需两个节点即可实现 Kubernetes K3s 高可用性"
canonical: "https://safekit.eviden.com/zh-hans/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "使用 SafeKit 在两个节点上实现 K3s 高可用性：复制 MariaDB 数据存储和 NFS 卷，提供虚拟 IP 和自动故障转移，无需 etcd 仲裁，也无需 Longhorn。"
category: "solutions"
lang: "zh-hans"
topics: "简单的 K3s 高可用性：为什么选择 SafeKit 而不是 MetalLB 和 Longhorn？, SafeKit mirror 集群如何与 Kubernetes K3s 配合工作？, k3s.safe 模块的工作原理, 比较：SafeKit 与标准 K3s 堆栈（MetalLB 和 Longhorn）, SafeKit 何时不适合 K3s, 常见问题：SafeKit 如何实现 Kubernetes K3s 高可用性集群？, 相关页面"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, k3s-safe-module, safekit-k3s-ha-comparison, safekit-ha-limitations, safekit-mirror-k3s-cluster, related-pages"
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
schemaApplications: ["K3s"]
schemaMentions: [{"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}, {"name": "kube-vip", "maker": "kube-vip project"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# 仅需两个节点即可实现 Kubernetes K3s 高可用性 {#kubernetes-k3s-high-availability-with-just-two-nodes}

<div class="hero">

<div class="hero-copy">

使用 SafeKit 在两个节点上实现 Kubernetes K3s 高可用性：同步复制和自动故障转移，无需外部存储，也无需 etcd 仲裁。

</div>

![SafeKit 容器高可用性：容器在两台服务器之间实时复制，并自动进行故障转移](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit 双节点 K3s 高可用性架构：虚拟 IP、实时复制和自动故障转移](/images/zh-hans/safekit-mirror-k3s-1024.svg "w:512")

**适用于双节点 K3s 集群的无共享高可用性（HA）**

## 简单的 K3s 高可用性：为什么选择 SafeKit 而不是 MetalLB 和 Longhorn？ {#safekit-k3s-ha-introduction}

K3s 高可用性常用的开源附加组件（用于虚拟 IP 的 MetalLB 或 kube-vip，用于复制存储的 Longhorn）在大型数据中心中运行良好，但对于双节点的本地站点而言比较复杂。**SafeKit** 以单一高可用性引擎取代了这些各自独立的网络和存储工具。

### 为什么使用 SafeKit 实现双节点 K3s 高可用性（HA）？ {#why-use-safekit-for-2-node-k3s-high-availability-ha}

  * **真正的双节点高可用性：** SafeKit 仅需 **2 个节点**即可提供完整冗余。无需第三个节点来实现 _etcd_ 仲裁。
  * **零数据丢失（RPO=0）：** **同步字节级复制**取代了繁重的块存储，并具有本地 SSD 的性能。
  * **文件级复制：** 复制对应用程序透明。SafeKit 保护数据库及所有相关文件夹和数据。您可以在现有文件夹的安装位置直接复制它们，即使它们位于**系统盘**上。
  * **内置虚拟 IP（VIP）：** SafeKit 在内核级别管理集群 IP 地址。无需配置 **MetalLB**。
  * **自动故障转移和回切：** 如果一个节点发生故障，另一个节点会立即接管。故障节点修复后，SafeKit 会**自动重新同步数据**，无需手动操作。
  * **极低的开销：** SafeKit 不需要存储 Pod（CSI/Longhorn）或网络 Pod（CNI/MetalLB）。更多 RAM 和 CPU 可留给您的应用程序使用。
  * **面向 IT 通才：** **简单的 Web 控制台**和自动部署脚本取代了用于网络和存储的复杂**基础架构 YAML**。您可以专注于自己的应用程序。


<a class="btn-quick-install" href="/zh-hans/quick-install/safekit-quick-installation-guide-with-kubernetes/">⚡ Kubernetes HA 集群快速安装指南 ></a>

## SafeKit mirror 集群如何与 Kubernetes K3s 配合工作？ {#safekit-mirror-cluster}

### SafeKit 如何实现 K3s 高可用性？ {#safekit-k3s-architecture-table}

**采用 SafeKit 的双节点 K3s 集群的架构和冗余**

双节点 K3s 集群 | SafeKit PRIM（主节点） | SafeKit SECOND（备节点）  
---|---|---  
工作负载 | K3s master 和 agent 服务处于活动状态：它们管理集群并运行 Pod。 | K3s master 和 agent 服务同样处于活动状态：它们分担负载并提供高可用性。  
NFS 存储和 PV |  • 承载虚拟 IP 和 NFS 端口<br>• 管理活动的 NFS 导出<br>• 存储 K3s 持久卷（PV）  | 同步镜像：SafeKit 实时复制所有持久卷，不会丢失数据。  
配置数据库 |  • 承载虚拟 IP 和 MariaDB 端口<br>• 管理活动的 K3s 配置数据库  | 数据库复制：MariaDB 数据库同步镜像，因此故障转移时集群状态得以保留。  
  
**自动故障转移：** 如果主节点发生故障，SafeKit 会自动将虚拟 IP 和存储服务移到备节点。K3s 集群继续运行。

### 步骤 1：mirror 集群中的字节级文件复制 {#step-1-byte-level-file-replication-in-a-mirror-cluster}

此步骤展示了 **服务器 1（PRIM）** 与 **服务器 2（SECOND）** 之间的高可用性架构。如[架构表](#safekit-k3s-architecture-table)所示，两台服务器都运行 K3s master 和 agent 组件。


![Kubernetes K3s mirror 集群中的字节级文件复制](/images/en/safekit-prim-second-300.png "w:300")


**虚拟 IP（VIP）**、**NFS 持久存储**和 **MariaDB** 仅在服务器 1（PRIM）上处于活动状态。两个节点上的 K3s master 通过虚拟 IP 和 MariaDB 端口读取集群状态。SafeKit 对 MariaDB 和 NFS 持久文件进行[同步复制](</zh-hans/best-practises/synchronous-replication-vs-asynchronous-replication/>)：发生故障后**不会丢失任何数据（RPO=0）**。

K3s master 直接与 K3s agent 通信，将工作负载分布到两个（或更多）节点上。外部客户端连接到 PRIM 节点上的[集群虚拟 IP 地址](</zh-hans/best-practises/how-a-virtual-ip-address-works/>)。通过标准的 Kubernetes 机制，K3s master 将流量发送到不同节点上的 Pod。Pod 也通过虚拟 IP 和 NFS 端口访问 PRIM 服务器上的**持久卷（PV）**。

### 步骤 2：自动故障转移和服务连续性 {#step-2-automatic-failover-and-service-continuity}

当 **服务器 1（PRIM）** 发生故障时，**服务器 2（SECOND）** 会自动接管集群。


![Kubernetes K3s mirror 集群中的故障转移](/images/en/safekit-stop-alone-300.png "w:300")


SafeKit 检测到故障后，立即将集群的**虚拟 IP 地址**移到服务器 2，然后启动本地的 **MariaDB** 和 **NFS 服务**。得益于步骤 1 中的同步复制，服务器 2 上的所有 MariaDB 数据库和 NFS 持久卷（PV）文件都已是最新的：不会丢失任何数据。

集群状态得以保留，因此服务器 2 上的 **K3s master** 继续运行。它检测到服务器 1 的 agent 已丢失，并自动将受影响的 Pod 重新调度到其余的 K3s agent 上。总故障转移时间（RTO）等于故障检测时间（默认 30 秒）加上 K3s 在备节点上启动所需的时间。

服务器 1 停机期间，MariaDB 和 NFS 继续在服务器 2 上运行，并且只在本地写入更改。

### 步骤 3：回切和自动重新集成 {#step-3-failback-and-automatic-reintegration}

问题修复后，服务器 1 重新启动时即进行 **回切**。SafeKit 自动重新同步 MariaDB 和 NFS 文件，并且只复制停机期间在服务器 2 上更改的数据。重新集成**不会中断服务**：K3s master 和 agent 继续在服务器 2 上运行。


![K3s mirror 集群中的自动重新同步和回切](/images/en/safekit-resynchro-alone-300.png "w:300")


SafeKit 根据服务器的停止方式调整恢复时间：

  * **正常关闭：** 如果 SafeKit 在服务器 1 上正常停止，则使用**修改跟踪位图**，只重新同步文件内已更改的区域。重新集成非常快。
  * **系统崩溃（例如断电）：** 如果服务器 1 异常停止，为安全起见不使用位图。SafeKit 重新同步上一个同步点之后修改过的所有文件，从而保证**数据的完整性**。


### 步骤 4：恢复高可用性和负载分布 {#step-4-restoring-high-availability-and-load-distribution}

重新集成后，集群再次处于**完整镜像模式**，与步骤 1 相同。高可用性得以恢复：**MariaDB** 和 **NFS** 在服务器 2 上保持活动状态，SafeKit 将所有文件更改实时复制到服务器 1。


![Kubernetes K3s mirror 集群恢复正常运行](/images/en/safekit-second-prim-300.png "w:300")


**K3s master** 和 **K3s agent** 在服务器 1 上自动重启。Kubernetes 调度器再次将服务器 1 视为健康节点，并可将 Pod 移回，在两台服务器之间分配负载。

如果管理员希望 MariaDB 和 NFS 再次在服务器 1 上运行（恢复其原来的 PRIM 角色），可以在合适的时间通过 Web 控制台手动启动 **切换**，也可以在配置中设置自动切换。

## k3s.safe 模块的工作原理 {#k3s-safe-module}

**k3s.safe** 模块是一个开箱即用的 SafeKit 配置，适用于 Linux 上的双节点 K3s 集群。模块随附的 `k3sconfig.sh` 脚本会在两个 Ubuntu 24.04 节点上安装 MariaDB、NFS 服务器、SafeKit 和 K3s，并配置该模块。

| 设置 | k3s.safe 中的值 |
|---|---|
| `VIRTUALIP` | 集群的虚拟 IP 地址。MariaDB 和 NFS 服务器在此地址上监听，客户端通过此地址访问 K3s 服务。 |
| K3s 数据存储 | K3s 将集群状态存储在 **MariaDB**（外部数据存储）中，而不是 etcd 中。SafeKit 复制 `/var/lib/mysql`，并监控 `mariadbd` 进程（`MYSQLPROC` 宏）。 |
| `STORAGEDIR` | 默认为 `/var/SKreplicated-storage`。它包含一个文件 `replicatedVolume`，该文件格式化为 XFS 文件系统。SafeKit 复制此文件夹。 |
| `NFSPROVDIR` | 默认为 `/var/SKexported-storage`。主节点将复制的卷文件挂载到此文件夹，并通过 NFS 导出。 |
| 持久卷 | `nfs-subdir-external-provisioner` Helm chart 使用 `nfs-client` 存储类，在此 NFS 共享上创建 Pod 的持久卷（PV）。 |

模块脚本执行的操作：

  * **在主节点上（`start_prim`）：** 在虚拟 IP 上启动 MariaDB，挂载复制的卷，启动 NFS 服务器并导出共享，然后启动 K3s 并使节点可调度（`kubectl uncordon`）。
  * **在备节点上（`start_second`）：** 启动 K3s 并使节点可调度。两个节点都运行 Pod。
  * **停止时（`stop_prim`）：** 排空节点（`kubectl drain`），停止 K3s，停止 NFS 服务器并卸载卷，然后停止 MariaDB。

如果您的部署需要其他操作，可以在 Web 控制台中编辑这些脚本。

### 保护 K3s 中运行的应用程序 {#k3s-application-checkers}

您可以使用常规的 Kubernetes 工具（Helm、YAML）部署应用程序。请为其持久卷使用 `nfs-client` 存储类：这样，应用程序的数据就由 SafeKit 复制。K3s 服务负载均衡器（Klipper）在虚拟 IP 地址上监听，因此故障转移后，用户仍可通过 `http://<virtual-ip>:<port>` 访问应用程序。

  * **Kubernetes 探针：** K3s 通过存活探针（liveness probe）在任一节点上重启故障 Pod。
  * **SafeKit 检测器：** 在关键服务的虚拟 IP 地址和端口上添加 TCP 检测器，或添加自定义检测器，即用于测试应用程序的脚本，例如通过 HTTP 请求进行测试。当检测器发现故障时，SafeKit 会在同一节点上重启模块，或将其故障转移到另一个节点。

## 比较：SafeKit 与标准 K3s 堆栈（MetalLB 和 Longhorn） {#safekit-k3s-ha-comparison}

**比较：SafeKit 与标准开源堆栈（MetalLB + Longhorn）**

功能 | SafeKit（k3s.safe） | MetalLB + Longhorn（标准 Kubernetes）  
---|---|---  
架构 | 一体化：网络、复制和故障转移集成在单一软件包中。 | 需自行搭建的堆栈：多个独立的软件包（CNI、CSI、负载均衡器）。  
硬件 | 真正的双节点 HA：无需第三个见证节点即可实现完整冗余。 | 使用嵌入式 etcd 时需要 3 个服务器节点，或者使用 2 个服务器节点加一个本身必须高可用的外部数据存储。Longhorn 默认保留 3 个副本。  
网络（VIP） | 原生：虚拟 IP 由操作系统管理，对 K3s 透明。 | 复杂：必须安装 MetalLB 并进行 L2 或 BGP 配置，每个节点上的 speaker Pod 都会占用 CPU 和 RAM。  
存储 | 同步字节级复制：在标准系统盘上实时复制现有文件夹，CPU 和网络开销低。 | 块级：带有存储 Pod 的分布式块存储（Longhorn），占用更多资源。  
故障转移 | 独立：SafeKit 在容器运行时之外运行。它直接监控操作系统和硬件，因此即使 Kubernetes 控制平面或容器引擎挂起，故障转移仍然有效。 | 依赖 Kubernetes 的节点检测：故障节点大约 1 分钟后变为 NotReady，使用 Longhorn 卷的 Pod 大约 5 到 7 分钟后在另一个节点上重启，前提是启用 Longhorn 的“Pod Deletion Policy When Node is Down”设置或进行手动强制删除。  
管理 | 简单：单一 Web 控制台，无需 Kubernetes 专家。 | 专业：需要熟练掌握 YAML、Helm 和 Kubernetes 控制器。  
  
**总之**，标准堆栈（MetalLB + Longhorn）采用模块化设计，适合 Kubernetes 专家，但网络和存储的故障转移依赖 Kubernetes 的节点检测。**SafeKit** 作为 Kubernetes 之外的独立层运行：它通过自己的心跳检测故障节点，并将虚拟 IP、MariaDB 和 NFS 存储切换到另一个节点。恢复是自动的，数据保持一致，无需 3 节点仲裁，也无需复杂配置。

SafeKit 也有限制：集群只有 2 个节点，并且持久卷由主节点通过 NFS 提供，因此备节点上的 Pod 需要通过网络访问它们。

Kubernetes 是 The Linux Foundation 的注册商标。

## SafeKit 何时不适合 K3s {#safekit-ha-limitations}

  * **您需要两个以上节点或大型集群：** 请使用在三个服务器节点上采用嵌入式 etcd 或采用高可用外部数据存储的 K3s，并搭配 Longhorn 等分布式存储。
  * **Pod 需要非常快的存储：** 持久卷由主节点通过 NFS 提供。备节点上的 Pod 通过网络访问它们。对于 I/O 密集型数据库，请考虑在 Kubernetes 之外使用应用级模块，例如 [PostgreSQL](/zh-hans/solutions/postgresql-high-availability-synchronous-replication-failover/) 或 [MySQL](/zh-hans/solutions/mysql-high-availability-synchronous-replication-failover/) 模块。
  * **两个站点相距很远：** 同步复制需要低延迟，通常往返时间低于 5 ms。对于高延迟，请使用异步复制。
  * **卷非常大：** 故障后，在 1 Gb/s 网络上重新同步每 TB 约需 3 小时，在 10 Gb/s 网络上每 TB 约需 1 小时。由于持久卷位于一个卷文件中，Pod 中的文件数量不会产生影响。
  * **您的 Linux 发行版不是 Ubuntu 24.04：** `k3sconfig.sh` 是为 Ubuntu 24.04 编写的。在其他发行版上，请调整脚本中的软件包名称和路径。

所有限制请参阅 [Kubernetes K3s 快速安装指南](/zh-hans/quick-install/safekit-quick-installation-guide-with-kubernetes/#safekit-ha-limitations)。

## 常见问题：SafeKit 如何实现 Kubernetes K3s 高可用性集群？ {#safekit-mirror-k3s-cluster}

### 如何为双节点 Kubernetes K3s 集群实现高可用性？ {#how-do-i-implement-high-availability-for-a-2-node-kubernetes-k3s-cluster}

使用 **SafeKit k3s.safe mirror 模块**。您无需外部 NFS 存储、无需外部配置数据库，也无需 Kubernetes 专业知识，即可部署冗余环境。

### 为什么在边缘计算和 IoT 中使用 K3s？ {#why-use-k3s-for-edge-and-iot-computing}

[K3s](<https://k3s.io/>) 是 **IoT 和边缘计算**的首选 Kubernetes 引擎。它是一个轻量级的认证发行版，专为资源有限的环境而设计。它比标准 Kubernetes 更易于运维，并且完全兼容。

### k3s.safe mirror 模块的主要功能有哪些？ {#what-are-the-key-features-of-the-k3ssafe-mirror-module}

k3s.safe 模块为 K3s 提供完整的 HA 堆栈：

  * **两个活动节点：** 2 个 K3s master/agent 同时运行并承载 Pod。
  * **数据库复制：** 在节点之间实时复制 MariaDB 配置数据库。
  * **持久存储：** 通过内置的 NFS 动态供应程序（nfs-client）复制持久卷。
  * **网络连续性：** 虚拟 IP 地址为客户端提供透明访问。
  * **自动恢复：** 自动故障转移和回切。


### 是否需要第三个节点来实现仲裁？ {#k3s-no-third-node}

不需要。K3s 使用 MariaDB 而不是嵌入式 etcd 作为数据存储，因此不需要 3 节点 etcd 仲裁。SafeKit 在两个节点之间复制 MariaDB，并通过其脑裂检测器处理网络隔离。您可以添加一个脑裂检测器，用于 ping 网络中的可靠设备，例如路由器。

### 故障节点上的 Pod 会怎样？ {#k3s-pods-after-failover}

剩余节点上的 K3s 服务器继续运行，因为故障转移后，其数据存储和持久卷已经位于该节点上。它会重新调度故障节点上的 Pod。该节点成为主节点时，模块会将另一个节点从集群中移除，这样 Kubernetes 就无需等待节点超时。

### 我的应用程序必须使用哪个存储类？ {#k3s-storage-class}

使用由 nfs-subdir-external-provisioner chart 创建的 `nfs-client` 存储类。使用其他存储类（例如 K3s local-path 供应程序）创建的卷位于某一个节点的本地磁盘上，不会被复制。

### 是否有不使用 Kubernetes 的更简单方案？ {#k3s-simpler-without-kubernetes}

有。如果您不需要 Kubernetes API、Helm chart 或自动调度，可以使用 [Docker](/zh-hans/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/) 或 [Podman](/zh-hans/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/) 和通用的 mirror.safe 模块直接运行容器。每个容器或容器组部署一个模块，每个模块都有自己的虚拟 IP 地址和复制卷。部分容器在服务器 1 上运行，其他容器在服务器 2 上运行，因此两台服务器都处于活动状态（双活）。每个模块独立地故障转移到另一台服务器。无需管理 Kubernetes 控制平面、数据存储或 NFS 层。作为代价，由您选择每个容器在哪台服务器上运行：没有自动调度或自动扩缩容。

## 相关页面 {#related-pages}

  * [快速安装指南：Kubernetes K3s (k3s.safe)](/zh-hans/quick-install/safekit-quick-installation-guide-with-kubernetes/)
  * [Docker 高可用性](/zh-hans/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Podman 高可用性](/zh-hans/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [mirror 集群架构：实时复制和故障转移](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [KVM 高可用性](/zh-hans/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [所有 SafeKit 高可用性解决方案](/zh-hans/solutions/)

{{%  insert-safekit-4-buttons-zh-hans  %}}
