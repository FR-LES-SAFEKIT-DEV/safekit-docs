---
title: "安装 SafeKit：Apache 负载均衡（apachefarm.safe）"
canonical: "https://safekit.eviden.com/zh-hans/quick-install/safekit-quick-installation-guide-with-network-load-balancing-and-failover/"
description: "分步指南：在 Windows 或 Linux 上安装 SafeKit apache_farm.safe 模块，实现 Apache Web 服务器的网络负载均衡和故障转移。"
category: "quick-install"
lang: "zh-hans"
topics: "Apache 高可用性快速安装指南, SafeKit 高可用性限制, SafeKit/Apache 解决方案概述, 在 Windows 和 Linux 上安装 SafeKit/Apache 解决方案 (apachefarm.safe), SafeKit/Apache 解决方案的分步配置, SafeKit farm 解决方案演示"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--apache-solution, installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe, step-by-step-configuration-of-the-safekit--apache-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "SafeKit Web 服务器农场：互联网流量在四台 Web 服务器之间进行负载均衡，为各种设备上的用户提供服务"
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

# 安装 SafeKit：Apache 负载均衡（apache_farm.safe） {#install-safekit-for-apache-load-balancing-apache_farmsafe}

<div class="hero">

<div class="hero-copy">

分步指南：在 Windows 或 Linux 上安装 SafeKit apache_farm.safe 模块，实现 Apache Web 服务器的网络负载均衡和故障转移。

</div>

![SafeKit Web 服务器农场：互联网流量在四台 Web 服务器之间进行负载均衡，为各种设备上的用户提供服务](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![安装 SafeKit：Apache 负载均衡（apachefarm.safe）](/images/zh-hans/safekit-farm-apache-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-zh-hans app="Apache" mod="apache_farm"  %}}
 

## SafeKit/Apache 解决方案概述 {#overview-of-the-safekit--apache-solution}

解决方案在此处介绍：**💡 [SafeKit：一体化 Apache 负载均衡和高可用性软件](</zh-hans/solutions/apache-load-balancing-failover-2/>)**。

## 在 Windows 和 Linux 上安装 SafeKit/Apache 解决方案 (apache_farm.safe) {#installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe}

### 先决条件 {#prerequisites}

  * 您需要在 2 个或更多节点（虚拟机或物理服务器）上安装 Apache。



{{%  insert-safekit-installation-package-windows-zh-hans app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-zh-hans app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-installation-package-linux-zh-hans app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-linux-zh-hans app="Apache" mod="apache_farm"  %}}
 

## SafeKit/Apache 解决方案的分步配置 {#step-by-step-configuration-of-the-safekit--apache-solution}


{{%  insert-safekit-82-farm-configuration-zh-hans app="Apache" mod="apache_farm"  %}}
 

## SafeKit <span class="notranslate farm-term" translate="no">farm</span> 解决方案演示 {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-zh-hans  %}}

{{%  insert-safekit-hub-zh-hans app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}