---
title: "Siemens Siveillance VMS 冗余与自动故障转移"
canonical: "https://safekit.eviden.com/zh-hans/solutions/siemens-siveillance-vms-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "使用 SafeKit 实现 Siemens Siveillance VMS 高可用性：SiveillanceVMS.safe 模块在两台服务器上提供实时复制和故障转移。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit 快速安装指南，适用于 Siemens Siveillance VMS 和 SQL（SiveillanceVMS.safe mirror 模块）, SafeKit 高可用性：主要优势, 适用于 Milestone XProtect 的 SafeKit mirror 集群如何工作？, SafeKit 高可用性限制, 比较：SafeKit 与其他集群解决方案, 视频指南：配置 SafeKit mirror 集群, SafeKit 如何在没有 SAN 的情况下为 Milestone XProtect 实现高可用性集群？"
hashpart: "safekit-quick-installation-guide-with-siemens-siveillance-vms-and-sql-siveillancevmssafe-mirror-module, safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "SafeKit 保护的视频监控室：视频墙和摄像头连接到两台实时复制的冗余服务器"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Siemens Siveillance VMS"]
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# Siemens Siveillance VMS 冗余与自动故障转移 {#siemens-siveillance-vms-redundancy-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

使用 SafeKit 实现 Siemens Siveillance VMS 高可用性：SiveillanceVMS.safe 模块在两台服务器上提供实时复制和故障转移。

请参阅以下解决方案和配置详情。

</div>

![SafeKit 保护的视频监控室：视频墙和摄像头连接到两台实时复制的冗余服务器](/images/en/safekit-high-availability-solutions-vms.webp)

</div>

## SafeKit 快速安装指南，适用于 Siemens Siveillance VMS 和 SQL（SiveillanceVMS.safe mirror 模块） {#safekit-quick-installation-guide-with-siemens-siveillance-vms-and-sql-siveillancevmssafe-mirror-module}

**下载 SiveillanceVMS.safe 模块，然后转到 💡 [Milestone 安装，](</zh-hans/solutions/milestone-xprotect-corporate-high-availability-synchronous-replication-failover/>)在说明中将 milestone.safe 替换为 SiveillanceVMS.safe**。

<a class="btn-download" href="/downloads/version-82/modules_windows/SiveillanceVMS.safe" download="SiveillanceVMS.safe">Siemens Siveillance VMS 模块 ></a> 


{{%  insert-safekit-solution-mirror-2-zh-hans app="Milestone XProtect" guide="/zh-hans/quick-install/safekit-quick-installation-guide-with-milestone-xprotect-management-server/" img="/images/zh-hans/safekit-milestone-xprotect-1024.svg"  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}