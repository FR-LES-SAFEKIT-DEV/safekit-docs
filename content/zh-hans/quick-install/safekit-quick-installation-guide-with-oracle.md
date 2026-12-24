---
title: "安装 SafeKit：Oracle 高可用（oracle.safe）"
canonical: "https://safekit.eviden.com/zh-hans/quick-install/safekit-quick-installation-guide-with-oracle/"
description: "分步指南：安装 SafeKit oracle.safe 模块，在 Windows 或 Linux 上实现 Oracle 数据库的实时复制和自动故障转移。"
category: "quick-install"
lang: "zh-hans"
topics: "Oracle 高可用性快速安装指南, SafeKit 高可用性限制, SafeKit/Oracle 解决方案概述, 在 Windows 和 Linux 上安装 SafeKit/Oracle 解决方案 (oracle.safe), SafeKit/Oracle 解决方案的分步配置, SafeKit mirror 解决方案演示"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--oracle-solution, installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe, step-by-step-configuration-of-the-safekit--oracle-solution, demonstration-of-the-safekit-mirror-solution"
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

# 安装 SafeKit：Oracle 高可用（oracle.safe） {#install-safekit-for-oracle-high-availability-oraclesafe}

<div class="hero">

<div class="hero-copy">

本指南介绍如何安装和配置 SafeKit 的 oracle.safe 模块，通过同步复制和自动故障转移保护 Oracle。

请按照以下步骤设置由两台服务器组成的 Mirror 集群，无需共享存储。

</div>

![SafeKit 数据库高可用性：两台数据库服务器进行同步复制和自动故障转移，下方连接应用程序](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![安装 SafeKit：Oracle 高可用（oracle.safe）](/images/zh-hans/safekit-oracle-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-zh-hans app="Oracle" mod="oracle"  %}}
 

## SafeKit/Oracle 解决方案概述 {#overview-of-the-safekit--oracle-solution}

解决方案在此处介绍：**💡 [最简单的 Oracle 高可用性：2 节点同步复制和故障转移](</zh-hans/solutions/oracle-high-availability-synchronous-replication-failover/>)**。

## 在 Windows 和 Linux 上安装 SafeKit/Oracle 解决方案 (oracle.safe) {#installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe}

### 先决条件 {#prerequisites}

  * 您需要在 2 个节点（虚拟机或物理服务器）上安装 Oracle。



{{%  insert-safekit-installation-package-windows-zh-hans app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-windows-zh-hans app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-installation-package-linux-zh-hans app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-linux-zh-hans app="Oracle" mod="oracle"  %}}
 

## SafeKit/Oracle 解决方案的分步配置 {#step-by-step-configuration-of-the-safekit--oracle-solution}


{{%  insert-safekit-82-configuration-zh-hans app="Oracle" mod="oracle"  %}}
 

## SafeKit mirror 解决方案演示 {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-zh-hans  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}