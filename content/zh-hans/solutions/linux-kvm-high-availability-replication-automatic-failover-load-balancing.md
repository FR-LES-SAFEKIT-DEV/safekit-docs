---
title: "无共享存储的 Linux KVM 故障转移集群"
canonical: "https://safekit.eviden.com/zh-hans/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "SafeKit 实现 KVM 高可用性：在 2 台服务器上对 Linux KVM 虚拟机进行同步复制和自动故障转移，无需 SAN、Ceph 或 DRBD。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit 在 KVM 部署中保护什么, kvm.safe 模块的工作原理, KVM 故障转移期间会发生什么, KVM 原生高可用性与 SafeKit, 市场上的虚拟机 HA 解决方案比较, SafeKit 何时不适合 KVM, KVM 高可用性常见问题, 相关页面"
hashpart: "safekit-kvm-ha-cluster, kvm-safe-module, safekit-kvm-ha-how-it-works, safekit-kvm-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, kvm-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "SafeKit 虚拟机高可用性：虚拟机在两台虚拟机管理程序主机之间复制，故障后在第二台主机上重新启动"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["KVM"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Proxmox VE HA", "maker": "Proxmox Server Solutions"}, {"name": "Ceph", "maker": "Ceph Foundation"}]
---

# 无共享存储的 Linux KVM 故障转移集群 {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

无需 SAN 的 KVM 高可用性：SafeKit 在两台服务器间实时复制 Linux 虚拟机，并在故障时自动重启。

</div>

![SafeKit 虚拟机高可用性：虚拟机在两台虚拟机管理程序主机之间复制，故障后在第二台主机上重新启动](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit KVM 高可用性集群：虚拟机实时复制和自动故障转移](/images/zh-hans/safekit-kvm-repli-720-720.svg "w:512")

## SafeKit 在 KVM 部署中保护什么 {#safekit-kvm-ha-cluster}

KVM 和 libvirt 安装在两台 Linux 服务器上。SafeKit 复制每台虚拟机（VM）的文件夹，其中包含：

  * 虚拟机的**虚拟磁盘**（`.qcow2` 或 raw 镜像文件）；
  * 可选：虚拟机的 libvirt **快照元数据**（`/var/lib/libvirt/qemu/snapshot/<VM>`）。

虚拟机定义（libvirt XML 文件）不会被复制。您需要使用同一个 XML 文件，通过 `virsh define` 在两台服务器上定义虚拟机。在一台服务器上更改虚拟机配置后，请在另一台服务器上再次应用该配置。

复制是同步的，并在字节级进行。只有当对虚拟磁盘的写入同时落到两台服务器上时才会确认，因此虚拟机写入的数据不会丢失（RPO = 0）。

虚拟机保留自己的 IP 地址。故障转移后，它会以相同的 IP 地址在另一台服务器上重新启动：您无需配置虚拟 IP 地址。两台服务器必须位于同一 LAN 或 VLAN 中。

每台虚拟机运行在各自的 SafeKit 模块中（最多 32 台虚拟机）。您可以为每台虚拟机选择主服务器，因此两台服务器都可以运行虚拟机（双活）。

<a class="btn-quick-install" href="/zh-hans/quick-install/safekit-quick-installation-guide-with-kvm/">⚡ 快速安装指南：KVM (kvm.safe) ></a>

## kvm.safe 模块的工作原理 {#kvm-safe-module}

**kvm.safe** 模块是适用于 Linux 上 KVM 的开箱即用的 SafeKit 配置。您只需在 SafeKit Web 控制台中设置两个值：`VM_PATH` 和 `VM_NAME`。

