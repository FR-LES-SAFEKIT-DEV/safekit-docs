---
title: "SafeKit のインストール：Linux の負荷分散（farm.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-network-load-balancing-and-failover/"
description: "手順ガイド：Linux に SafeKit の farm.safe モジュールを導入し、仮想 IP でアプリケーションのネットワーク負荷分散とフェイルオーバーを実現。"
category: "quick-install"
lang: "ja"
topics: "Linux の高可用性クイックインストールガイド, SafeKit High Availability の制限事項, SafeKit/Linux ソリューションの概要, SafeKit/Linux ソリューション (farm.safe) のインストール, SafeKit/Linux ソリューションのステップバイステップ設定, SafeKit farm ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--linux-solution, installation-of-the-safekit--linux-solution-farmsafe, step-by-step-configuration-of-the-safekit--linux-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "SafeKit による Linux の高可用性：コマンドラインアプリケーションを実行する 2 台のサーバーがリアルタイムにレプリケーションし、ユーザーは仮想 IP で接続"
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

# SafeKit のインストール：Linux の負荷分散（farm.safe） {#install-safekit-for-linux-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

手順ガイド：Linux に SafeKit の farm.safe モジュールを導入し、仮想 IP でアプリケーションのネットワーク負荷分散とフェイルオーバーを実現。

</div>

![SafeKit による Linux の高可用性：コマンドラインアプリケーションを実行する 2 台のサーバーがリアルタイムにレプリケーションし、ユーザーは仮想 IP で接続](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![SafeKit のインストール：Linux の負荷分散（farm.safe）](/images/ja/safekit-farm-linux-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-ja app="Linux" mod="farm"  %}}
 

## SafeKit/Linux ソリューションの概要 {#overview-of-the-safekit--linux-solution}

ソリューションについては、こちらで説明しています。**💡 [SafeKit オールインワンの Linux ロードバランシング＆高可用性ソフトウェア](</ja/solutions/linux-load-balancing-failover/>)**。

## SafeKit/Linux ソリューション (farm.safe) のインストール {#installation-of-the-safekit--linux-solution-farmsafe}

### 前提条件 {#prerequisites}

  * <span class="notranslate farm-term" translate="no">farm</span> に配置するアプリケーションを、2 つ以上のノード（仮想マシンまたは物理サーバー）にインストールする必要があります。



{{%  insert-safekit-installation-package-linux-ja app="" mod="farm"  %}}
 

注：設定する汎用 **farm.safe** モジュールは、パッケージ内に同梱されています。

## SafeKit/Linux ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--linux-solution}


{{%  insert-safekit-82-farm-configuration-ja app="Linux" mod="farm"  %}}
 

## SafeKit <span class="notranslate farm-term" translate="no">farm</span> ソリューションのデモンストレーション {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-ja  %}}

{{%  insert-safekit-hub-ja app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-ja  %}}