---
title: "安装 SafeKit：Azure 负载均衡（farm.safe）"
canonical: "https://safekit.eviden.com/zh-hans/quick-install/safekit-quick-installation-guide-in-azure-with-network-load-balancing-and-failover/"
description: "分步指南：在 Azure 中安装 SafeKit farm.safe 模块，为 Azure 负载均衡器检查应用健康状态并处理故障转移。"
category: "quick-install"
lang: "zh-hans"
topics: "Azure 高可用性快速安装指南, SafeKit 高可用性限制, SafeKit/Azure 解决方案概述, 在 Windows 和 Linux 上安装 SafeKit/Azure 解决方案 (farm.safe), SafeKit/Azure 解决方案的分步配置, SafeKit farm 解决方案演示"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-solution, installation-of-the-safekit--azure-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--azure-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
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

# 安装 SafeKit：Azure 负载均衡（farm.safe） {#install-safekit-for-azure-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

分步指南：在 Azure 中安装 SafeKit farm.safe 模块，为 Azure 负载均衡器检查应用健康状态并处理故障转移。

请按照以下步骤为您的云环境配置 SafeKit。

</div>

![SafeKit 云高可用性：两个云可用区中的两台服务器进行实时复制和故障转移](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![安装 SafeKit：Azure 负载均衡（farm.safe）](/images/zh-hans/safekit-farm-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-zh-hans app="Azure" mod="farm"  %}}
 

## SafeKit/Azure 解决方案概述 {#overview-of-the-safekit--azure-solution}

解决方案在此处介绍：**💡 [SafeKit：Microsoft Azure 负载均衡和应用程序高可用性 <span class="notranslate farm-term" translate="no">farm</span> 集群](</zh-hans/solutions/azure-load-balancing-cluster-failover/>)**。

## 在 Windows 和 Linux 上安装 SafeKit/Azure 解决方案 (farm.safe) {#installation-of-the-safekit--azure-solution-on-windows-and-linux-farmsafe}

### Microsoft Azure 负载均衡器的配置 {#configuration-of-the-microsoft-azure-load-balancer}

必须为负载均衡器配置虚拟 IP 地址。  
并且必须将负载均衡器配置为定期向节点发送运行状况数据包。  
为此，SafeKit 提供了一个在节点内部运行的健康检查，

  * 当 <span class="notranslate farm-term" translate="no">farm</span> 模块状态为 UP（绿色）时，返回 OK
  * 在所有其他状态下返回 NOT FOUND


您必须使用以下配置来配置 Microsoft Azure 负载均衡器：

  * HTTP 协议
  * 端口 9010，SafeKit Web 服务器端口
  * URL /var/modules/farm/ready.txt（如果 <span class="notranslate farm-term" translate="no">farm</span> 是您稍后将部署的模块名称）


有关详细信息，请参阅[Microsoft Azure 负载均衡器的配置](<https://learn.microsoft.com/en-us/azure/load-balancer/>)。 


⚠️ 请勿在下面的分步配置中的步骤 4 中配置虚拟 IP 地址和负载平衡规则。虚拟 IP 地址和负载平衡规则已在 Microsoft Azure 负载均衡器中设置。仅在本地配置中，在步骤 4 中设置虚拟 IP 和负载平衡规则才有用。

### Microsoft Azure 网络安全配置 {#configuration-of-the-microsoft-azure-network-security}

必须将网络安全配置为启用以下协议和端口的通信：

  * UDP - 4800 用于 safeadmin 服务（SafeKit 节点之间）
  * UDP - 4803 用于 <span class="notranslate farm-term" translate="no">farm</span> 模块内部的心跳（SafeKit 节点之间）
  * TCP – 9010 用于负载均衡器健康检查和以 http 模式运行的 SafeKit Web 控制台
  * TCP – 9001 用于为控制台配置 https 模式
  * TCP – 9453，用于在 https 模式下运行的 SafeKit Web 控制台



{{%  insert-safekit-installation-package-windows-zh-hans app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-zh-hans app="" mod="mirror"  %}}
 

注意：您将要配置的通用 **farm.safe** 模块包含在软件包中。

## SafeKit/Azure 解决方案的分步配置 {#step-by-step-configuration-of-the-safekit--azure-solution}


{{%  insert-safekit-82-farm-configuration-zh-hans app="" mod="farm"  %}}
 

## SafeKit <span class="notranslate farm-term" translate="no">farm</span> 解决方案演示 {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-zh-hans  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}