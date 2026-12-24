---
title: "SafeKit のインストール：Apache の負荷分散（apachefarm.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-with-network-load-balancing-and-failover/"
description: "手順ガイド：Windows または Linux に SafeKit の apache_farm.safe モジュールを導入し、Apache サーバーの負荷分散とフェイルオーバーを実現。"
category: "quick-install"
lang: "ja"
topics: "Apache の高可用性クイックインストールガイド, SafeKit High Availability の制限事項, SafeKit/Apache ソリューションの概要, Windows および Linux への SafeKit/Apache ソリューションのインストール (apachefarm.safe), SafeKit/Apache ソリューションのステップバイステップ設定, SafeKit farm ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--apache-solution, installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe, step-by-step-configuration-of-the-safekit--apache-solution, demonstration-of-the-safekit-farm-solution"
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

# SafeKit のインストール：Apache の負荷分散（apache_farm.safe） {#install-safekit-for-apache-load-balancing-apache_farmsafe}

<div class="hero">

<div class="hero-copy">

手順ガイド：Windows または Linux に SafeKit の apache_farm.safe モジュールを導入し、Apache サーバーの負荷分散とフェイルオーバーを実現。

</div>

![SafeKit の Web サーバーファーム：インターネットトラフィックを 4 台の Web サーバーに分散し、各種デバイスのユーザーにサービスを提供](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![SafeKit のインストール：Apache の負荷分散（apachefarm.safe）](/images/ja/safekit-farm-apache-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-ja app="Apache" mod="apache_farm"  %}}
 

## SafeKit/Apache ソリューションの概要 {#overview-of-the-safekit--apache-solution}

ソリューションについては、こちらで説明しています。**💡 [SafeKit オールインワンの Apache ロードバランシング＆高可用性ソフトウェア](</ja/solutions/apache-load-balancing-failover-2/>)**。

## Windows および Linux への SafeKit/Apache ソリューションのインストール (apache_farm.safe) {#installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe}

### 前提条件 {#prerequisites}

  * 2 つ以上のノード（仮想マシンまたは物理サーバー）に Apache をインストールする必要があります。



{{%  insert-safekit-installation-package-windows-ja app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-ja app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-installation-package-linux-ja app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-linux-ja app="Apache" mod="apache_farm"  %}}
 

## SafeKit/Apache ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--apache-solution}


{{%  insert-safekit-82-farm-configuration-ja app="Apache" mod="apache_farm"  %}}
 

## SafeKit <span class="notranslate farm-term" translate="no">farm</span> ソリューションのデモンストレーション {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-ja  %}}

{{%  insert-safekit-hub-ja app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-ja  %}}