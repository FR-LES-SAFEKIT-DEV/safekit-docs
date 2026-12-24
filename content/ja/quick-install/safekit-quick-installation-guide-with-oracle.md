---
title: "SafeKit のインストール：Oracle の高可用性（oracle.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-with-oracle/"
description: "手順ガイド：SafeKit の oracle.safe モジュールを導入し、Windows または Linux 上の Oracle のリアルタイムレプリケーションと自動フェイルオーバーを実現。"
category: "quick-install"
lang: "ja"
topics: "Oracle の高可用性クイックインストールガイド, SafeKit High Availability の制限事項, SafeKit/Oracle ソリューションの概要, Windows および Linux への SafeKit/Oracle ソリューションのインストール (oracle.safe), SafeKit/Oracle ソリューションのステップバイステップ設定, SafeKit mirror ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--oracle-solution, installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe, step-by-step-configuration-of-the-safekit--oracle-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "SafeKit によるデータベースの高可用性：同期レプリケーションと自動フェイルオーバーを行う 2 台のデータベースサーバー、その下に接続されたアプリケーション"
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

# SafeKit のインストール：Oracle の高可用性（oracle.safe） {#install-safekit-for-oracle-high-availability-oraclesafe}

<div class="hero">

<div class="hero-copy">

このガイドでは、同期レプリケーションと自動フェイルオーバーで Oracle を保護するために、SafeKit の oracle.safe モジュールをインストールして設定する方法を説明します。

以下の手順に従い、共有ストレージを使用しない2台のサーバーによる Mirror クラスターを設定します。

</div>

![SafeKit によるデータベースの高可用性：同期レプリケーションと自動フェイルオーバーを行う 2 台のデータベースサーバー、その下に接続されたアプリケーション](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit のインストール：Oracle の高可用性（oracle.safe）](/images/ja/safekit-oracle-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ja app="Oracle" mod="oracle"  %}}
 

## SafeKit/Oracle ソリューションの概要 {#overview-of-the-safekit--oracle-solution}

解決策はこちらで説明されています：**💡 [最もシンプルな Oracle 高可用性：2 ノード同期レプリケーションとフェイルオーバー](</ja/solutions/oracle-high-availability-synchronous-replication-failover/>)**。

## Windows および Linux への SafeKit/Oracle ソリューションのインストール (oracle.safe) {#installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe}

### 前提条件 {#prerequisites}

  * 2 つのノード（仮想マシンまたは物理サーバー）に Oracle をインストールする必要があります。



{{%  insert-safekit-installation-package-windows-ja app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-windows-ja app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-installation-package-linux-ja app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-linux-ja app="Oracle" mod="oracle"  %}}
 

## SafeKit/Oracle ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--oracle-solution}


{{%  insert-safekit-82-configuration-ja app="Oracle" mod="oracle"  %}}
 

## SafeKit mirror ソリューションのデモンストレーション {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}