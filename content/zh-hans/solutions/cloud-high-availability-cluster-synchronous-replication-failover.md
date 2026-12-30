---
title: "云端零数据丢失高可用"
canonical: "https://safekit.eviden.com/zh-hans/solutions/cloud-high-availability-cluster-synchronous-replication-failover/"
description: "使用 SafeKit 在任意云中实现高可用性：在两台 Windows 或 Linux VM 间同步复制并自动故障转移，无需云共享磁盘。"
category: "solutions"
lang: "zh-hans"
topics: "适用于 云 的无共享高可用性：无需共享磁盘，零数据丢失, 适用于 云 的 SafeKit mirror 集群如何工作？, SafeKit 高可用性限制, 比较：SafeKit 与原生云 HA/DR 解决方案, 视频指南：配置 SafeKit mirror HA 集群, 常见问题：SafeKit 如何实现适用于 云 的无共享高可用性集群？, 按云服务提供商划分的原生 HA 和 DR 选项"
hashpart: "cloud-ha-limitation, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-ha-dr-options-by-cloud-provider"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "SafeKit 云高可用性：两个云可用区中的两台服务器进行实时复制和故障转移"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Azure Site Recovery", "maker": "Microsoft"}, {"name": "Azure managed disks", "maker": "Microsoft"}, {"name": "AWS Elastic Disaster Recovery", "maker": "Amazon Web Services"}, {"name": "Amazon EBS", "maker": "Amazon Web Services"}, {"name": "Amazon FSx for NetApp ONTAP", "maker": "Amazon Web Services"}, {"name": "Regional Persistent Disk", "maker": "Google"}, {"name": "Google Cloud Backup and DR", "maker": "Google"}, {"name": "Filestore", "maker": "Google"}]
---

# 云端零数据丢失高可用 {#cloud-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

使用 SafeKit 在任意云中实现高可用性：在两台 Windows 或 Linux VM 间同步复制并自动故障转移，无需云共享磁盘。

请参阅以下解决方案和配置详情。

</div>

![SafeKit 云高可用性：两个云可用区中的两台服务器进行实时复制和故障转移](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>


{{%  insert-safekit-solution-mirror-cloud-zh-hans app="Cloud" guide="/zh-hans/quick-install/safekit-quick-installation-guide-in-cloud-with-real-time-replication-and-failover/" img="/images/zh-hans/safekit-cloud-app-1024.svg"  %}}

## 按云服务提供商划分的原生 HA 和 DR 选项 {#native-ha-dr-options-by-cloud-provider}

每个云服务提供商都提供用于灾难恢复和可用区之间数据冗余的原生组件：

需求 | Azure | AWS | Google Cloud  
---|---|---|---  
异步灾难恢复 | Azure Site Recovery | AWS Elastic Disaster Recovery | Backup and DR  
在可用区之间同步复制的磁盘 | Azure ZRS managed disks | Amazon EBS multi-AZ volumes | Regional Persistent Disk, Hyperdisk Balanced High Availability  
跨可用区的文件存储 | Azure Files ZRS, Azure NetApp Files | Amazon FSx for NetApp ONTAP Multi-AZ | Filestore (区域级)  
虚拟 IP | Azure Load Balancer | Network Load Balancer (或路由表) | Internal passthrough Network Load Balancer  

这些组件可以复制数据或迁移 IP 地址，但无法检测应用程序故障。您仍然需要切换磁盘、重启应用程序并重定向虚拟 IP。**SafeKit** 在所有云平台和本地环境中以相同方式完成这三个步骤。请参阅 [Azure](</zh-hans/solutions/azure-high-availability-cluster-synchronous-replication-failover/>)、[AWS](</zh-hans/solutions/aws-high-availability-cluster-synchronous-replication-failover/>) 和 [Google Cloud](</zh-hans/solutions/gcp-high-availability-cluster-synchronous-replication-failover/>) 的专门页面。

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}