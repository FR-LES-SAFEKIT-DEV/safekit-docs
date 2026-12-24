---
title: "SafeKit のインストール：SQL Server の高可用性（sqlserver.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/"
description: "手順ガイド：SafeKit の sqlserver.safe モジュールを導入し、2 台で Microsoft SQL Server のリアルタイムレプリケーションと自動フェイルオーバーを実現。"
category: "quick-install"
lang: "ja"
topics: "Microsoft SQL Server の高可用性クイックインストールガイド, SafeKit High Availability の制限事項, SafeKit/Microsoft SQL Server ソリューションの概要, Windows への SafeKit/Microsoft SQL Server ソリューションのインストール (sqlserver.safe), SafeKit/Microsoft SQL Server ソリューションのステップバイステップ設定, SafeKit mirror ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--microsoft-sql-server-solution, installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe, step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution, demonstration-of-the-safekit-mirror-solution"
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

# SafeKit のインストール：SQL Server の高可用性（sqlserver.safe） {#install-safekit-for-sql-server-high-availability-sqlserversafe}

<div class="hero">

<div class="hero-copy">

このガイドでは、同期レプリケーションと自動フェイルオーバーで Microsoft SQL Server を保護するために、SafeKit の sqlserver.safe モジュールをインストールして設定する方法を説明します。

以下の手順に従い、共有ストレージを使用しない2台のサーバーによる Mirror クラスターを設定します。

</div>

![SafeKit によるデータベースの高可用性：同期レプリケーションと自動フェイルオーバーを行う 2 台のデータベースサーバー、その下に接続されたアプリケーション](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit のインストール：SQL Server の高可用性（sqlserver.safe）](/images/ja/safekit-sql-server-6-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ja app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## SafeKit/Microsoft SQL Server ソリューションの概要 {#overview-of-the-safekit--microsoft-sql-server-solution}

ソリューションの詳細については、**💡 [「Microsoft SQL Server 高可用性を実現する最も簡単な方法：2 ノード同期レプリケーションとフェイルオーバー」](</ja/solutions/sql-server-high-availability-synchronous-replication-failover/>)** を参照してください。

## Windows への SafeKit/Microsoft SQL Server ソリューションのインストール (sqlserver.safe) {#installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe}

### 前提条件 {#prerequisites}

  * Microsoft SQL Server 2 つのノード（仮想マシンまたは物理サーバー）にインストールする必要があります。
  * SafeKit は、SQL Express を含むすべてのバージョンの SQL で動作します。


  * [SQL システムデータベース](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/system-databases>)（master.mdf や mastlog.ldf など）は、両方のノードで同じディレクトリに配置する必要があります。これらのディレクトリは、ステップバイステップ構成のステップ 4 でレプリケートされるように構成されます。
  * 読み取り専用の[SQL リソースデータベースは](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/resource-database>)バイナリにあり、フェイルオーバーに必要であるため、SQL は両方のノードのファイルシステムの同じ場所にインストールする必要があります。このデータベースを複製する必要はありません。
  * SQL ユーザーデータベース（.mdf および .ldf）は、両方のノードで同じディレクトリに配置する必要があります。これらのディレクトリは、ステップバイステップ構成のステップ 4 でレプリケートされるように構成されます。



{{%  insert-safekit-installation-package-windows-ja app="Microsoft SQL Server" mod="sqlserver"  %}}

{{%  insert-safekit-82-installation-module-windows-ja app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## SafeKit/Microsoft SQL Server ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution}


{{%  insert-safekit-82-configuration-ja app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## SafeKit mirror ソリューションのデモンストレーション {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}