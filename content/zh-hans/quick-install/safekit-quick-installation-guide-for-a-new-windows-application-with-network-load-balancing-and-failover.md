---
title: "安装 SafeKit：Windows 负载均衡（farm.safe）"
canonical: "https://safekit.eviden.com/zh-hans/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-network-load-balancing-and-failover/"
description: "分步指南：在 Windows 上安装 SafeKit farm.safe 模块，基于虚拟 IP 为您的应用实现网络负载均衡和故障转移。"
category: "quick-install"
lang: "zh-hans"
topics: "Windows 高可用性快速安装指南, SafeKit 高可用性限制, SafeKit/Windows 解决方案概述, 安装 SafeKit/Windows 解决方案 (farm.safe), SafeKit/Windows 解决方案的分步配置, SafeKit farm 解决方案演示"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-of-the-safekit--windows-solution-farmsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "SafeKit Windows 高可用性：两台服务器运行桌面应用程序并实时复制，用户通过虚拟 IP 连接"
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

# 安装 SafeKit：Windows 负载均衡（farm.safe） {#install-safekit-for-windows-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

分步指南：在 Windows 上安装 SafeKit farm.safe 模块，基于虚拟 IP 为您的应用实现网络负载均衡和故障转移。

</div>

![SafeKit Windows 高可用性：两台服务器运行桌面应用程序并实时复制，用户通过虚拟 IP 连接](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![安装 SafeKit：Windows 负载均衡（farm.safe）](/images/zh-hans/safekit-farm-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-zh-hans app="Windows" mod="farm"  %}}
 

## SafeKit/Windows 解决方案概述 {#overview-of-the-safekit--windows-solution}

解决方案在此处介绍：**💡 [SafeKit：一体化 Windows 负载均衡和高可用性软件](</zh-hans/solutions/windows-load-balancing-failover/>)**。

## 安装 SafeKit/Windows 解决方案 (farm.safe) {#installation-of-the-safekit--windows-solution-farmsafe}

### 先决条件 {#prerequisites}

  * 您需要将要部署到 <span class="notranslate farm-term" translate="no">farm</span> 中的应用程序安装在 2 个或更多节点（虚拟机或物理服务器）上。



{{%  insert-safekit-installation-package-windows-zh-hans app="" mod="farm"  %}}
 

注意：您将要配置的通用 **farm.safe** 模块包含在软件包中。

## SafeKit/Windows 解决方案的分步配置 {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-farm-configuration-zh-hans app="Windows" mod="farm"  %}}
 

## SafeKit <span class="notranslate farm-term" translate="no">farm</span> 解决方案演示 {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-zh-hans  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}