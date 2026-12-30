---
title: "Azure 负载均衡与自动故障转移"
canonical: "https://safekit.eviden.com/zh-hans/solutions/azure-load-balancing-cluster-failover/"
description: "Azure 中的 SafeKit farm 集群：Azure 负载均衡器的应用程序运行状况检查、自动重启和故障转移。"
category: "solutions"
lang: "zh-hans"
topics: "具备应用监控和自我修复功能的云负载均衡器, SafeKit farm 集群在云中如何工作？, 比较：本地部署与云中的 SafeKit farm 集群, 视频指南：配置 SafeKit Farm NLB 集群, 常见问题：SafeKit 如何实现适用于 Azure 的网络负载均衡？"
hashpart: "cloud-load-balancer-self-healing, safekit-farm-cluster, safekit-farm-ha-comparison, videoguide-safekit-farm-cluster, safekit-farm-ha-cluster"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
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
schemaMentions: [{"name": "Azure Load Balancer", "maker": "Microsoft"}, {"name": "Azure Virtual Machine Scale Sets", "maker": "Microsoft"}]
---

# Azure 负载均衡与自动故障转移 {#azure-load-balancing-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

Azure 中的 SafeKit farm 集群：为 Azure 负载均衡器提供应用健康检查，在 Windows 或 Linux 上自动重启并故障转移您的应用。

请参阅以下解决方案和配置详情。

</div>

![SafeKit 云高可用性：两个云可用区中的两台服务器进行实时复制和故障转移](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>


{{%  insert-safekit-solution-farm-cloud-zh-hans app="Azure" guide="/zh-hans/quick-install/safekit-quick-installation-guide-in-azure-with-network-load-balancing-and-failover/" img="/images/zh-hans/safekit-farm-azure-app-1024.svg"  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}