| 设置 | kvm.safe 中的值 |
|---|---|
| `VM_PATH` | 默认为 `/var/lib/libvirt/images`：复制文件夹的根目录。 |
| `VM_NAME` | 默认为 `vm1`：虚拟机的 libvirt 名称。SafeKit 复制 `VM_PATH/VM_NAME` 文件夹。 |
| 启动 | `start_prim` 运行 `virsh start`，并检查虚拟机是否进入 `running` 状态。如果没有，SafeKit 会记录错误并停止模块。 |
| 停止 | `stop_prim` 运行 `virsh shutdown`：客户机操作系统正常关闭。强制停止时运行 `virsh destroy --graceful`。 |
| 虚拟机检测器 | 自定义检测器（`vmcheck`）每 5 秒通过 `virsh domstate` 读取虚拟机状态。如果虚拟机未运行，SafeKit 会在同一台服务器上重新启动它。24 小时内重启 3 次后，虚拟机将故障转移到另一台服务器。如果使用 `stopstart` 操作，则立即进行故障转移。 |
| 开机启动 | 在两台服务器上禁用虚拟机的 libvirt 自动启动（`virsh autostart <VM> --disable`）：由 SafeKit 启动虚拟机。 |
| 快照 | 如需复制虚拟机的 libvirt 快照，请启用模块的第二个复制文件夹（`/var/lib/libvirt/qemu/snapshot/VM_NAME`）。 |

配置模块之前，请将每台虚拟机放在各自的文件夹中：例如，将 `vm1.qcow2` 移动到 `/var/lib/libvirt/images/vm1/`，并使用 `virsh edit` 更改磁盘路径。将磁盘缓存设置为 `none`（`cache='none'`），以确保崩溃后的数据完整性。

`start_prim` 和 `stop_prim` 脚本是通用的，适用于任何 KVM 虚拟机。您无需编写脚本。如果需要特定的执行顺序，可以在 Web 控制台中自定义这些脚本。

### 保护虚拟机中运行的应用程序 {#kvm-applications-in-the-vm}

使用虚拟机级高可用性时，SafeKit 会重新启动整个虚拟机：操作系统、应用程序及其数据。您无需了解这些应用程序。

虚拟机检测器可以检测到虚拟机已停止或已崩溃。但它无法发现在正在运行的虚拟机内部发生故障的应用程序。如需检测此类故障：

  * **TCP 检测器**：在虚拟机的 IP 地址和应用程序端口上添加 TCP 检测器。
  * **自定义检测器**：添加用于测试应用程序的脚本，例如通过 SQL 查询或 HTTP 请求进行测试。

当检测器发现故障时，SafeKit 会在同一台服务器上重新启动虚拟机，或将其故障转移到另一台服务器。

## KVM 故障转移期间会发生什么 {#safekit-kvm-ha-how-it-works}

  1. **正常运行**：虚拟机在主服务器上运行。SafeKit 将对其虚拟磁盘的每一次写入实时复制到备服务器。
  2. **故障**：如果主服务器停止，备服务器会检测到（默认 30 秒）。如果虚拟机停止或崩溃，SafeKit 会先在同一台服务器上重新启动它。
  3. **故障转移**：备服务器使用其最新的虚拟磁盘副本，通过 `virsh start` 启动虚拟机。
  4. **恢复**：客户机操作系统像断电后一样启动。虚拟机中的文件系统和数据库执行正常的崩溃恢复。由于每一次写入都是同步复制的，已提交的数据不会丢失。
  5. **回切**：当第一台服务器恢复后，SafeKit 在后台仅重新同步已修改的数据。在此期间虚拟机持续运行。

故障转移时间等于检测时间加上虚拟机的启动时间。

通过 Web 控制台，您还可以将虚拟机移动到另一台服务器，以进行计划内维护。SafeKit 会正常关闭虚拟机，并在另一台服务器上启动它。这不是实时迁移：虚拟机会重新启动。

## KVM 原生高可用性与 SafeKit {#safekit-kvm-ha-comparison}

Linux 为 KVM 提供了多种高可用性堆栈。对于拥有多台主机并需要实时迁移的大型集群，它们是正确的选择。如果您需要一个无共享存储、无分布式存储且无仲裁设备的双服务器 KVM 集群，**SafeKit** 更为简单。

