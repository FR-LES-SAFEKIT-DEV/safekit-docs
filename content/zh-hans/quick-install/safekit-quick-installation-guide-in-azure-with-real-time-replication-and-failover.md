---
title: "安装 SafeKit：Azure 高可用（mirror.safe）"
canonical: "https://safekit.eviden.com/zh-hans/quick-install/safekit-quick-installation-guide-in-azure-with-real-time-replication-and-failover/"
description: "分步指南：在 Azure 中安装 SafeKit mirror.safe 模块，在两台 Windows 或 Linux 虚拟机间实现实时复制和故障转移。"
category: "quick-install"
lang: "zh-hans"
topics: "Azure 高可用性快速安装指南, SafeKit 高可用性限制, SafeKit/Azure mirror 解决方案概述, 在 Windows 和 Linux 上安装 SafeKit/Azure mirror 解决方案 (mirror.safe), SafeKit/Azure mirror 解决方案的分步配置, SafeKit mirror 解决方案演示"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-mirror-solution, installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--azure-mirror-solution, demonstration-of-the-safekit-mirror-solution"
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
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# 安装 SafeKit：Azure 高可用（mirror.safe） {#install-safekit-for-azure-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

分步指南：在 Azure 中安装 SafeKit mirror.safe 模块，在两台 Windows 或 Linux 虚拟机间实现实时复制和故障转移。

请按照以下步骤为您的云环境配置 SafeKit。

</div>

![SafeKit 云高可用性：两个云可用区中的两台服务器进行实时复制和故障转移](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![安装 SafeKit：Azure 高可用（mirror.safe）](/images/zh-hans/safekit-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-zh-hans app="Azure" mod="mirror"  %}}
 

## SafeKit/Azure mirror 解决方案概述 {#overview-of-the-safekit--azure-mirror-solution}

解决方案在此处描述：**💡 [Microsoft Azure 高可用性：SafeKit 同步复制和故障转移](</zh-hans/solutions/azure-high-availability-cluster-synchronous-replication-failover/>)**。

## 在 Windows 和 Linux 上安装 SafeKit/Azure mirror 解决方案 (mirror.safe) {#installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe}

### Microsoft Azure 负载均衡器的配置 {#configuration-of-the-microsoft-azure-load-balancer}

如果您想实现虚拟 IP 地址，则必须配置负载均衡器。  
并且必须将负载均衡器配置为定期向节点发送运行状况数据包。  
为此，SafeKit 提供了一个在节点内部运行的健康检查，

  * 当 mirror 模块状态为 PRIM（绿色）或 ALONE（绿色）时，返回 OK
  * 在所有其他状态下返回 NOT FOUND


您必须使用以下配置来配置 Microsoft Azure 负载均衡器：

  * HTTP 协议
  * 端口 9010，SafeKit Web 服务器端口
  * URL /var/modules/mirror/ready.txt（如果 mirror 是您稍后要部署的模块名称）


有关详细信息，请参阅[Microsoft Azure 负载均衡器的配置](<https://learn.microsoft.com/en-us/azure/load-balancer/>)。 


⚠️ 请勿在下面的分步配置中的步骤 4 中配置虚拟 IP 地址。虚拟 IP 地址已在 Microsoft Azure 负载均衡器中设置。仅在本地配置中，步骤 4 中设置虚拟 IP 才有用。

### Microsoft Azure 网络安全配置 {#configuration-of-the-microsoft-azure-network-security}

必须将网络安全配置为启用以下协议和端口的通信：

  * UDP - 4800 用于 safeadmin 服务（SafeKit 节点之间）
  * UDP - 8888，用于模块心跳（SafeKit 节点之间）
  * TCP – 5600 用于模块实时文件复制（SafeKit 节点之间）
  * TCP – 9010 用于负载均衡器健康检查和以 http 模式运行的 SafeKit Web 控制台
  * TCP – 9001 用于为控制台配置 https 模式
  * TCP – 9453，用于在 https 模式下运行的 SafeKit Web 控制台



{{%  insert-safekit-installation-package-windows-zh-hans app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-zh-hans app="" mod="mirror"  %}}
 

注意：您将要配置的通用 **mirror.safe** 模块包含在软件包中。

## SafeKit/Azure mirror 解决方案的分步配置 {#step-by-step-configuration-of-the-safekit--azure-mirror-solution}


{{%  insert-safekit-82-configuration-zh-hans app="Windows" mod="mirror"  %}}
 

## SafeKit mirror 解决方案演示 {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-zh-hans  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}