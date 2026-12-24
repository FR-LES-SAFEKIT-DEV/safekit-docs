---
title: "Siemens Siveillance Suite 冗余与自动故障转移"
canonical: "https://safekit.eviden.com/zh-hans/solutions/siemens-siveillance-redundancy-high-availability-cluster-active-active/"
description: "Siemens Siveillance 套件高可用性：SafeKit 在两台活动服务器间复制 Hyper-V 虚拟机并自动故障转移。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit：无需 SAN 的双节点 Hyper-V 集群, SafeKit Hyper-V 集群如何工作？, SafeKit 高可用性限制, 比较：SafeKit 与原生 Hyper-V 集群, 视频指南：配置 SafeKit Hyper-V 集群, SafeKit 如何在没有 SAN 的情况下为 Siemens Siveillance 实现高可用性集群？, SafeKit，安全市场公认的解决方案"
hashpart: "safekit-hyperv-tco, safekit-hyperv-ha-how-it-works, safekit-ha-limitations, safekit-hyperv-ha-comparison, videoguide-safekit-hyperv-cluster, safekit-hyperv-ha-cluster, safekit-a-recognized-solution-on-the-security-market"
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
schemaApplications: ["Siemens Siveillance"]
videos:
  - id: "foo6YKg5Dmw"
    name: "SafeKit HA: 5-Minute Hyper-V Cluster Deployment"
    description: "SafeKit demonstration. Deploy and manage a Hyper-V cluster with real-time replication of entire virtual machines and automatic failover.0:00 Deploy and manag..."
    uploadDate: "2026-02-26"
    duration: 315
---

# Siemens Siveillance Suite 冗余与自动故障转移 {#siemens-siveillance-suite-redundancy-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

Siemens Siveillance 套件高可用性：SafeKit 在两台活动服务器间复制 Hyper-V 虚拟机并自动故障转移。

请参阅以下解决方案和配置详情。

</div>

![SafeKit 保护的视频监控室：视频墙和摄像头连接到两台实时复制的冗余服务器](/images/en/safekit-high-availability-solutions-vms.webp)

</div>


{{%  insert-safekit-hyperv-solution-mirror-zh-hans app="Siemens Siveillance"  %}}
 

### 备注 {#notes}

  * 对于 Siveillance VMS 和录像服务器，请使用集成的故障转移机制，而不是 SafeKit。录像机可以在两个物理服务器上的主机级别执行，也可以在两个物理服务器上的 2 个虚拟机中执行（不通过 SafeKit 复制）。
  * **💡 [Siemens Siveillance VMS](</zh-hans/solutions/siemens-siveillance-vms-the-simplest-high-availability-cluster-between-two-redundant-servers/>)** 在应用层还有另一种解决方案，可以在任何基础设施（物理服务器、任何虚拟机管理程序，包括 **VMware** 等）中运行。



{{%  insert-safekit-siemens-license-zh-hans app="Siemens Desigo CC"  %}}

{{%  insert-safekit-security-case-zh-hans  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}