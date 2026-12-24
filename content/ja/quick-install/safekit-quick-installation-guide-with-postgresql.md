---
title: "SafeKit のインストール：PostgreSQL の高可用性（postgresql.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-with-postgresql/"
description: "手順ガイド：SafeKit の postgresql.safe モジュールを導入し、Windows または Linux 上の PostgreSQL のリアルタイムレプリケーションと自動フェイルオーバーを実現。"
category: "quick-install"
lang: "ja"
topics: "PostgreSQL の高可用性クイックインストールガイド, SafeKit High Availability の制限事項, SafeKit/PostgreSQL ソリューションの概要, Windows および Linux への SafeKit/PostgreSQL ソリューションのインストール (postgresql.safe), SafeKit/PostgreSQL ソリューションのステップバイステップ設定, SafeKit mirror ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--postgresql-solution, installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe, step-by-step-configuration-of-the-safekit--postgresql-solution, demonstration-of-the-safekit-mirror-solution"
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

# SafeKit のインストール：PostgreSQL の高可用性（postgresql.safe） {#install-safekit-for-postgresql-high-availability-postgresqlsafe}

<div class="hero">

<div class="hero-copy">

このガイドでは、同期レプリケーションと自動フェイルオーバーで PostgreSQL を保護するために、SafeKit の postgresql.safe モジュールをインストールして設定する方法を説明します。

以下の手順に従い、共有ストレージを使用しない2台のサーバーによる Mirror クラスターを設定します。

</div>

![SafeKit によるデータベースの高可用性：同期レプリケーションと自動フェイルオーバーを行う 2 台のデータベースサーバー、その下に接続されたアプリケーション](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit のインストール：PostgreSQL の高可用性（postgresql.safe）](/images/ja/safekit-postgresql-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ja app="PostgreSQL" mod="postgresql.safe"  %}}
 

## SafeKit/PostgreSQL ソリューションの概要 {#overview-of-the-safekit--postgresql-solution}

解決策はこちらで説明されています：**💡 [最もシンプルな PostgreSQL 高可用性：2 ノード同期レプリケーションとフェイルオーバー](</ja/solutions/postgresql-high-availability-synchronous-replication-failover/>)**。

## Windows および Linux への SafeKit/PostgreSQL ソリューションのインストール (postgresql.safe) {#installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe}

### 前提条件 {#prerequisites}

  * 2 台のノード（仮想マシンまたは物理サーバー）に PostgreSQL インストールする必要があります。



{{%  insert-safekit-installation-package-windows-ja app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-windows-ja app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-installation-package-linux-ja app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-linux-ja app="PostgreSQL" mod="postgresql"  %}}
 

## SafeKit/PostgreSQL ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--postgresql-solution}


{{%  insert-safekit-82-configuration-ja app="PostgreSQL" mod="postgresql"  %}}
 

## SafeKit mirror ソリューションのデモンストレーション {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}