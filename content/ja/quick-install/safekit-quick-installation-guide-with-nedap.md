---
title: "SafeKit のインストール：Nedap AEOS の高可用性（nedap.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-with-nedap/"
description: "手順ガイド：SafeKit の nedap.safe モジュールを導入し、Windows 上の Nedap AEOS 入退室管理のリアルタイムレプリケーションと自動フェイルオーバーを実現。"
category: "quick-install"
lang: "ja"
topics: "Nedap の高可用性クイックインストールガイド, SafeKit High Availability の制限事項, SafeKit/Nedap ソリューションの概要, Windows への SafeKit/Nedap ソリューションのインストール (nedap.safe), SafeKit/Nedap ソリューションのステップバイステップ設定, SafeKit mirror ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nedap-solution, installation-of-the-safekit--nedap-solution-on-windows-nedapsafe, step-by-step-configuration-of-the-safekit--nedap-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/en/safekit-high-availability-solutions-eacs.jpg"
display_image: "/images/en/safekit-high-availability-solutions-eacs.webp"
image_alt: "SafeKit で保護された電子入退室管理：カードリーダーとゲートがリアルタイムレプリケーションを行う 2 台の冗長サーバーに接続"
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

# SafeKit のインストール：Nedap AEOS の高可用性（nedap.safe） {#install-safekit-for-nedap-aeos-high-availability-nedapsafe}

<div class="hero">

<div class="hero-copy">

手順ガイド：SafeKit の nedap.safe モジュールを導入し、Windows 上の Nedap AEOS 入退室管理のリアルタイムレプリケーションと自動フェイルオーバーを実現。

詳しくは以下の情報をご覧ください。

</div>

![SafeKit で保護された電子入退室管理：カードリーダーとゲートがリアルタイムレプリケーションを行う 2 台の冗長サーバーに接続](/images/en/safekit-high-availability-solutions-eacs.webp)

</div>

![SafeKit のインストール：Nedap AEOS の高可用性（nedap.safe）](/images/ja/safekit-nedap-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ja app="Nedap" mod="nedap"  %}}
 

**📘 [Nedap AOES と SafeKit の構成（PDF）](</downloads/docs/NEDAP_AEOS_CLUSTER_SAFEKIT.pdf>)**：すべての詳細は本書に記載されています。

## SafeKit/Nedap ソリューションの概要 {#overview-of-the-safekit--nedap-solution}

解決策はこちらで説明されています。**💡 [Nedap 最もシンプルな高可用性：2 ノード同期レプリケーションとフェイルオーバー](</ja/solutions/nedap-high-availability-synchronous-replication-failover/>)**。

## Windows への SafeKit/Nedap ソリューションのインストール (nedap.safe) {#installation-of-the-safekit--nedap-solution-on-windows-nedapsafe}

### 前提条件 {#prerequisites}

  * Nedap AEOS と SQL を 2 つのノード（仮想マシンまたは物理サーバー）にインストールする必要があります。
  * Nedap AEOS と同じノードで SQL Server を使用する場合は、サーバーの物理 IP アドレスではなく、仮想 IP アドレスを使用して Nedap AEOS を SQL に接続するように設定してください。そうしないと、フェイルオーバーが機能しません。SQL Server 外部に配置することもできます。以下の注記を参照してください。


ℹ️ 注：SQL Server 外部に配置することも可能です。その場合、ステップバイステップ構成のステップ 4 で、

  * SQL データとログフォルダーのレプリケーションを削除します
  * sqlservr.exe のプロセスチェッカーを削除します
  * SERVICES マクロから MSSQLServer を削除します。


💡 [SafeKit と sqlserver.safe モジュール](</ja/solutions/sql-server-high-availability-synchronous-replication-failover/>)を使用すると、外部 SQL Server の冗長化を実装できます。この場合、sqlserver.safe モジュールの仮想 IP アドレスを使用して、Nedap AEOS と SQL の接続を構成します。


{{%  insert-safekit-installation-package-windows-ja app="Nedap AEOS and SQL" mod="nedap"  %}}

{{%  insert-safekit-82-installation-module-windows-ja app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## SafeKit/Nedap ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--nedap-solution}


{{%  insert-safekit-82-configuration-ja app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## SafeKit mirror ソリューションのデモンストレーション {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}