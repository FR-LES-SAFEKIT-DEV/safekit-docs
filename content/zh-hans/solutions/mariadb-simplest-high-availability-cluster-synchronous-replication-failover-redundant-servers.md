---
title: "MariaDB 零数据丢失高可用"
canonical: "https://safekit.eviden.com/zh-hans/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "SafeKit 实现 MariaDB 高可用性：在 2 个节点上提供同步复制和自动故障转移，无需 Galera 第三个节点、MaxScale 或 SAN。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit 在 MariaDB 部署中保护什么, mysql.safe 模块在 MariaDB 中的工作原理, MariaDB 故障转移期间会发生什么, MariaDB 原生高可用性与 SafeKit, SafeKit 何时不适合 MariaDB, MariaDB 高可用性常见问题, 相关页面"
hashpart: "what-safekit-protects-mariadb, mariadb-safe-module, mariadb-failover-sequence, native-mariadb-high-availability-vs-safekit, mariadb-safekit-limits, mariadb-ha-faq, related-pages"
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
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}, {"name": "MariaDB replication", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# MariaDB 零数据丢失高可用 {#mariadb-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit 使用两台服务器组成的 mirror 集群，通过同步复制和自动故障转移保护 MariaDB，无需共享存储。

如果一台服务器发生故障，SafeKit 会转移虚拟 IP 地址，并在另一台服务器上重新启动 MariaDB。该解决方案适用于 Windows 和 Linux。

</div>

![SafeKit 数据库高可用性：两台数据库服务器进行同步复制和自动故障转移，下方连接应用程序](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![适用于 MariaDB 的 SafeKit mirror 集群：虚拟 IP、自动故障转移、自动回切和实时复制](/images/zh-hans/safekit-mariadb-1024.svg "w:512")

## SafeKit 在 MariaDB 部署中保护什么 {#what-safekit-protects-mariadb}

MariaDB 以相同的方式安装在两台服务器上。SafeKit 不复制 MariaDB 软件，而是复制 **MariaDB 数据目录**，其中包含：

  * **数据库**和 InnoDB 表空间；
  * **InnoDB 重做日志**和**二进制日志**；
  * 在 Windows 上，还包括 `my.ini` 配置文件，它默认位于数据文件夹中。

复制是同步的，并在字节级进行。只有当写入同时落到两台服务器上时才会确认，因此已提交的事务永远不会丢失（RPO = 0）。

客户端通过**虚拟 IP 地址**连接 MariaDB。故障转移后，客户端重新连接到同一地址，客户端无需任何更改。

<a class="btn-quick-install" href="/zh-hans/quick-install/safekit-quick-installation-guide-with-mariadb/">⚡ 快速安装指南：MariaDB (mysql.safe) ></a>

## mysql.safe 模块在 MariaDB 中的工作原理 {#mariadb-safe-module}

MariaDB 使用 **mysql.safe** 模块，这是适用于 MySQL 和 MariaDB 的开箱即用的 SafeKit 配置，提供 Windows 和 Linux 版本。您只需在 SafeKit Web 控制台中设置几个值：

| 设置 | Windows | Linux |
|---|---|---|
| 由 SafeKit 启动的 MariaDB 服务（SERVICES 宏） | 输入您的 MariaDB 服务名称，默认为 `MariaDB`。 | 输入 MariaDB systemd 服务的名称 `mariadb`。 |
| 开机启动 | SafeKit 将这些服务设置为**手动**。 | SafeKit **禁用**这些服务的开机启动。 |
| 进程检测器 | 输入 `mariadbd.exe`（MariaDB 10.5 及更高版本）或 `mysqld.exe`。 | 输入 `mariadbd`（MariaDB 10.5 及更高版本）或 `mysqld`。 |
| 虚拟 IP 地址 | 客户端和应用程序连接到该地址，默认端口为 3306。 | 与 Windows 相同。 |
| 复制文件夹 | 输入数据文件夹，例如 `C:\Program Files\MariaDB <version>\data`。 | 默认为 `/var/lib/mysql`。 |

如需随 MariaDB 一起重新启动其他服务，请将它们添加到 SERVICES 列表中。

模块的 `start_prim` 和 `stop_prim` 脚本是通用的：按照 SERVICES 列表的顺序启动服务，并按相反顺序停止服务。如果某个服务无法启动，SafeKit 会停止模块并记录错误。您无需编写脚本。如果需要特定的启动或停止顺序，可以在 Web 控制台中自定义 `start_prim` 和 `stop_prim`。

### 保护基于 MariaDB 的应用程序 {#mariadb-based-application}

如果您的应用程序使用 MariaDB，SafeKit 可以保护整个应用程序，而不仅仅是数据库：

  * **应用程序服务**：将应用程序的服务添加到 SERVICES 列表中，放在 MariaDB 服务之后。SafeKit 在 MariaDB 之后启动这些服务，在 MariaDB 之前停止它们，并将它们与数据库一起进行故障转移。
  * **应用程序文件夹**：除 MariaDB 数据库文件夹外，将应用程序的文件夹（文件、配置、文档）添加到复制文件夹中。SafeKit 会像数据库一样同步复制这些文件夹。
  * **应用程序检测器**：为应用程序的每个进程添加一个进程检测器，就像模块中的 `mariadbd` 检测器一样。如需更深入的测试，可在应用程序端口上添加 TCP 检测器，或添加自定义检测器，即您编写的用于测试应用程序的脚本，例如通过 SQL 查询或 HTTP 请求进行测试。当检测器发现故障时，SafeKit 会在同一服务器上重启应用程序，或将其故障转移到另一台服务器。

这是与 MariaDB 原生解决方案的一个真正区别。MariaDB 复制、MaxScale 和 Galera Cluster 只保护 MariaDB：应用服务器及其服务和文件需要另一套高可用性解决方案。

## MariaDB 故障转移期间会发生什么 {#mariadb-failover-sequence}

  1. **正常运行**：MariaDB 在主服务器上运行。SafeKit 将对复制文件夹的每一次写入实时复制到备服务器。
  2. **故障**：如果主服务器停止，备服务器会检测到（默认 30 秒）。如果某个 MariaDB 进程失败，SafeKit 会先在同一台服务器上重新启动 MariaDB。
  3. **故障转移**：备服务器接管虚拟 IP 地址并启动 MariaDB 服务。
  4. **恢复**：MariaDB 启动，InnoDB 根据重做日志执行正常的崩溃恢复。由于重做日志是同步复制的，所有已提交的事务都在其中。
  5. **回切**：当第一台服务器恢复后，SafeKit 在后台仅重新同步已修改的数据。在此期间 MariaDB 持续运行。

故障转移时间等于检测时间加上 MariaDB 启动和恢复的时间。

有关复制、心跳和脑裂保护的详细信息，请参阅 [mirror 集群架构](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)。

## MariaDB 原生高可用性与 SafeKit {#native-mariadb-high-availability-vs-safekit}

MariaDB 提供原生高可用性选项。在某些情况下，它们是正确的选择，例如需要可读副本、两个以上节点或极短的数据库故障转移时间。如果您希望使用单一的双节点解决方案，同时保护数据库或应用程序及其文件，适用于任何版本且无需共享存储，**SafeKit** 更为简单。

解决方案 | 自动故障转移 | 最低基础架构 | 说明  
---|---|---|---  
MariaDB replication + MaxScale | 是，需要 MariaDB MaxScale | 2 台服务器 + MaxScale | 仅数据库  
MariaDB Galera Cluster | 是 | 3 台服务器 | 仅数据库；多主  
SafeKit | 是 | 2 台服务器 | 对整个应用程序进行故障转移：数据库、其他应用程序服务及其数据文件夹；所有版本  

## SafeKit 何时不适合 MariaDB {#mariadb-safekit-limits}

  * **您需要只读副本**来分担读取负载：请使用 MariaDB 复制。使用 SafeKit 时，备服务器上是 MariaDB 不会打开的备用副本。
  * **您需要两个以上节点或多主写入**：请使用 MariaDB Galera Cluster。
  * **两个站点相距很远**：同步复制需要低延迟，通常往返时间低于 5 ms。对于高延迟，请使用异步复制。
  * **数据库非常大**：故障后，在 1 Gb/s 网络上重新同步每 TB 约需 3 小时，在 10 Gb/s 网络上每 TB 约需 1 小时。

另一种方案是使用 [hyperv.safe](/zh-hans/solutions/hyper-v-replication-automatic-failover-load-balancing/)（Windows）或 [kvm.safe](/zh-hans/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)（Linux）模块实现虚拟机级高可用性：MariaDB 只需在一台虚拟机中安装一次，SafeKit 复制整个虚拟机并对其进行故障转移。您无需配置 MariaDB 的服务、检测器和文件夹：整台服务器按原样受到保护。由于需要重启整个虚拟机，故障转移时间会更长。

所有限制请参阅 [MariaDB 快速安装指南](/zh-hans/quick-install/safekit-quick-installation-guide-with-mariadb/#safekit-ha-limitations)。

## MariaDB 高可用性常见问题 {#mariadb-ha-faq}

### 为什么 MariaDB 使用 mysql.safe 模块？ {#mariadb-mysql-module}

MariaDB 与 MySQL 兼容，管理方式也相同：一个服务、一个进程和一个数据目录。您只需在模块中修改服务名称、检测器和数据文件夹。

### 是否需要第三台服务器或 MaxScale？ {#mariadb-no-third-server}

不需要。Galera Cluster 至少需要三台服务器，而基于复制的自动故障转移需要 MaxScale。SafeKit 只需两台服务器，并且自行提供虚拟 IP 地址。

### SafeKit 能否同时保护使用 MariaDB 的应用程序？ {#mariadb-application-protection}

可以。请参阅[保护基于 MariaDB 的应用程序](#mariadb-based-application)。

## 相关页面 {#related-pages}

  * [快速安装指南：MariaDB (mysql.safe)](/zh-hans/quick-install/safekit-quick-installation-guide-with-mariadb/)
  * [mirror 集群架构：实时复制和故障转移](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server 高可用性](/zh-hans/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [PostgreSQL 高可用性](/zh-hans/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL 高可用性](/zh-hans/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Firebird 高可用性](/zh-hans/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Oracle 高可用性](/zh-hans/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [所有 SafeKit 高可用性解决方案](/zh-hans/solutions/)

{{%  insert-safekit-4-buttons-zh-hans  %}}