---
title: "无共享存储的 Hyper-V 故障转移集群"
canonical: "https://safekit.eviden.com/zh-hans/solutions/hyper-v-replication-automatic-failover-load-balancing/"
description: "SafeKit 实现 Hyper-V 高可用性：在 2 台服务器上对虚拟机进行同步复制和自动故障转移，无需 SAN、仲裁见证或 Active Directory。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit 在 Hyper-V 部署中保护什么, hyperv.safe 模块的工作原理, Hyper-V 故障转移期间会发生什么, Hyper-V 原生高可用性与 SafeKit, 市场上的虚拟机 HA 解决方案比较, SafeKit 何时不适合 Hyper-V, Hyper-V 高可用性常见问题, 相关页面"
hashpart: "safekit-hyperv-ha-cluster, hyperv-safe-module, safekit-hyperv-ha-how-it-works, safekit-hyperv-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, hyperv-ha-faq, related-pages"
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
schemaApplications: ["Hyper-V"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Hyper-V Replica", "maker": "Microsoft"}]
---

# 无共享存储的 Hyper-V 故障转移集群 {#hyper-v-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

无需 SAN 的 Hyper-V 高可用性：SafeKit 在两台服务器间实时复制虚拟机，并在故障时自动重启。

</div>

![SafeKit 虚拟机高可用性：虚拟机在两台虚拟机管理程序主机之间复制，故障后在第二台主机上重新启动](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit Hyper-V 高可用性集群：虚拟机实时复制和自动故障转移](/images/zh-hans/safekit-vm-repli-720-720.svg "w:512")

## SafeKit 在 Hyper-V 部署中保护什么 {#safekit-hyperv-ha-cluster}

Hyper-V 角色安装在两台 Windows 服务器上。SafeKit 复制每台虚拟机（VM）的文件夹。该文件夹必须包含**虚拟机的所有文件**：

  * **虚拟机配置**（`.vmcx`、`.vmrs`）；
  * **虚拟硬盘**（`.vhdx`）；
  * 虚拟机的**生产检查点**。

虚拟机只在一台服务器上创建。在另一台服务器上，您只需创建其空文件夹。故障转移时，SafeKit 根据复制的配置在另一台服务器的 Hyper-V 中注册虚拟机，然后启动它。

复制是同步的，在字节级进行，并保留文件的 NTFS 权限。只有当对虚拟磁盘的写入同时落到两台服务器上时才会确认，因此虚拟机写入的数据不会丢失（RPO = 0）。

虚拟机保留自己的 IP 地址。故障转移后，它会以相同的 IP 地址在另一台服务器上重新启动：您无需配置虚拟 IP 地址。两台服务器必须位于同一 LAN 或 VLAN 中，并使用相同名称的虚拟交换机。

每台虚拟机运行在各自的 SafeKit 模块中（最多 32 台虚拟机）。您可以为每台虚拟机选择主服务器，因此两台服务器都可以运行虚拟机（双活）。

<a class="btn-quick-install" href="/zh-hans/quick-install/safekit-quick-installation-guide-with-hyper-v/">⚡ 快速安装指南：Hyper-V (hyperv.safe) ></a>

## hyperv.safe 模块的工作原理 {#hyperv-safe-module}

**hyperv.safe** 模块是适用于 Windows 上 Hyper-V 的开箱即用的 SafeKit 配置。您只需在 SafeKit Web 控制台中设置几个值：

| 设置 | hyperv.safe 中的值 |
|---|---|
| `VM_PATH` | 复制文件夹的根目录，例如 `D:\Repli-Hyper-V`。 |
| `VM_NAME` | 虚拟机的 Hyper-V 名称，例如 `VM1`。SafeKit 复制 `VM_PATH\VM_NAME` 文件夹。 |
| `NORMAL_STOP` 和 `FORCE_STOP` | 默认为 `stop`：客户机操作系统关闭。`save` 保存虚拟机状态，`off` 关闭虚拟机电源。 |
| 启动 | `start_prim` 启动 Hyper-V 管理服务，如果该虚拟机在本服务器上尚未注册，则注册该虚拟机，然后启动它。如果正常启动失败，它会删除已保存的状态并再次启动虚拟机。 |
| 开机启动 | SafeKit 将虚拟机的 **Automatic Start Action** 设置为 **Nothing**：由 SafeKit 而不是 Hyper-V 主机启动虚拟机。 |
| 虚拟机检测器 | 自定义检测器（`vmcheck.ps1`）使用虚拟机的 **Hyper-V Heartbeat Service**。如果虚拟机停止响应（锁死、崩溃或停止），SafeKit 会在同一台服务器上重新启动它。24 小时内重启 3 次后，虚拟机将故障转移到另一台服务器。如果使用 `stopstart` 操作，则立即进行故障转移。检测器会等待 50 秒让虚拟机完成启动（`-InitialGrace 10`，以 5 秒为步长）。 |
| 现有虚拟机 | 如果虚拟机的文件分散在多个文件夹中，请将虚拟机导出到一个文件夹，然后重新导入。模块的 `preparevm.ps1` 脚本可以为您完成此操作。 |

复制文件夹必须位于 **NTFS** 卷上：不支持 ReFS。请仅使用**生产检查点**：不支持标准检查点。

模块的脚本是通用的，适用于任何 Hyper-V 虚拟机。您无需编写脚本。如果需要特定的执行顺序，可以在 Web 控制台中自定义这些脚本。

### 保护虚拟机中运行的应用程序 {#hyperv-applications-in-the-vm}

使用虚拟机级高可用性时，SafeKit 会重新启动整个虚拟机：操作系统、应用程序及其数据。您无需了解这些应用程序。

虚拟机检测器可以检测到虚拟机已停止、已崩溃或已锁死。但它无法发现在正在运行的虚拟机内部发生故障的应用程序。如需检测此类故障：

  * **TCP 检测器**：在虚拟机的 IP 地址和应用程序端口上添加 TCP 检测器。
  * **自定义检测器**：添加用于测试应用程序的脚本，例如通过 SQL 查询或 HTTP 请求进行测试。

当检测器发现故障时，SafeKit 会在同一台服务器上重新启动虚拟机，或将其故障转移到另一台服务器。

## Hyper-V 故障转移期间会发生什么 {#safekit-hyperv-ha-how-it-works}

  1. **正常运行**：虚拟机在主服务器上运行。SafeKit 将对虚拟机文件的每一次写入实时复制到备服务器。
  2. **故障**：如果主服务器停止，备服务器会检测到（默认 30 秒）。如果虚拟机停止响应 Hyper-V 心跳，SafeKit 会先在同一台服务器上重新启动它。
  3. **故障转移**：备服务器在需要时将虚拟机注册到 Hyper-V 中，并使用其最新的虚拟机文件副本启动虚拟机。
  4. **恢复**：客户机操作系统像断电后一样启动。虚拟机中的文件系统和数据库执行正常的崩溃恢复。由于每一次写入都是同步复制的，已提交的数据不会丢失。
  5. **回切**：当第一台服务器恢复后，SafeKit 在后台仅重新同步已修改的数据。在此期间虚拟机持续运行。

故障转移时间等于检测时间加上虚拟机的启动时间。

通过 Web 控制台，您还可以将虚拟机移动到另一台服务器，以进行计划内维护。SafeKit 会正常关闭虚拟机，并在另一台服务器上启动它。这不是实时迁移：虚拟机会重新启动。

## Hyper-V 原生高可用性与 SafeKit {#safekit-hyperv-ha-comparison}

Windows Server 为 Hyper-V 提供原生高可用性选项。对于拥有多台主机并需要实时迁移的大型集群，它们是正确的选择。如果您需要一个无共享存储、无仲裁见证且无 Active Directory 的双服务器 Hyper-V 集群，**SafeKit** 更为简单。

解决方案 | 自动故障转移 | 最低基础架构 | 说明  
---|---|---|---  
Hyper-V + 基于 SAN 的 Windows Server Failover Clustering | 是 | 2 台服务器 + 共享存储 + 仲裁见证 | 通常需要 Active Directory（自 Windows Server 2025 起，Hyper-V 支持工作组群集）  
Hyper-V + Storage Spaces Direct | 是 | 2 台服务器 + 仲裁见证 | Windows Server Datacenter 版  
Hyper-V Replica | 否：手动故障转移 | 2 台服务器 | 异步复制，每 30 秒、5 分钟或 15 分钟一次：最近的数据可能丢失  
SafeKit | 是 | 2 台服务器 | 在一个产品中实现同步文件复制和虚拟机故障转移；无需见证，无需 Active Directory；支持 Windows Server 或 Windows 11 上的 Hyper-V

{{%  insert-safekit-comparison-vm-ha-zh-hans  %}}

## SafeKit 何时不适合 Hyper-V {#safekit-ha-limitations}

  * **您需要两台以上主机，或在多台主机之间进行实时迁移**：请使用基于共享存储或 Storage Spaces Direct 的 Windows Server Failover Clustering。
  * **应用程序无法接受虚拟机重启**：SafeKit 故障转移会重新启动虚拟机。如需更短的故障转移时间，请使用应用级模块直接保护应用程序本身，例如 [SQL Server](/zh-hans/solutions/sql-server-high-availability-synchronous-replication-failover/) 模块。
  * **虚拟机文件位于 ReFS 上或使用标准检查点**：请将它们移动到 NTFS 卷，并使用生产检查点。
  * **两个站点相距很远**：同步复制需要低延迟，通常往返时间低于 5 ms。对于高延迟，请使用异步复制，例如 Hyper-V Replica。
  * **虚拟机非常大**：故障后，在 1 Gb/s 网络上重新同步每 TB 约需 3 小时，在 10 Gb/s 网络上每 TB 约需 1 小时。

所有限制请参阅 [Hyper-V 快速安装指南](/zh-hans/quick-install/safekit-quick-installation-guide-with-hyper-v/#safekit-ha-limitations)。

## Hyper-V 高可用性常见问题 {#hyperv-ha-faq}

### 是否需要 Active Directory、SAN 或仲裁见证？ {#hyperv-no-ad-san-witness}

不需要。SafeKit 不使用 Windows Server Failover Clustering。两台服务器可以位于工作组中，仅使用本地磁盘。脑裂检测器取代了仲裁见证。

### 两台服务器能否同时运行虚拟机？ {#hyperv-active-active}

可以。为每台虚拟机部署一个 hyperv.safe 模块，并选择其主服务器。例如，虚拟机 1 在服务器 1 上运行，虚拟机 2 在服务器 2 上运行。每台虚拟机都会复制到另一台服务器，并独立进行故障转移。

### 故障转移后虚拟机是否保留其 IP 地址？ {#hyperv-ip-address}

是的。虚拟机以相同的 IP 地址在另一台服务器上重新启动。两台服务器必须位于同一 LAN 或 VLAN 中，并且虚拟机使用的虚拟交换机在两台服务器上必须名称相同。

### 虚拟机检测器监控什么？ {#hyperv-heartbeat-checker}

它使用 Hyper-V Heartbeat Service，这是一项在虚拟机中运行的集成服务。如果虚拟机未响应心跳，SafeKit 会重新启动它。进行维护时，请在停止虚拟机或还原检查点之前暂停检测器。

### 支持哪些客户机操作系统？ {#hyperv-guest-os}

SafeKit 不依赖于客户机操作系统。它复制虚拟机文件并通过 Hyper-V 启动虚拟机，因此 Windows 和 Linux 虚拟机都以相同的方式受到保护。虚拟机检测器使用 Hyper-V Heartbeat Service：请在虚拟机中保持启用 Hyper-V 集成服务。Windows 和较新的 Linux 内核都内置了这些服务。

### 能否保护虚拟机内部的应用程序？ {#hyperv-application-protection}

可以。请参阅[保护虚拟机中运行的应用程序](#hyperv-applications-in-the-vm)。

## 相关页面 {#related-pages}

  * [快速安装指南：Hyper-V (hyperv.safe)](/zh-hans/quick-install/safekit-quick-installation-guide-with-hyper-v/)
  * [KVM 高可用性](/zh-hans/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [mirror 集群架构：实时复制和故障转移](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [虚拟机级还是应用级高可用性：如何选择？](/zh-hans/best-practises/vm-ha-vs-application-ha/)
  * [SQL Server 高可用性](/zh-hans/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Oracle 高可用性](/zh-hans/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [PostgreSQL 高可用性](/zh-hans/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [所有 SafeKit 高可用性解决方案](/zh-hans/solutions/)

Microsoft、Windows Server 和 Hyper-V 是 Microsoft 集团公司的商标。

{{%  insert-safekit-4-buttons-zh-hans  %}}