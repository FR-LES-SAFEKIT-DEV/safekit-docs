---
title: "Google Cloud 负载均衡与自动故障转移"
canonical: "https://safekit.eviden.com/zh-hans/solutions/gcp-load-balancing-cluster-failover/"
description: "Google Cloud 中的 SafeKit farm 集群：为 GCP 负载均衡器提供应用健康检查，在 Windows 或 Linux 上自动重启并故障转移。"
category: "solutions"
lang: "zh-hans"
topics: "具备应用监控和自我修复功能的云负载均衡器, SafeKit farm 集群在云中如何工作？, 比较：本地部署与云中的 SafeKit farm 集群, 视频指南：配置 SafeKit Farm NLB 集群, 常见问题：SafeKit 如何实现适用于 GCP 的网络负载均衡？"
hashpart: "cloud-load-balancer-self-healing, safekit-farm-cluster, safekit-farm-ha-comparison, videoguide-safekit-farm-cluster, safekit-farm-ha-cluster"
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
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Deploying High-Availability Farm Clusters"
    description: "In this demonstration, we will show how SafeKit implements a farm cluster with network load balancing and automatic failover.0:00 Deploy and manage a farm cl..."
    uploadDate: "2026-02-26"
    duration: 304
---

# Google Cloud 负载均衡与自动故障转移 {#google-cloud-load-balancing-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

Google Cloud 中的 SafeKit farm 集群：为 GCP 负载均衡器提供应用健康检查，在 Windows 或 Linux 上自动重启并故障转移。

请参阅以下解决方案和配置详情。

</div>

![SafeKit 云高可用性：两个云可用区中的两台服务器进行实时复制和故障转移](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>


{{%  insert-safekit-solution-farm-cloud-zh-hans app="GCP" guide="/zh-hans/quick-install/safekit-quick-installation-guide-in-gcp-with-network-load-balancing-and-failover/" img="/images/zh-hans/safekit-farm-gcp-app-1024.svg"  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}