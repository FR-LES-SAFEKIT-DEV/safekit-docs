---
title: "Firebird 零数据丢失高可用"
canonical: "https://safekit.eviden.com/zh-hans/solutions/firebird-high-availability-synchronous-replication-failover/"
description: "SafeKit 实现 Firebird 高可用性：在 Windows 或 Linux 上通过 2 个节点对服务器及其数据库进行同步复制和自动故障转移，无需 SAN。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit 在 Firebird 部署中保护什么, firebird.safe 模块的工作原理, Firebird 故障转移期间会发生什么, Firebird 原生高可用性与 SafeKit, SafeKit 何时不适合 Firebird, Firebird 高可用性常见问题, 相关页面"
hashpart: "what-safekit-protects-firebird, firebird-safe-module, firebird-failover-sequence, native-firebird-high-availability-vs-safekit, firebird-safekit-limits, firebird-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "SafeKit 数据库高可用性：两台数据库服务器进行同步复制和自动故障转移，下方连接应用程序"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Firebird", "maker": "Firebird Project"}, {"name": "Firebird replication", "maker": "Firebird Project"}]
schemaApplications: ["Firebird"]
---

# Firebird 零数据丢失高可用 {#firebird-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit 使用两台服务器组成的 mirror 集群，通过同步复制和自动故障转移保护 Firebird，无需共享存储。

如果一台服务器发生故障，SafeKit 会转移虚拟 IP 地址，并在另一台服务器上重新启动 Firebird。该解决方案适用于 Windows 和 Linux。

</div>

