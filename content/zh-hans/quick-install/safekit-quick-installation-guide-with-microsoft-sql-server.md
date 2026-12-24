---
title: "安装 SafeKit：SQL Server 高可用（sqlserver.safe）"
canonical: "https://safekit.eviden.com/zh-hans/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/"
description: "分步指南：安装 SafeKit sqlserver.safe 模块，在两台服务器上实现 Microsoft SQL Server 的实时复制和自动故障转移。"
category: "quick-install"
lang: "zh-hans"
topics: "Microsoft SQL Server 高可用性快速安装指南, SafeKit 高可用性限制, SafeKit/Microsoft SQL Server 解决方案概述, 在 Windows 上安装 SafeKit/Microsoft SQL Server 解决方案 (sqlserver.safe), SafeKit/Microsoft SQL Server 解决方案的分步配置, SafeKit mirror 解决方案演示"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--microsoft-sql-server-solution, installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe, step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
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
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# 安装 SafeKit：SQL Server 高可用（sqlserver.safe） {#install-safekit-for-sql-server-high-availability-sqlserversafe}

<div class="hero">

<div class="hero-copy">

本指南介绍如何安装和配置 SafeKit 的 sqlserver.safe 模块，通过同步复制和自动故障转移保护 Microsoft SQL Server。

请按照以下步骤设置由两台服务器组成的 Mirror 集群，无需共享存储。

</div>

![SafeKit 数据库高可用性：两台数据库服务器进行同步复制和自动故障转移，下方连接应用程序](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![安装 SafeKit：SQL Server 高可用（sqlserver.safe）](/images/zh-hans/safekit-sql-server-6-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-zh-hans app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## SafeKit/Microsoft SQL Server 解决方案概述 {#overview-of-the-safekit--microsoft-sql-server-solution}

有关解决方案的详细概述，请参阅 **💡 [最简单的 Microsoft SQL Server 高可用性：2 节点同步复制和故障转移](</zh-hans/solutions/sql-server-high-availability-synchronous-replication-failover/>)**。

## 在 Windows 上安装 SafeKit/Microsoft SQL Server 解决方案 (sqlserver.safe) {#installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe}

### 先决条件 {#prerequisites}

  * 您需要在 2 个节点（虚拟机或物理服务器）上安装 Microsoft SQL Server。
  * SafeKit 可与所有版本的 SQL 配合使用，包括 SQL Express。


  * [SQL 系统数据库](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/system-databases>)（如 master.mdf 和 mastlog.ldf）必须位于两个节点上的同一目录中。这些目录将在分步配置的第 4 步中配置为复制。
  * SQL 也必须安装在两个节点的文件系统的同一位置，因为只读[SQL 资源数据库](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/resource-database>)位于二进制文件中，并且是故障转移所必需的。此数据库不需要复制。
  * SQL 用户数据库（.mdf 和 .ldf）必须位于两个节点上的同一目录中。这些目录将在分步配置的步骤 4 中配置为复制。



{{%  insert-safekit-installation-package-windows-zh-hans app="Microsoft SQL Server" mod="sqlserver"  %}}

{{%  insert-safekit-82-installation-module-windows-zh-hans app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## SafeKit/Microsoft SQL Server 解决方案的分步配置 {#step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution}


{{%  insert-safekit-82-configuration-zh-hans app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## SafeKit mirror 解决方案演示 {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-zh-hans  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}