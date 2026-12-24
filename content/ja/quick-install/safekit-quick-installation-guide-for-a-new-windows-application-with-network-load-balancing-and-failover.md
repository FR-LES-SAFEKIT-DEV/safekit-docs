---
title: "SafeKit のインストール：Windows の負荷分散（farm.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-network-load-balancing-and-failover/"
description: "手順ガイド：Windows に SafeKit の farm.safe モジュールを導入し、仮想 IP でアプリケーションのネットワーク負荷分散とフェイルオーバーを実現。"
category: "quick-install"
lang: "ja"
topics: "Windows の高可用性クイックインストールガイド, SafeKit High Availability の制限事項, SafeKit/Windows ソリューションの概要, SafeKit/Windows ソリューション (farm.safe) のインストール, SafeKit/Windows ソリューションのステップバイステップ設定, SafeKit farm ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-of-the-safekit--windows-solution-farmsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "SafeKit による Windows の高可用性：デスクトップアプリケーションを実行する 2 台のサーバーがリアルタイムにレプリケーションし、ユーザーは仮想 IP で接続"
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

# SafeKit のインストール：Windows の負荷分散（farm.safe） {#install-safekit-for-windows-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

手順ガイド：Windows に SafeKit の farm.safe モジュールを導入し、仮想 IP でアプリケーションのネットワーク負荷分散とフェイルオーバーを実現。

</div>

![SafeKit による Windows の高可用性：デスクトップアプリケーションを実行する 2 台のサーバーがリアルタイムにレプリケーションし、ユーザーは仮想 IP で接続](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![SafeKit のインストール：Windows の負荷分散（farm.safe）](/images/ja/safekit-farm-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-ja app="Windows" mod="farm"  %}}
 

## SafeKit/Windows ソリューションの概要 {#overview-of-the-safekit--windows-solution}

ソリューションについては、こちらで説明しています。**💡 [SafeKit オールインワンの Windows ロードバランシング＆高可用性ソフトウェア](</ja/solutions/windows-load-balancing-failover/>)**。

## SafeKit/Windows ソリューション (farm.safe) のインストール {#installation-of-the-safekit--windows-solution-farmsafe}

### 前提条件 {#prerequisites}

  * <span class="notranslate farm-term" translate="no">farm</span> に配置するアプリケーションを、2 つ以上のノード（仮想マシンまたは物理サーバー）にインストールする必要があります。



{{%  insert-safekit-installation-package-windows-ja app="" mod="farm"  %}}
 

注：設定する汎用 **farm.safe** モジュールは、パッケージ内に同梱されています。

## SafeKit/Windows ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-farm-configuration-ja app="Windows" mod="farm"  %}}
 

## SafeKit <span class="notranslate farm-term" translate="no">farm</span> ソリューションのデモンストレーション {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}