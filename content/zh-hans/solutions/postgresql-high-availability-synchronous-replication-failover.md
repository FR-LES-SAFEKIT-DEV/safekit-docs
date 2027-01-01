---
title: "PostgreSQL 零数据丢失高可用"
canonical: "https://safekit.eviden.com/zh-hans/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "SafeKit 实现 PostgreSQL 高可用性：在 2 个节点上对数据库及其应用程序进行同步复制和自动故障转移，无需 Patroni、etcd 或 SAN。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit 在 PostgreSQL 部署中保护什么, postgresql.safe 模块的工作原理, PostgreSQL 故障转移期间会发生什么, PostgreSQL 原生高可用性与 SafeKit, SafeKit 何时不适合 PostgreSQL, PostgreSQL 高可用性常见问题, 相关页面"
hashpart: "safekit-mirror-ha-cluster, postgresql-safe-module, safekit-mirror-cluster, native-postgresql-high-availability-vs-safekit, safekit-ha-limitations, postgresql-ha-faq, related-pages"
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
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "PostgreSQL streaming replication", "maker": "PostgreSQL Global Development Group"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}]
schemaApplications: ["PostgreSQL"]
---

# PostgreSQL 零数据丢失高可用 {#postgresql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit 使用两台服务器组成的 mirror 集群，通过同步复制和自动故障转移保护 PostgreSQL，无需共享存储。

如果一台服务器发生故障，SafeKit 会转移虚拟 IP 地址，并在另一台服务器上重新启动 PostgreSQL。该解决方案适用于 Windows 和 Linux。

</div>

