---
title: "SQL Server 零数据丢失高可用"
canonical: "https://safekit.eviden.com/zh-hans/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "SafeKit 实现 SQL Server 高可用性：在 2 个节点上提供同步复制和自动故障转移，支持包括 Express 和 Standard 在内的所有版本，无需 SAN。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit 在 SQL Server 部署中保护什么, sqlserver.safe 模块的工作原理, SQL Server 故障转移期间会发生什么, SQL Server 原生高可用性与 SafeKit, SafeKit 何时不适合 SQL Server, SQL Server 高可用性常见问题, 相关页面"
hashpart: "what-safekit-protects-sqlserver, sqlserver-safe-module, sqlserver-failover-sequence, native-sqlserver-high-availability-vs-safekit, sqlserver-safekit-limits, sqlserver-ha-faq, related-pages"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "SQL Server Basic availability groups", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# SQL Server 零数据丢失高可用 {#sql-server-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit 使用两台服务器组成的 mirror 集群，通过同步复制和自动故障转移保护 Microsoft SQL Server，无需共享存储。

如果一台服务器发生故障，SafeKit 会转移虚拟 IP 地址，并在另一台服务器上重新启动 SQL Server。该解决方案适用于所有 SQL Server 版本。

</div>

![SafeKit 数据库高可用性：两台数据库服务器进行同步复制和自动故障转移，下方连接应用程序](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![适用于 Microsoft SQL Server 的 SafeKit mirror 集群：虚拟 IP、自动故障转移、自动回切和实时复制](/images/zh-hans/safekit-sql-server-6-1024.svg "w:512")

## SafeKit 在 SQL Server 部署中保护什么 {#what-safekit-protects-sqlserver}

SQL Server 以相同的方式安装在两台服务器上。SafeKit 不复制 SQL Server 软件，只复制 SQL Server 运行时会发生变化的文件夹：

  * 数据库的**数据文件**（`.mdf`、`.ndf`）；
  * **事务日志文件**（`.ldf`）；
  * **系统数据库**（`master`、`msdb`、`model`），这样登录名、SQL Server 代理作业和设置也会存在于另一台服务器上。

复制是同步的，并在字节级进行。只有当写入同时落到两台服务器上时才会确认，因此已提交的事务永远不会丢失（RPO = 0）。

客户端通过**虚拟 IP 地址**连接 SQL Server。故障转移后，客户端重新连接到同一地址，客户端无需任何更改。

<a class="btn-quick-install" href="/zh-hans/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/">⚡ 快速安装指南：SQL Server (sqlserver.safe) ></a>

## sqlserver.safe 模块的工作原理 {#sqlserver-safe-module}

**sqlserver.safe** 模块是适用于 Windows 上 Microsoft SQL Server 的开箱即用的 SafeKit 配置。您只需在 SafeKit Web 控制台中设置几个值：

| 设置 | sqlserver.safe 中的值 |
|---|---|
| 由 SafeKit 启动的 SQL Server 服务（SERVICES 宏） | 默认为 `MSSQLServer`，用于默认实例。对于命名实例，请输入 `MSSQL$<instance>`。 |
| 开机启动 | SafeKit 将这些服务设置为**手动**。 |
| 进程检测器 | 监控 `sqlservr.exe`。如果该进程停止，SafeKit 会重新启动 SQL Server。 |
| 虚拟 IP 地址 | 客户端和应用程序连接到该地址，例如默认实例使用端口 1433。 |
| 复制文件夹 | 默认为 SQL Server 2022 默认实例的 `DATA` 和 `Log` 文件夹（`C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` 和 `...\MSSQL\Log`）。请根据您的版本、实例和数据库文件夹进行修改。 |

如需随 SQL Server 一起重新启动其他服务（例如 SQL Server 代理，即 `SQLSERVERAGENT`，命名实例则为 `SQLAgent$<instance>`），请将它们添加到 SERVICES 列表中。

模块的 `start_prim` 和 `stop_prim` 脚本是通用的：按照 SERVICES 列表的顺序启动服务，并按相反顺序停止服务。如果某个服务无法启动，SafeKit 会停止模块并记录错误。您无需编写脚本。如果需要特定的启动或停止顺序，可以在 Web 控制台中自定义 `start_prim` 和 `stop_prim`。

### 保护基于 SQL Server 的应用程序 {#sqlserver-based-application}

如果您的应用程序使用 SQL Server，SafeKit 可以保护整个应用程序，而不仅仅是数据库：

  * **应用程序服务**：将应用程序的服务添加到 SERVICES 列表中，放在 SQL Server 服务之后。SafeKit 在 SQL Server 之后启动这些服务，在 SQL Server 之前停止它们，并将它们与数据库一起进行故障转移。
  * **应用程序文件夹**：除 SQL Server 数据库文件夹外，将应用程序的文件夹（文件、配置、文档）添加到复制文件夹中。SafeKit 会像数据库一样同步复制这些文件夹。
  * **应用程序检测器**：为应用程序的每个进程添加一个进程检测器，就像模块中的 `sqlservr.exe` 检测器一样。如需更深入的测试，可在应用程序端口上添加 TCP 检测器，或添加自定义检测器，即您编写的用于测试应用程序的脚本，例如通过 SQL 查询或 HTTP 请求进行测试。当检测器发现故障时，SafeKit 会在同一服务器上重启应用程序，或将其故障转移到另一台服务器。

这是与 SQL Server 原生解决方案的一个真正区别。Always On 可用性组和故障转移群集实例只保护 SQL Server：应用服务器及其服务和文件需要另一套高可用性解决方案。

## SQL Server 故障转移期间会发生什么 {#sqlserver-failover-sequence}

  1. **正常运行**：SQL Server 在主服务器上运行。SafeKit 将对复制文件夹的每一次写入实时复制到备服务器。
  2. **故障**：如果主服务器停止，备服务器会检测到（默认 30 秒）。如果某个 SQL Server 进程失败，SafeKit 会先在同一台服务器上重新启动 SQL Server。
  3. **故障转移**：备服务器接管虚拟 IP 地址并启动 SQL Server 服务。
  4. **恢复**：SQL Server 启动，并根据事务日志执行正常的崩溃恢复。由于日志是同步复制的，所有已提交的事务都在其中。
  5. **回切**：当第一台服务器恢复后，SafeKit 在后台仅重新同步已修改的数据。在此期间 SQL Server 持续运行。

故障转移时间等于检测时间加上 SQL Server 启动和恢复的时间。

有关复制、心跳和脑裂保护的详细信息，请参阅 [mirror 集群架构](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)。

## SQL Server 原生高可用性与 SafeKit {#native-sqlserver-high-availability-vs-safekit}

SQL Server 提供原生高可用性选项。在某些情况下，它们是正确的选择，例如需要可读副本、两个以上节点或极短的数据库故障转移时间。如果您希望使用单一的双节点解决方案，同时保护数据库或应用程序及其文件，适用于任何版本且无需共享存储，**SafeKit** 更为简单。

解决方案 | 自动故障转移 | 最低基础架构 | 说明  
---|---|---|---  
SQL Server Always On availability groups | 是 | 2 台服务器 + 仲裁见证 | Enterprise Edition（Standard Edition 中为基本可用性组：每组一个数据库）  
SQL Server Always On failover cluster instances | 是 | 2 台服务器 + 仲裁见证 | 共享存储  
SafeKit | 是 | 2 台服务器 | 对整个应用程序进行故障转移：数据库、其他应用程序服务及其数据文件夹；所有版本  

了解更多：[SafeKit，适用于 SQL Server Express 和 Standard 的 Always On 替代方案](</zh-hans/best-practises/alternative-always-on-sql-server-express-standard-editions/>)。

## SafeKit 何时不适合 SQL Server {#sqlserver-safekit-limits}

  * **您需要可读的辅助副本**用于报表或备份：请使用 Always On 可用性组（Enterprise Edition）。
  * **您需要两个以上节点**：请使用 Always On 可用性组或故障转移群集实例。
  * **两个站点相距很远**：同步复制需要低延迟，通常往返时间低于 5 ms。对于高延迟，请使用异步复制。
  * **数据库非常大**：故障后，在 1 Gb/s 网络上重新同步每 TB 约需 3 小时，在 10 Gb/s 网络上每 TB 约需 1 小时。

请查看 Microsoft 针对备服务器的许可条款。另一种方案是使用 [hyperv.safe](/zh-hans/solutions/hyper-v-replication-automatic-failover-load-balancing/) 模块实现虚拟机级高可用性：SQL Server 只需在一台虚拟机中安装一次，SafeKit 复制整个虚拟机并对其进行故障转移。由于需要重启整个虚拟机，故障转移时间会更长。

所有限制请参阅 [SQL Server 快速安装指南](/zh-hans/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/#safekit-ha-limitations)。

## SQL Server 高可用性常见问题 {#sqlserver-ha-faq}

### SafeKit 是否支持 SQL Server Express 和 Standard？ {#sqlserver-express-standard}

是的。SafeKit 复制数据库文件，因此适用于所有 SQL Server 版本，包括 Express。包含多个数据库和可读辅助副本的 Always On 可用性组需要 Enterprise Edition。另请参阅 [SafeKit，适用于 SQL Server Express 和 Standard 的 Always On 替代方案](/zh-hans/best-practises/alternative-always-on-sql-server-express-standard-editions/)。

### 能否保护命名实例或多个实例？ {#sqlserver-named-instances}

可以。在 SERVICES 列表中输入每个实例的服务（`MSSQL$<instance>`），并将每个实例的文件夹添加到复制文件夹中。

### SQL Server 代理作业和登录名是否也会故障转移？ {#sqlserver-agent-logins}

会的，前提是系统数据库位于复制文件夹中。将 SQL Server 代理服务添加到 SERVICES 列表中，以便作业在新的主服务器上运行。

### 是否需要 Active Directory 或 Windows 故障转移群集？ {#sqlserver-no-ad}

不需要。SafeKit 不使用 Windows Server Failover Clustering，也不需要域、仲裁见证或共享存储。

### SafeKit 能否保护 Linux 上的 SQL Server？ {#sqlserver-linux}

可以。sqlserver.safe 模块适用于 Windows。在 Linux 上，请从通用的 **mirror.safe** 模块开始：在 SERVICES 列表中输入 `mssql-server` 服务，为 `sqlservr` 进程添加检测器，并复制存放数据库及其日志的 `/var/opt/mssql` 文件夹。

### SafeKit 能否同时保护使用 SQL Server 的应用程序？ {#sqlserver-application-protection}

可以。请参阅[保护基于 SQL Server 的应用程序](#sqlserver-based-application)。

## 相关页面 {#related-pages}

  * [快速安装指南：SQL Server (sqlserver.safe)](/zh-hans/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
  * [mirror 集群架构：实时复制和故障转移](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [PostgreSQL 高可用性](/zh-hans/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL 高可用性](/zh-hans/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [MariaDB 高可用性](/zh-hans/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Firebird 高可用性](/zh-hans/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Oracle 高可用性](/zh-hans/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [所有 SafeKit 高可用性解决方案](/zh-hans/solutions/)

Microsoft 和 SQL Server 是 Microsoft 集团的商标。

{{%  insert-safekit-4-buttons-zh-hans  %}}