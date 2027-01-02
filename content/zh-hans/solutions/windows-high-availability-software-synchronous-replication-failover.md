---
title: "Windows 高可用性软件：故障转移集群，无需 SAN"
canonical: "https://safekit.eviden.com/zh-hans/solutions/windows-high-availability-software-synchronous-replication-failover/"
description: "适用于任何应用程序的 Windows 高可用性软件：具备同步复制、虚拟 IP 和自动故障转移的双节点集群，无需 SAN 或 AD。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit 在 Windows 上保护什么, mirror.safe 模块在 Windows 上的工作原理, 适用于 Windows 的 SafeKit mirror 集群如何工作？, Windows 原生高可用性与 SafeKit, SafeKit 何时不适合 Windows, Windows 高可用性常见问题, 相关页面"
hashpart: "what-safekit-protects-windows, windows-mirror-safe-module, safekit-mirror-cluster, native-windows-high-availability-vs-safekit, safekit-ha-limitations, windows-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "SafeKit Windows 高可用性：两台服务器运行桌面应用程序并实时复制，用户通过虚拟 IP 连接"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
---

# Windows 高可用性软件：故障转移集群，无需 SAN {#windows-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit 是适用于 Windows 的高可用性软件。它使用两台服务器组成的 mirror 集群保护任何应用程序：同步复制、虚拟 IP 地址和自动故障转移，无需共享存储。

如果服务器或应用程序发生故障，SafeKit 会转移虚拟 IP 地址，并在另一台服务器上使用最新数据重新启动应用程序。

</div>

