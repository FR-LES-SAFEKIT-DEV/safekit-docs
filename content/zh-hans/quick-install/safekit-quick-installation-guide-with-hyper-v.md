---
title: "安装 SafeKit：Hyper-V 高可用（hyperv.safe）"
canonical: "https://safekit.eviden.com/zh-hans/quick-install/safekit-quick-installation-guide-with-hyper-v/"
description: "分步指南：安装 SafeKit hyperv.safe 模块，实现虚拟机级别的可用性，并支持 Hyper-V 虚拟机复制和故障转移。"
category: "quick-install"
lang: "zh-hans"
topics: "Hyper-V 高可用性快速安装指南, SafeKit 高可用性限制, SafeKit/Hyper-V 解决方案概述, 在 Windows 上安装 SafeKit/Hyper-V 解决方案 (hyperv.safe), SafeKit/Hyper-V 解决方案的分步配置, SafeKit/Hyper-V 解决方案演示"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--hyper-v-solution, installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe, step-by-step-configuration-of-the-safekit--hyper-v-solution, demonstration-of-the-safekit--hyper-v-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "SafeKit 虚拟机高可用性：虚拟机在两台虚拟机管理程序主机之间复制，故障后在第二台主机上重新启动"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# 安装 SafeKit：Hyper-V 高可用（hyperv.safe） {#install-safekit-for-hyper-v-high-availability-hypervsafe}

<div class="hero">

<div class="hero-copy">

分步指南：安装 SafeKit hyperv.safe 模块实现虚拟机级高可用性，在两台服务器间复制 Hyper-V VM 并故障转移。

</div>

![SafeKit 虚拟机高可用性：虚拟机在两台虚拟机管理程序主机之间复制，故障后在第二台主机上重新启动](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![安装 SafeKit：Hyper-V 高可用（hyperv.safe）](/images/zh-hans/safekit-vm-repli-720-720-install.svg "w:512")

要在主动-主动集群中运行多个虚拟机，请以不同的名称多次部署 **hyperv.safe** 模块，每个虚拟机使用一个模块。对每个模块按虚拟机名称各应用一次本安装指南。然后，您可以为每个模块选择主服务器，以在两台服务器之间分配负载。

![SafeKit Hyper-V 主动-主动集群：虚拟机 1 在服务器 1 上为主，虚拟机 2 在服务器 2 上为主，各自实时复制到另一台服务器](/images/zh-hans/safekit-hyperv-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-zh-hans app="Hyper-V" mod="hyperv"  %}}
 

## SafeKit/Hyper-V 解决方案概述 {#overview-of-the-safekit--hyper-v-solution}

解决方案在此处介绍：**💡 [无共享存储 (SAN) 的简单 Hyper-V 高可用性](</zh-hans/solutions/hyper-v-replication-automatic-failover-load-balancing/>)**

## 在 Windows 上安装 SafeKit/Hyper-V 解决方案 (hyperv.safe) {#installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe}

### 先决条件 {#prerequisites}

  * Hyper-V 角色安装在 2 个 Windows 节点上（免费嵌入所有 Windows 版本中，包括 Windows PC 版）。
  * 安装在一个或多个虚拟机中的关键应用程序。
  * 每个 Hyper-V 主机最多可运行 32 台虚拟机。
  * 复制数据的总量限制在几 TB 以内，超出此范围，重新同步所需的时间将变得非常长。
  * 节点之间的最小互连速度为 1Gb/s（建议使用 10Gb/s 以实现更快的重新同步）。
  * IP 故障转移要求两个节点位于同一 LAN 或扩展 LAN (L2) 上 — 不支持路由 L3 网络（🛠️ [云负载均衡器](</zh-hans/resources/safekit-user-guide-82/#Cloud>)除外）。



{{%  insert-safekit-siemens-license-zh-hans  %}}

{{%  insert-safekit-installation-package-windows-zh-hans app="Hyper-V" mod="hyperv"  %}}

{{%  insert-safekit-82-installation-module-windows-zh-hans app="Hyper-V" mod="hyperv"  %}}
 

## SafeKit/Hyper-V 解决方案的分步配置 {#step-by-step-configuration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-82-hyper-v-configuration-zh-hans app="Hyper-V" mod="hyperv"  %}}
 

## SafeKit/Hyper-V 解决方案演示 {#demonstration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-hyperv-video-zh-hans  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}