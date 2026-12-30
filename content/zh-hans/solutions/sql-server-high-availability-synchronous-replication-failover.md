---
title: "SQL Server 零数据丢失高可用"
canonical: "https://safekit.eviden.com/zh-hans/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "使用 SafeKit 实现 SQL Server 高可用性：双节点集群，同步复制和自动故障转移，适用于所有版本，无需 SAN。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit 高可用性：主要优势, 适用于 Microsoft SQL Server 的 SafeKit mirror 集群如何工作？, SafeKit 高可用性限制, 比较：SafeKit 与其他集群解决方案, 视频指南：配置 SafeKit mirror 集群, SafeKit 如何在没有 SAN 的情况下为 Microsoft SQL Server 实现高可用性集群？, SQL Server 原生高可用性与 SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-sqlserver-high-availability-vs-safekit"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# SQL Server 零数据丢失高可用 {#sql-server-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

SafeKit 使用两台服务器组成的 Mirror 集群，通过同步复制和自动故障转移保护 Microsoft SQL Server，无需共享存储。

如果一台服务器发生故障，SafeKit 会转移虚拟 IP 地址，并在另一台服务器上重新启动 SQL Server。该解决方案适用于所有 SQL Server 版本。

</div>

![SafeKit 数据库高可用性：两台数据库服务器进行同步复制和自动故障转移，下方连接应用程序](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-zh-hans app="Microsoft SQL Server" guide="/zh-hans/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/" img="/images/zh-hans/safekit-sql-server-6-1024.svg"  %}}

## SQL Server 原生高可用性与 SafeKit {#native-sqlserver-high-availability-vs-safekit}

SQL Server 提供原生高可用性选项。在某些情况下，它们是正确的选择，例如需要可读副本、两个以上节点或极短的数据库故障转移时间。如果您希望使用单一的双节点解决方案，同时保护数据库或应用程序及其文件，适用于任何版本且无需共享存储，**SafeKit** 更为简单。

解决方案 | 自动故障转移 | 最低基础架构 | 说明  
---|---|---|---  
SQL Server Always On availability groups | 是 | 2 台服务器 + 仲裁见证 | Enterprise Edition（Standard Edition 中为基本可用性组：每组一个数据库）  
SQL Server Always On failover cluster instances | 是 | 2 台服务器 + 仲裁见证 | 共享存储  
SafeKit | 是 | 2 台服务器 | 对整个应用程序进行故障转移：数据库、其他应用程序服务及其数据文件夹；所有版本  

了解更多：[SafeKit，适用于 SQL Server Express 和 Standard 的 Always On 替代方案](</zh-hans/best-practises/alternative-always-on-sql-server-express-standard-editions/>)。

Microsoft 和 SQL Server 是 Microsoft 集团的商标。

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}