---
title: "Oracle 零数据丢失高可用"
canonical: "https://safekit.eviden.com/zh-hans/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "SafeKit 实现 Oracle 高可用性：在 2 个节点上提供同步复制和自动故障转移，支持包括 SE2 在内的所有版本，无需 RAC、Data Guard 或 SAN。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit 在 Oracle 部署中保护什么, oracle.safe 模块的工作原理, Oracle 故障转移期间会发生什么, Oracle 原生高可用性与 SafeKit, SafeKit 何时不适合 Oracle, Oracle 高可用性常见问题, 相关页面"
hashpart: "what-safekit-protects-oracle, oracle-safe-module, oracle-failover-sequence, native-oracle-high-availability-vs-safekit, oracle-safekit-limits, oracle-ha-faq, related-pages"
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
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}, {"name": "Oracle Active Data Guard", "maker": "Oracle"}, {"name": "Oracle Automatic Storage Management", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Oracle 零数据丢失高可用 {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit 使用两台服务器组成的 mirror 集群，通过同步复制和自动故障转移保护 Oracle，无需共享存储。

如果一台服务器发生故障，SafeKit 会转移虚拟 IP 地址，并在另一台服务器上重新启动 Oracle。该解决方案适用于 Windows 和 Linux。

</div>

![SafeKit 数据库高可用性：两台数据库服务器进行同步复制和自动故障转移，下方连接应用程序](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![适用于 Oracle 的 SafeKit mirror 集群：虚拟 IP、自动故障转移、自动回切和实时复制](/images/zh-hans/safekit-oracle-1024.svg "w:512")

## SafeKit 在 Oracle 部署中保护什么 {#what-safekit-protects-oracle}

Oracle 以相同的方式安装在两台服务器上。SafeKit 不复制 Oracle 软件，只复制数据库运行时会发生变化的文件夹：

  * 数据库的**数据文件**；
  * **控制文件**；
  * **联机重做日志**，如果使用 ARCHIVELOG 模式，还包括归档重做日志。

复制是同步的，并在字节级进行。只有当写入同时落到两台服务器上时才会确认，因此已提交的事务永远不会丢失（RPO = 0）。

客户端通过**虚拟 IP 地址**连接 Oracle。故障转移后，客户端重新连接到同一地址，客户端无需任何更改。

<a class="btn-quick-install" href="/zh-hans/quick-install/safekit-quick-installation-guide-with-oracle/">⚡ 快速安装指南：Oracle (oracle.safe) ></a>

## oracle.safe 模块的工作原理 {#oracle-safe-module}

**oracle.safe** 模块是适用于 Oracle 的开箱即用的 SafeKit 配置，提供 Windows 和 Linux 版本。您只需在 SafeKit Web 控制台中设置几个值：

| 设置 | Windows | Linux |
|---|---|---|
| 由 SafeKit 启动的 Oracle 服务（SERVICES 宏） | 默认为 `OracleService`。输入您的实例服务名称，例如 `OracleServiceORCL`。也可以将监听程序服务添加到列表中。 | 默认为 `oracle`。输入您的 Oracle systemd 服务名称，通常为 `dbora`，它通过 `dbstart` 和 `dbshut` 启动监听程序和数据库。如果该服务不存在，请在配置模块之前创建它。 |
| 开机启动 | SafeKit 将这些服务设置为**手动**。 | SafeKit **禁用**这些服务的开机启动。 |
| 进程检测器 | 监控 `oracle.exe`。如只需监控一个实例，请将其 SID 添加到检测器中。 | 监控 Oracle 后台进程（`ora_*`）。如只需监控一个实例，请将其 SID 添加到检测器中。 |
| 监听程序检测器 | 可选（`tnslsnr.exe`），默认禁用。 | 可选（`tnslsnr`），默认禁用。 |
| 虚拟 IP 地址 | 由 Oracle Net (SQL\*Net) 监听程序使用。将 `tnsnames.ora` 或连接字符串指向该地址。 | 与 Windows 相同。 |
| 复制文件夹 | 默认为空：输入数据文件、控制文件和重做日志所在的文件夹。 | 与 Windows 相同。 |

如需随 Oracle 一起重新启动其他服务（例如监听程序），请将它们添加到 SERVICES 列表中。

模块的 `start_prim` 和 `stop_prim` 脚本是通用的：按照 SERVICES 列表的顺序启动服务，并按相反顺序停止服务。如果某个服务无法启动，SafeKit 会停止模块并记录错误。您无需编写脚本。如果需要特定的启动或停止顺序，可以在 Web 控制台中自定义 `start_prim` 和 `stop_prim`。

### 保护基于 Oracle 的应用程序 {#oracle-based-application}

如果您的应用程序使用 Oracle，SafeKit 可以保护整个应用程序，而不仅仅是数据库：

  * **应用程序服务**：将应用程序的服务添加到 SERVICES 列表中，放在 Oracle 服务之后。SafeKit 在 Oracle 之后启动这些服务，在 Oracle 之前停止它们，并将它们与数据库一起进行故障转移。
  * **应用程序文件夹**：除 Oracle 数据库文件夹外，将应用程序的文件夹（文件、配置、文档）添加到复制文件夹中。SafeKit 会像数据库一样同步复制这些文件夹。
  * **应用程序检测器**：为应用程序的每个进程添加一个进程检测器，就像模块中的 `oracle.exe`（Windows）或 `ora_*`（Linux）检测器一样。如需更深入的测试，可在应用程序端口上添加 TCP 检测器，或添加自定义检测器，即您编写的用于测试应用程序的脚本，例如通过 SQL 查询或 HTTP 请求进行测试。当检测器发现故障时，SafeKit 会在同一服务器上重启应用程序，或将其故障转移到另一台服务器。

这是与 Oracle 原生解决方案的一个真正区别。Data Guard 和 RAC 只保护数据库：应用服务器及其服务和文件需要另一套高可用性解决方案。

## Oracle 故障转移期间会发生什么 {#oracle-failover-sequence}

  1. **正常运行**：Oracle 在主服务器上运行。SafeKit 将对数据文件、控制文件和重做日志的每一次写入实时复制到备服务器。
  2. **故障**：如果主服务器停止，备服务器会检测到（默认 30 秒）。如果某个 Oracle 进程失败，SafeKit 会先在同一台服务器上重新启动 Oracle。
  3. **故障转移**：备服务器接管虚拟 IP 地址并启动 Oracle 服务。
  4. **恢复**：Oracle 打开数据库，并根据重做日志执行正常的崩溃恢复。由于重做日志是同步复制的，所有已提交的事务都在其中。
  5. **回切**：当第一台服务器恢复后，SafeKit 在后台仅重新同步已修改的数据。在此期间 Oracle 持续运行。

故障转移时间等于检测时间加上 Oracle 启动和崩溃恢复的时间。

有关复制、心跳和脑裂保护的详细信息，请参阅 [mirror 集群架构](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)。

## Oracle 原生高可用性与 SafeKit {#native-oracle-high-availability-vs-safekit}

Oracle 提供原生高可用性选项。在某些情况下，它们是正确的选择，例如需要可读副本、两个以上节点或极短的数据库故障转移时间。如果您希望使用单一的双节点解决方案，同时保护数据库或应用程序及其文件，适用于任何版本且无需共享存储，**SafeKit** 更为简单。

解决方案 | 自动故障转移 | 最低基础架构 | 说明  
---|---|---|---  
Oracle Data Guard | 是，需要观察器（Fast-Start Failover） | 2 台服务器 + 观察器 | Enterprise Edition  
Oracle Real Application Clusters (RAC) | 是 | 2 台服务器 + 共享存储 | 共享存储；Enterprise Edition 选件  
Oracle Standard Edition High Availability | 是 | 2 台服务器 + 共享存储 | 共享存储（Oracle ASM）；Standard Edition 2  
SafeKit | 是 | 2 台服务器 | 对整个应用程序进行故障转移：数据库、其他应用程序服务及其数据文件夹；所有版本  

## SafeKit 何时不适合 Oracle {#oracle-safekit-limits}

  * **您需要可读的备用数据库**用于报表或备份：请使用 Oracle Active Data Guard。使用 SafeKit 时，备服务器上是 Oracle 不会打开的备用副本。
  * **您需要两个以上节点或数据库负载均衡**：请使用 Oracle RAC。
  * **两个站点相距很远**：同步复制需要低延迟，通常往返时间低于 5 ms。对于高延迟，请使用异步复制，例如 Data Guard。
  * **数据库非常大**：故障后，在 1 Gb/s 网络上重新同步每 TB 约需 3 小时，在 10 Gb/s 网络上每 TB 约需 1 小时。
  * **数据库存储在 Oracle ASM 中**：SafeKit 不支持 Oracle ASM。它复制的是文件所在的文件夹，因此数据库必须存储在文件系统中。

请查看 Oracle 针对备服务器的许可条款。另一种方案是使用 [hyperv.safe](/zh-hans/solutions/hyper-v-replication-automatic-failover-load-balancing/) 或 [kvm.safe](/zh-hans/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) 模块实现虚拟机级高可用性：Oracle 只需在一台虚拟机中安装一次，SafeKit 复制整个虚拟机并对其进行故障转移。由于需要重启整个虚拟机，故障转移时间会更长。

所有限制请参阅 [Oracle 快速安装指南](/zh-hans/quick-install/safekit-quick-installation-guide-with-oracle/#safekit-ha-limitations)。

## Oracle 高可用性常见问题 {#oracle-ha-faq}

### SafeKit 是否支持 Oracle Standard Edition 2？ {#oracle-se2}

是的。SafeKit 复制数据库文件，因此适用于所有 Oracle 版本。您不需要 Data Guard 所要求的 Enterprise Edition。

### 能否在同一组服务器上保护多个 Oracle 实例？ {#oracle-several-instances}

可以。在 SERVICES 宏中列出每个实例的服务，为每个 SID 添加一个检测器，并将每个数据库的文件夹添加到复制文件夹中。

### 是否需要修改我的应用程序？ {#oracle-application-changes}

不需要。应用程序连接到虚拟 IP 地址，而不是某台服务器的地址。数据库仍保留在其原有文件夹中。

### SafeKit 能否同时保护使用 Oracle 的应用程序？ {#oracle-application-protection}

可以。请参阅[保护基于 Oracle 的应用程序](#oracle-based-application)。

## 相关页面 {#related-pages}

  * [快速安装指南：Oracle (oracle.safe)](/zh-hans/quick-install/safekit-quick-installation-guide-with-oracle/)
  * [mirror 集群架构：实时复制和故障转移](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server 高可用性](/zh-hans/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [PostgreSQL 高可用性](/zh-hans/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL 高可用性](/zh-hans/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [所有 SafeKit 高可用性解决方案](/zh-hans/solutions/)

Oracle 和 MySQL 是 Oracle 和/或其关联公司的注册商标。

{{%  insert-safekit-4-buttons-zh-hans  %}}