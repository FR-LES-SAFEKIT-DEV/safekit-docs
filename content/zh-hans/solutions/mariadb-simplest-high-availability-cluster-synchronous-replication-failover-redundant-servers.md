---
title: "MariaDB 零数据丢失高可用"
canonical: "https://safekit.eviden.com/zh-hans/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "使用 SafeKit 实现 MariaDB 高可用性：双节点集群，同步复制和自动故障转移，支持 Windows 或 Linux，无需 SAN。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit 高可用性：主要优势, 适用于 MariaDB 的 SafeKit mirror 集群如何工作？, SafeKit 高可用性限制, 比较：SafeKit 与其他集群解决方案, 视频指南：配置 SafeKit mirror 集群, SafeKit 如何在没有 SAN 的情况下为 MariaDB 实现高可用性集群？, MariaDB 原生高可用性与 SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-mariadb-high-availability-vs-safekit"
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
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# MariaDB 零数据丢失高可用 {#mariadb-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

SafeKit 使用两台服务器组成的 Mirror 集群，通过同步复制和自动故障转移保护 MariaDB，无需共享存储。

如果一台服务器发生故障，SafeKit 会转移虚拟 IP 地址，并在另一台服务器上重新启动 MariaDB。该解决方案适用于 Windows 和 Linux。

</div>

![SafeKit 数据库高可用性：两台数据库服务器进行同步复制和自动故障转移，下方连接应用程序](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-zh-hans app="MariaDB" guide="/zh-hans/quick-install/safekit-quick-installation-guide-with-mariadb/" img="/images/zh-hans/safekit-mariadb-1024.svg"  %}}

## MariaDB 原生高可用性与 SafeKit {#native-mariadb-high-availability-vs-safekit}

MariaDB 提供原生高可用性选项。在某些情况下，它们是正确的选择，例如需要可读副本、两个以上节点或极短的数据库故障转移时间。如果您希望使用单一的双节点解决方案，同时保护数据库或应用程序及其文件，适用于任何版本且无需共享存储，**SafeKit** 更为简单。

解决方案 | 自动故障转移 | 最低基础架构 | 说明  
---|---|---|---  
MariaDB replication + MaxScale | 是，需要 MariaDB MaxScale | 2 台服务器 + MaxScale | 仅数据库  
MariaDB Galera Cluster | 是 | 3 台服务器 | 仅数据库；多主  
SafeKit | 是 | 2 台服务器 | 对整个应用程序进行故障转移：数据库、其他应用程序服务及其数据文件夹；所有版本  

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}