解决方案 | 自动故障转移 | 最低基础架构 | 说明  
---|---|---|---  
Pacemaker + DRBD | 是 | 2 台服务器 + 隔离（STONITH），通常还需要仲裁设备 | 需要配置多个组件：Corosync、Pacemaker、DRBD、libvirt 资源  
Proxmox VE HA + Ceph | 是 | 3 台服务器 | 分布式存储（Ceph）  
Proxmox VE HA + ZFS 复制 | 是 | 3 台服务器（或 2 台 + 外部 QDevice） | 异步复制，每分钟或更长间隔一次：上次复制之后写入的数据可能丢失  
SafeKit | 是 | 2 台服务器 | 在一个产品中实现同步文件复制和虚拟机故障转移；无需仲裁设备

{{%  insert-safekit-comparison-vm-ha-zh-hans  %}}

## SafeKit 何时不适合 KVM {#safekit-ha-limitations}

  * **您需要两台以上主机，或在多台主机之间进行实时迁移**：请使用基于共享存储或分布式存储的 KVM 集群，例如 Proxmox VE 搭配 Ceph。
  * **应用程序无法接受虚拟机重启**：SafeKit 故障转移会重新启动虚拟机。如需更短的故障转移时间，请使用应用级模块直接保护应用程序本身，例如 [PostgreSQL](/zh-hans/solutions/postgresql-high-availability-synchronous-replication-failover/) 或 [MySQL](/zh-hans/solutions/mysql-high-availability-synchronous-replication-failover/) 模块。
  * **虚拟磁盘不是文件**：SafeKit 复制的是文件所在的文件夹。存储在 LVM 逻辑卷、Ceph RBD 或 iSCSI LUN 上的虚拟机磁盘必须先转换为镜像文件。
  * **两个站点相距很远**：同步复制需要低延迟，通常往返时间低于 5 ms。对于高延迟，请使用异步复制。
  * **虚拟机非常大**：故障后，在 1 Gb/s 网络上重新同步每 TB 约需 3 小时，在 10 Gb/s 网络上每 TB 约需 1 小时。

所有限制请参阅 [KVM 快速安装指南](/zh-hans/quick-install/safekit-quick-installation-guide-with-kvm/#safekit-ha-limitations)。

## KVM 高可用性常见问题 {#kvm-ha-faq}

### 是否需要共享存储、Ceph 或 DRBD？ {#kvm-no-shared-storage}

不需要。SafeKit 在两台服务器的本地磁盘之间复制虚拟机文件。无需管理 SAN、分布式存储或单独的复制层。

### 两台服务器能否同时运行虚拟机？ {#kvm-active-active}

可以。为每台虚拟机部署一个 kvm.safe 模块，并选择其主服务器。例如，虚拟机 1 在服务器 1 上运行，虚拟机 2 在服务器 2 上运行。每台虚拟机都会复制到另一台服务器，并独立进行故障转移。

### 故障转移后虚拟机是否保留其 IP 地址？ {#kvm-ip-address}

是的。虚拟机以相同的 IP 地址在另一台服务器上重新启动。两台服务器必须位于同一 LAN 或 VLAN 中。

### 支持哪些客户机操作系统？ {#kvm-guest-os}

SafeKit 不依赖于客户机操作系统。它复制虚拟磁盘并通过 libvirt 启动虚拟机，因此 Linux 和 Windows 虚拟机都以相同的方式受到保护。

### 能否保护虚拟机内部的应用程序？ {#kvm-application-protection}

可以。请参阅[保护虚拟机中运行的应用程序](#kvm-applications-in-the-vm)。

## 相关页面 {#related-pages}

  * [快速安装指南：KVM (kvm.safe)](/zh-hans/quick-install/safekit-quick-installation-guide-with-kvm/)
  * [Hyper-V 高可用性](/zh-hans/solutions/hyper-v-replication-automatic-failover-load-balancing/)
  * [mirror 集群架构：实时复制和故障转移](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [虚拟机级还是应用级高可用性：如何选择？](/zh-hans/best-practises/vm-ha-vs-application-ha/)
  * [SQL Server 高可用性](/zh-hans/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Oracle 高可用性](/zh-hans/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [PostgreSQL 高可用性](/zh-hans/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [所有 SafeKit 高可用性解决方案](/zh-hans/solutions/)

{{%  insert-safekit-4-buttons-zh-hans  %}}