![SafeKit 数据库高可用性：两台数据库服务器进行同步复制和自动故障转移，下方连接应用程序](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![适用于 Firebird 的 SafeKit mirror 集群：虚拟 IP、自动故障转移、自动回切和实时复制](/images/zh-hans/safekit-firebird-1024.svg "w:512")

## SafeKit 在 Firebird 部署中保护什么 {#what-safekit-protects-firebird}

Firebird 以相同的方式安装在两台服务器上。SafeKit 不复制 Firebird 软件，而是复制包含以下内容的文件夹：

  * 您的**数据库文件**（`.fdb`）；
  * 您修改过的配置文件，例如 `databases.conf`，前提是添加了其所在的文件夹。

Firebird 数据库是单个文件，每次写入都会改变该文件。SafeKit 在字节级同步复制每一次写入。

复制是同步的，并在字节级进行。只有当写入同时落到两台服务器上时才会确认，因此已提交的事务永远不会丢失（RPO = 0）。

客户端通过**虚拟 IP 地址**连接 Firebird。故障转移后，客户端重新连接到同一地址，客户端无需任何更改。

<a class="btn-quick-install" href="/zh-hans/quick-install/safekit-quick-installation-guide-with-firebird/">⚡ 快速安装指南：Firebird (firebird.safe) ></a>

## firebird.safe 模块的工作原理 {#firebird-safe-module}

**firebird.safe** 模块是适用于 Firebird 的开箱即用的 SafeKit 配置，提供 Windows 和 Linux 版本。您只需在 SafeKit Web 控制台中设置几个值：

| 设置 | Windows | Linux |
|---|---|---|
| 由 SafeKit 启动的 Firebird 服务（SERVICES 宏） | 默认为 `Firebird Server - DefaultInstance`。 | 默认为 `firebird`。如果您的 systemd 服务名称不同，请输入该名称。 |
| 开机启动 | SafeKit 将这些服务设置为**手动**。 | SafeKit **禁用**这些服务的开机启动。 |
| 进程检测器 | 监控 `firebird.exe`。 | 监控 `firebird`。 |
| 虚拟 IP 地址 | 客户端和应用程序连接到该地址，默认端口为 3050。 | 与 Windows 相同。 |
| 复制文件夹 | 默认为 Firebird 3.0 示例数据库所在的文件夹（`C:\Program Files\Firebird\Firebird_3_0\examples\empbuild`）。请将其替换为您的数据库文件夹。 | 默认为 `/opt/firebird/examples/empbuild`。请将其替换为您的数据库文件夹。 |

如需随 Firebird 一起重新启动其他服务，请将它们添加到 SERVICES 列表中。

模块的 `start_prim` 和 `stop_prim` 脚本是通用的：按照 SERVICES 列表的顺序启动服务，并按相反顺序停止服务。如果某个服务无法启动，SafeKit 会停止模块并记录错误。您无需编写脚本。如果需要特定的启动或停止顺序，可以在 Web 控制台中自定义 `start_prim` 和 `stop_prim`。

### 保护基于 Firebird 的应用程序 {#firebird-based-application}

如果您的应用程序使用 Firebird，SafeKit 可以保护整个应用程序，而不仅仅是数据库：

  * **应用程序服务**：将应用程序的服务添加到 SERVICES 列表中，放在 Firebird 服务之后。SafeKit 在 Firebird 之后启动这些服务，在 Firebird 之前停止它们，并将它们与数据库一起进行故障转移。
  * **应用程序文件夹**：除 Firebird 数据库文件夹外，将应用程序的文件夹（文件、配置、文档）添加到复制文件夹中。SafeKit 会像数据库一样同步复制这些文件夹。
  * **应用程序检测器**：为应用程序的每个进程添加一个进程检测器，就像模块中的 `firebird` 检测器一样。如需更深入的测试，可在应用程序端口上添加 TCP 检测器，或添加自定义检测器，即您编写的用于测试应用程序的脚本，例如通过 SQL 查询或 HTTP 请求进行测试。当检测器发现故障时，SafeKit 会在同一服务器上重启应用程序，或将其故障转移到另一台服务器。

这是与 Firebird 原生解决方案的一个真正区别。Firebird 复制只保护数据库，而且没有自动故障转移：应用服务器及其服务和文件需要另一套高可用性解决方案。

## Firebird 故障转移期间会发生什么 {#firebird-failover-sequence}

  1. **正常运行**：Firebird 在主服务器上运行。SafeKit 将对复制文件夹的每一次写入实时复制到备服务器。
  2. **故障**：如果主服务器停止，备服务器会检测到（默认 30 秒）。如果某个 Firebird 进程失败，SafeKit 会先在同一台服务器上重新启动 Firebird。
  3. **故障转移**：备服务器接管虚拟 IP 地址并启动 Firebird 服务。
  4. **恢复**：Firebird 启动并打开数据库。由于每一次写入都是同步复制的，所有已提交的事务都在其中。
  5. **回切**：当第一台服务器恢复后，SafeKit 在后台仅重新同步已修改的数据。在此期间 Firebird 持续运行。

故障转移时间等于检测时间加上 Firebird 启动和恢复的时间。

有关复制、心跳和脑裂保护的详细信息，请参阅 [mirror 集群架构](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)。

## Firebird 原生高可用性与 SafeKit {#native-firebird-high-availability-vs-safekit}

Firebird 提供原生高可用性选项。在某些情况下，它们是正确的选择，例如需要可读副本、两个以上节点或极短的数据库故障转移时间。如果您希望使用单一的双节点解决方案，同时保护数据库或应用程序及其文件，适用于任何版本且无需共享存储，**SafeKit** 更为简单。

解决方案 | 自动故障转移 | 最低基础架构 | 说明  
---|---|---|---  
Firebird replication | 否：手动或借助外部工具 | 2 台服务器 | 仅数据库；同步或异步（Firebird 4 及更高版本）  
SafeKit | 是 | 2 台服务器 | 对整个应用程序进行故障转移：数据库、其他应用程序服务及其数据文件夹；所有版本  

## SafeKit 何时不适合 Firebird {#firebird-safekit-limits}

  * **两个站点相距很远**：同步复制需要低延迟，通常往返时间低于 5 ms。对于高延迟，请使用异步复制。
  * **数据库非常大**：故障后，在 1 Gb/s 网络上重新同步每 TB 约需 3 小时，在 10 Gb/s 网络上每 TB 约需 1 小时。

另一种方案是使用 [hyperv.safe](/zh-hans/solutions/hyper-v-replication-automatic-failover-load-balancing/)（Windows）或 [kvm.safe](/zh-hans/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)（Linux）模块实现虚拟机级高可用性：Firebird 只需在一台虚拟机中安装一次，SafeKit 复制整个虚拟机并对其进行故障转移。您无需配置 Firebird 的服务、检测器和文件夹：整台服务器按原样受到保护。由于需要重启整个虚拟机，故障转移时间会更长。

所有限制请参阅 [Firebird 快速安装指南](/zh-hans/quick-install/safekit-quick-installation-guide-with-firebird/#safekit-ha-limitations)。

## Firebird 高可用性常见问题 {#firebird-ha-faq}

### SafeKit 支持哪些 Firebird 版本？ {#firebird-versions}

SafeKit 不依赖于 Firebird 版本。它启动 Firebird 服务并复制数据库文件。模块的默认值适用于 Firebird 3.0：请根据您的版本修改服务名称和文件夹。

### Firebird 复制是否提供自动故障转移？ {#firebird-native-failover}

不提供。Firebird 4 及更高版本可以复制数据库，但切换到副本需要手动操作或借助外部工具。SafeKit 增加了自动故障转移、虚拟 IP 地址以及应用程序的复制。

### SafeKit 能否同时保护使用 Firebird 的应用程序？ {#firebird-application-protection}

可以。请参阅[保护基于 Firebird 的应用程序](#firebird-based-application)。

## 相关页面 {#related-pages}

  * [快速安装指南：Firebird (firebird.safe)](/zh-hans/quick-install/safekit-quick-installation-guide-with-firebird/)
  * [mirror 集群架构：实时复制和故障转移](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server 高可用性](/zh-hans/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [PostgreSQL 高可用性](/zh-hans/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL 高可用性](/zh-hans/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [MariaDB 高可用性](/zh-hans/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Oracle 高可用性](/zh-hans/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [所有 SafeKit 高可用性解决方案](/zh-hans/solutions/)

{{%  insert-safekit-4-buttons-zh-hans  %}}