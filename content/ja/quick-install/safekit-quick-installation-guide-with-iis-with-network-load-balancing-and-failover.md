---
title: "SafeKit のインストール：IIS の負荷分散（iisfarm.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-with-iis-with-network-load-balancing-and-failover/"
description: "手順ガイド：Windows に SafeKit の iis_farm.safe モジュールを導入し、仮想 IP で IIS Web サーバーのネットワーク負荷分散とフェイルオーバーを実現。"
category: "quick-install"
lang: "ja"
topics: "IIS の高可用性クイックインストールガイド, SafeKit High Availability の制限事項, SafeKit/IIS ソリューションの概要, Windows への SafeKit/IIS ソリューションのインストール (iisfarm.safe), SafeKit/IIS ソリューションのステップバイステップ設定, SafeKit farm ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--iis-solution, installation-of-the-safekit--iis-solution-on-windows-iis_farmsafe, step-by-step-configuration-of-the-safekit--iis-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "SafeKit の Web サーバーファーム：インターネットトラフィックを 4 台の Web サーバーに分散し、各種デバイスのユーザーにサービスを提供"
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

# SafeKit のインストール：IIS の負荷分散（iis_farm.safe） {#install-safekit-for-iis-load-balancing-iis_farmsafe}

<div class="hero">

<div class="hero-copy">

手順ガイド：Windows に SafeKit の iis_farm.safe モジュールを導入し、仮想 IP で IIS Web サーバーのネットワーク負荷分散とフェイルオーバーを実現。

</div>

![SafeKit の Web サーバーファーム：インターネットトラフィックを 4 台の Web サーバーに分散し、各種デバイスのユーザーにサービスを提供](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![SafeKit のインストール：IIS の負荷分散（iisfarm.safe）](/images/ja/safekit-farm-iis-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-ja app="IIS" mod="iis_farm"  %}}
 

## SafeKit/IIS ソリューションの概要 {#overview-of-the-safekit--iis-solution}

ソリューションについては、こちらで説明しています。**💡 [SafeKit オールインワン IIS ロードバランシング＆高可用性ソフトウェア](</ja/solutions/iis-load-balancing-failover/>)**。

## Windows への SafeKit/IIS ソリューションのインストール (iis_farm.safe) {#installation-of-the-safekit--iis-solution-on-windows-iis_farmsafe}

### 前提条件 {#prerequisites}

  * 2 つ以上のノード（仮想マシンまたは物理サーバー）に IIS をインストールする必要があります。



{{%  insert-safekit-installation-package-windows-ja app="IIS" mod="iis_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-ja app="IIS" mod="iis_farm"  %}}
 

## SafeKit/IIS ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--iis-solution}


{{%  insert-safekit-82-farm-configuration-ja app="IIS" mod="iis_farm"  %}}
 

## SafeKit <span class="notranslate farm-term" translate="no">farm</span> ソリューションのデモンストレーション {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-ja  %}}

{{%  insert-safekit-hub-ja app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-ja  %}}