![SafeKit 数据库高可用性：两台数据库服务器进行同步复制和自动故障转移，下方连接应用程序](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![适用于 PostgreSQL 的 SafeKit mirror 集群：虚拟 IP、自动故障转移、自动回切和实时复制](/images/zh-hans/safekit-postgresql-1024.svg "w:512")

## SafeKit 在 PostgreSQL 部署中保护什么 {#safekit-mirror-ha-cluster}

PostgreSQL 以相同的方式安装在两台服务器上。SafeKit 不复制 PostgreSQL 软件，而是复制数据库集簇的**数据目录**（`PGDATA`），其中包含：

  * **数据库**；
  * **预写式日志**（WAL，`pg_wal`）；
  * 存储在数据目录中的配置文件（`postgresql.conf`、`pg_hba.conf`）。

如果使用数据目录之外的表空间，请将其文件夹添加到复制文件夹中。

复制是同步的，并在字节级进行。只有当写入同时落到两台服务器上时才会确认，因此已提交的事务永远不会丢失（RPO = 0）。

客户端通过**虚拟 IP 地址**连接 PostgreSQL。故障转移后，客户端重新连接到同一地址，客户端无需任何更改。

<a class="btn-quick-install" href="/zh-hans/quick-install/safekit-quick-installation-guide-with-postgresql/">⚡ 快速安装指南：PostgreSQL (postgresql.safe) ></a>

## postgresql.safe 模块的工作原理 {#postgresql-safe-module}

**postgresql.safe** 模块是适用于 PostgreSQL 的开箱即用的 SafeKit 配置，提供 Windows 和 Linux 版本。您只需在 SafeKit Web 控制台中设置几个值：

| 设置 | Windows | Linux |
|---|---|---|
| 由 SafeKit 启动的 PostgreSQL 服务（SERVICES 宏） | 默认为 `postgresql-9.5`。输入您的服务名称，例如 `postgresql-x64-16`。 | 默认为 `postgresql`。如果您的 systemd 服务名称不同，请输入该名称。 |
| 开机启动 | SafeKit 将这些服务设置为**手动**。 | SafeKit **禁用**这些服务的开机启动。 |
| 进程检测器 | 监控 `pg_ctl.exe`。 | 监控 `postgresql` systemd 服务的状态。 |
| 虚拟 IP 地址 | 客户端和应用程序连接到该地址，默认端口为 5432。 | 与 Windows 相同。 |
| 复制文件夹 | 数据目录，在 POSTGRESQLDIR 宏中设置（默认为 `C:\Program Files\PostgreSQL\9.5\data\`；请根据您的版本进行修改）。`pg_stat_tmp` 和 `postmaster.pid` 不会被复制。 | 默认为 `/var/lib/pgsql/data`（Red Hat 系列）。`pg_stat_tmp` 不会被复制。在 Debian 和 Ubuntu 上，请输入 `/var/lib/postgresql/<version>/main`，并添加存放配置的 `/etc/postgresql/<version>/main`。 |
| 强制停止 | 如果服务无法停止，`stop_prim` 会删除 `postmaster.pid` 文件并停止剩余的 `postgres` 进程。 | 以标准方式停止服务。 |

如需随 PostgreSQL 一起重新启动其他服务（例如 pgBouncer），请将它们添加到 SERVICES 列表中。

模块的 `start_prim` 和 `stop_prim` 脚本是通用的：按照 SERVICES 列表的顺序启动服务，并按相反顺序停止服务。如果某个服务无法启动，SafeKit 会停止模块并记录错误。您无需编写脚本。如果需要特定的启动或停止顺序，可以在 Web 控制台中自定义 `start_prim` 和 `stop_prim`。

### 保护基于 PostgreSQL 的应用程序 {#postgresql-based-application}

如果您的应用程序使用 PostgreSQL，SafeKit 可以保护整个应用程序，而不仅仅是数据库：

  * **应用程序服务**：将应用程序的服务添加到 SERVICES 列表中，放在 PostgreSQL 服务之后。SafeKit 在 PostgreSQL 之后启动这些服务，在 PostgreSQL 之前停止它们，并将它们与数据库一起进行故障转移。
  * **应用程序文件夹**：除 PostgreSQL 数据库文件夹外，将应用程序的文件夹（文件、配置、文档）添加到复制文件夹中。SafeKit 会像数据库一样同步复制这些文件夹。
  * **应用程序检测器**：为应用程序的每个进程添加一个进程检测器，就像模块中的 `pg_ctl.exe`（Windows）或 `postgresql` 服务（Linux）检测器一样。如需更深入的测试，可在应用程序端口上添加 TCP 检测器，或添加自定义检测器，即您编写的用于测试应用程序的脚本，例如通过 SQL 查询或 HTTP 请求进行测试。当检测器发现故障时，SafeKit 会在同一服务器上重启应用程序，或将其故障转移到另一台服务器。

这是与 PostgreSQL 原生解决方案的一个真正区别。流复制和 Patroni 只保护 PostgreSQL：应用服务器及其服务和文件需要另一套高可用性解决方案。

## PostgreSQL 故障转移期间会发生什么 {#safekit-mirror-cluster}

  1. **正常运行**：PostgreSQL 在主服务器上运行。SafeKit 将对复制文件夹的每一次写入实时复制到备服务器。
  2. **故障**：如果主服务器停止，备服务器会检测到（默认 30 秒）。如果某个 PostgreSQL 进程失败，SafeKit 会先在同一台服务器上重新启动 PostgreSQL。
  3. **故障转移**：备服务器接管虚拟 IP 地址并启动 PostgreSQL 服务。
  4. **恢复**：PostgreSQL 启动并重放预写式日志，就像断电后一样。由于 WAL 是同步复制的，所有已提交的事务都在其中。
  5. **回切**：当第一台服务器恢复后，SafeKit 在后台仅重新同步已修改的数据。在此期间 PostgreSQL 持续运行。

故障转移时间等于检测时间加上 PostgreSQL 启动和恢复的时间。

有关复制、心跳和脑裂保护的详细信息，请参阅 [mirror 集群架构](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)。

## PostgreSQL 原生高可用性与 SafeKit {#native-postgresql-high-availability-vs-safekit}

PostgreSQL 提供原生高可用性选项。在某些情况下，它们是正确的选择，例如需要可读副本、两个以上节点或极短的数据库故障转移时间。如果您希望使用单一的双节点解决方案，同时保护数据库或应用程序及其文件，适用于任何版本且无需共享存储，**SafeKit** 更为简单。

解决方案 | 自动故障转移 | 最低基础架构 | 说明  
---|---|---|---  
PostgreSQL streaming replication | 否：手动或借助外部工具 | 2 台服务器 | 仅数据库  
Patroni | 是 | 2 台数据库服务器 + 3 节点 etcd 集群 | 仅数据库；多个组件（Patroni、etcd、代理）  
SafeKit | 是 | 2 台服务器 | 对整个应用程序进行故障转移：数据库、其他应用程序服务及其数据文件夹；所有版本  

## SafeKit 何时不适合 PostgreSQL {#safekit-ha-limitations}

  * **您需要可读的备用服务器**（热备）用于报表：请使用 PostgreSQL 流复制。使用 SafeKit 时，备服务器上是 PostgreSQL 不会打开的备用副本。
  * **您需要两个以上节点**：请将流复制与 Patroni 结合使用。
  * **两个站点相距很远**：同步复制需要低延迟，通常往返时间低于 5 ms。对于高延迟，请使用异步复制。
  * **数据库非常大**：故障后，在 1 Gb/s 网络上重新同步每 TB 约需 3 小时，在 10 Gb/s 网络上每 TB 约需 1 小时。

另一种方案是使用 [hyperv.safe](/zh-hans/solutions/hyper-v-replication-automatic-failover-load-balancing/)（Windows）或 [kvm.safe](/zh-hans/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)（Linux）模块实现虚拟机级高可用性：PostgreSQL 只需在一台虚拟机中安装一次，SafeKit 复制整个虚拟机并对其进行故障转移。您无需配置 PostgreSQL 的服务、检测器和文件夹：整台服务器按原样受到保护。由于需要重启整个虚拟机，故障转移时间会更长。

所有限制请参阅 [PostgreSQL 快速安装指南](/zh-hans/quick-install/safekit-quick-installation-guide-with-postgresql/#safekit-ha-limitations)。

## PostgreSQL 高可用性常见问题 {#postgresql-ha-faq}

### SafeKit 支持哪些 PostgreSQL 版本？ {#postgresql-versions}

SafeKit 不依赖于 PostgreSQL 版本。它启动 PostgreSQL 服务并复制其数据目录。您只需输入所用版本的服务名称和数据目录。

### 是否需要 Patroni、etcd 或代理？ {#postgresql-no-patroni}

不需要。SafeKit 使用两台服务器提供故障转移、复制和虚拟 IP 地址。无需安装 etcd 集群、第三个节点或连接代理。

### 能否在同一组服务器上保护多个 PostgreSQL 集簇？ {#postgresql-several-clusters}

可以。在 SERVICES 列表中列出每个集簇的服务，并将每个集簇的数据目录添加到复制文件夹中。

### SafeKit 能否同时保护使用 PostgreSQL 的应用程序？ {#postgresql-application-protection}

可以。请参阅[保护基于 PostgreSQL 的应用程序](#postgresql-based-application)。

## 相关页面 {#related-pages}

  * [快速安装指南：PostgreSQL (postgresql.safe)](/zh-hans/quick-install/safekit-quick-installation-guide-with-postgresql/)
  * [mirror 集群架构：实时复制和故障转移](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server 高可用性](/zh-hans/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [MySQL 高可用性](/zh-hans/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [MariaDB 高可用性](/zh-hans/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Firebird 高可用性](/zh-hans/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Oracle 高可用性](/zh-hans/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [所有 SafeKit 高可用性解决方案](/zh-hans/solutions/)

{{%  insert-safekit-4-buttons-zh-hans  %}}