![SafeKit Windows 高可用性：两台服务器运行桌面应用程序并实时复制，用户通过虚拟 IP 连接](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![适用于 Windows 的 SafeKit mirror 集群：虚拟 IP、自动故障转移、自动回切和实时复制](/images/zh-hans/safekit-windows-app-1024.svg "w:512")

## SafeKit 在 Windows 上保护什么 {#what-safekit-protects-windows}

应用程序以相同的方式安装在两台服务器上。SafeKit 不复制应用程序软件或操作系统，只复制应用程序运行时会发生变化的文件夹，例如 `C:\ProgramData\<app>` 或 `D:\<app>\data`，即使位于系统盘上也可以：

  * 应用程序的**数据**，包括其数据库；
  * 应用程序的**配置文件**；
  * 应用程序的**日志**，或故障转移后必须保留的任何其他文件夹。

复制是同步的，并在文件内部以字节级进行。只有当写入同时落到两台服务器上时才会确认，因此故障转移时不会丢失数据（RPO = 0）。文件夹保留在应用程序期望的位置：您无需将它们移到共享磁盘上。

客户端通过**虚拟 IP 地址**连接应用程序。故障转移后，客户端重新连接到同一地址，客户端无需任何更改。

<a class="btn-quick-install" href="/zh-hans/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/">⚡ 快速安装指南：Windows (mirror.safe) ></a>

## mirror.safe 模块在 Windows 上的工作原理 {#windows-mirror-safe-module}

**mirror.safe** 模块是适用于任何 Windows 应用程序的通用 SafeKit 模块，随 SafeKit 一起提供。它是一个空模块，您可以在 SafeKit Web 控制台中对其进行自定义：它没有预设的服务，也没有预设的复制文件夹。您只需输入应用程序的值，无需编写脚本：

| 设置 | 值 |
|---|---|
| 由 SafeKit 启动的服务（SERVICES 宏） | 默认为空。按启动顺序输入应用程序的 Windows 服务名称，以逗号分隔。 |
| 开机启动 | SafeKit 将这些服务设置为**手动**：只有 SafeKit 会启动它们，且仅在主服务器上启动。 |
| 虚拟 IP 地址 | 与两台服务器位于同一子网中的地址。客户端使用该地址，或使用指向该地址的 DNS 名称。在云中，由云负载均衡器代替该地址。 |
| 复制文件夹 | 默认为空。输入应用程序数据、配置和日志所在的文件夹，即使位于系统盘上也可以。这些文件夹必须在两台服务器上都存在。 |
| 进程检测器 | 默认无。添加应用程序的进程，例如 `myapp.exe`。如果受监控的进程停止，SafeKit 会重启应用程序。 |
| `start_prim.ps1` 和 `stop_prim.ps1` 脚本 | 与其他应用程序模块相同：按照 SERVICES 列表的顺序启动服务，并按相反顺序停止服务。如果某个服务无法启动，SafeKit 会停止模块并记录错误。您可以在 Web 控制台中编辑这些脚本。 |

### 保护整个应用程序 {#windows-application-protection}

  * **多个服务**：在 SERVICES 宏中列出应用程序的所有服务，例如先是数据库服务，然后是应用服务器，再是 Web 前端。SafeKit 按此顺序启动这些服务，并将它们一起故障转移。
  * **不是 Windows 服务的应用程序**：将其启动和停止命令放入 `start_prim` 和 `stop_prim` 脚本中。
  * **应用程序检测器**：除进程检测器外，可在应用程序端口上添加 TCP 检测器，或添加自定义检测器，即您编写的用于测试应用程序的脚本，例如通过 HTTP 请求或 SQL 查询进行测试。当检测器发现故障时，SafeKit 会在同一服务器上重启应用程序，或将其故障转移到另一台服务器。

## 适用于 Windows 的 SafeKit mirror 集群如何工作？ {#safekit-mirror-cluster}

  1. **正常运行**：应用程序在主服务器上运行。SafeKit 将对复制文件夹的每一次写入实时、同步地复制到备服务器（RPO = 0）。
  2. **故障**：如果主服务器停止，备服务器会检测到（默认 30 秒）。如果检测器发现应用程序故障，SafeKit 会先在同一台服务器上重启应用程序。
  3. **故障转移**：备服务器接管虚拟 IP 地址并运行 `start_prim`，由它启动应用程序的服务。
  4. **恢复**：应用程序像断电后一样启动，并使用最新的数据。数据库执行正常的崩溃恢复。
  5. **回切**：当第一台服务器恢复后，SafeKit 在后台仅重新同步已修改的数据。在此期间应用程序持续运行。

故障转移时间等于检测时间加上应用程序的启动时间。

有关复制、心跳和脑裂保护的详细信息，请参阅 [mirror 集群架构](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)。

## Windows 原生高可用性与 SafeKit {#native-windows-high-availability-vs-safekit}

Windows 提供原生高可用性选项。在某些情况下，它们是正确的选择，例如需要运行两个以上节点，或保护专为故障转移集群设计的应用程序。如果您希望使用单一的双节点产品，同时保护应用程序及其文件，且无需共享存储和 Active Directory，**SafeKit** 更为简单。

解决方案 | 自动故障转移 | 最低基础架构 | 说明  
---|---|---|---  
Windows Server Failover Clustering | 是 | 2 台服务器 + 仲裁见证 | 共享存储或复制存储；Active Directory 或工作组  
SafeKit | 是 | 2 台服务器 | 对整个应用程序进行故障转移：应用程序服务及其数据文件夹；无需共享存储，无需 Active Directory  

Microsoft 和 Windows Server 是 Microsoft 集团的商标。

## SafeKit 何时不适合 Windows {#safekit-ha-limitations}

  * **您需要两个以上节点，或对同一应用程序进行横向扩展**：请使用集群栈或应用程序的原生集群功能。SafeKit mirror 模块在两台服务器上运行。
  * **应用程序不保存数据**：在负载均衡器后面运行多个实例可能就足够了。SafeKit 还为无状态应用程序提供带负载均衡的 [farm 集群](/zh-hans/architectures/network-load-balancing-cluster/)。
  * **两个站点相距很远**：同步复制需要低延迟，通常往返时间低于 5 ms。对于高延迟，请使用异步复制。
  * **数据卷非常大或包含数百万个文件**：故障后，在 1 Gb/s 网络上重新同步每 TB 约需 3 小时，在 10 Gb/s 网络上每 TB 约需 1 小时。文件数超过约 1,000,000 个时，重新同步所需的时间也会更长。
  * **您需要超过 32 个独立模块**：一个 SafeKit 集群最多运行 32 个 mirror 模块。

如果您不太了解该应用程序，可以改用 [hyperv.safe](/zh-hans/solutions/hyper-v-replication-automatic-failover-load-balancing/) 模块实现虚拟机级高可用性：SafeKit 复制整个虚拟机并对其进行故障转移。由于需要重启整个虚拟机，故障转移时间会更长。

所有限制请参阅 [Windows 快速安装指南](/zh-hans/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/#safekit-ha-limitations)。

## Windows 高可用性常见问题 {#windows-ha-faq}

### 是否需要修改我的应用程序？ {#windows-application-changes}

不需要。应用程序仍保留在其原有文件夹中。客户端连接到虚拟 IP 地址，而不是某台服务器的地址。

### 是否需要 Active Directory 或域？ {#windows-active-directory}

不需要。SafeKit 集群不依赖 Active Directory 或 LDAP。两台服务器可以位于工作组中。

### 能否保护不是 Windows 服务的应用程序？ {#windows-non-service-application}

可以。在 Web 控制台中，将其启动和停止命令放入模块的 `start_prim.ps1` 和 `stop_prim.ps1` 脚本中。

### 能否在同样的两台服务器上保护多个应用程序？ {#windows-several-applications}

可以。为每个应用程序创建一个 mirror 模块，每个模块都有自己的虚拟 IP 地址和文件夹。每个模块可以在不同的主服务器上运行，从而构成[双活集群](/zh-hans/architectures/active-active-cluster-real-time-replication/)。

### 能否在云中使用？ {#windows-cloud}

可以。在 AWS、Azure 或 Google Cloud 中，由云负载均衡器代替虚拟 IP 地址。请参阅[使用 mirror 集群实现云高可用性](/zh-hans/solutions/cloud-high-availability-cluster-synchronous-replication-failover/)。

## 相关页面 {#related-pages}

  * [快速安装指南：Windows (mirror.safe)](/zh-hans/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
  * [Linux 高可用性](/zh-hans/solutions/linux-high-availability-software-synchronous-replication-failover/)
  * [Windows 负载均衡和故障转移](/zh-hans/solutions/windows-load-balancing-failover/)
  * [mirror 集群架构：实时复制和故障转移](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [双节点集群中的心跳、故障转移和仲裁](/zh-hans/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [所有 SafeKit 高可用性解决方案](/zh-hans/solutions/)

{{%  insert-safekit-4-buttons-zh-hans  %}}