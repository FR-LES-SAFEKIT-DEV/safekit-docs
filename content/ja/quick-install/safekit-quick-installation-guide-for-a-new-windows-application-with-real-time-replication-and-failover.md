---
title: "SafeKit のインストール：Windows の高可用性（mirror.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/"
description: "手順ガイド：Windows に SafeKit の mirror.safe モジュールを導入し、2 台のサーバーでアプリケーションのリアルタイムレプリケーションと自動フェイルオーバーを実現。"
category: "quick-install"
lang: "ja"
topics: "Windows の高可用性クイックインストールガイド, SafeKit High Availability の制限事項, SafeKit/Windows ソリューションの概要, SafeKit/Windows ソリューションへのインストール (mirror.safe), SafeKit/Windows ソリューションのステップバイステップ設定, SafeKit mirror ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-on-the-safekit--windows-solutions-mirrorsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-mirror-solution"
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
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# SafeKit のインストール：Windows の高可用性（mirror.safe） {#install-safekit-for-windows-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

手順ガイド：Windows に SafeKit の mirror.safe モジュールを導入し、2 台のサーバーでアプリケーションのリアルタイムレプリケーションと自動フェイルオーバーを実現。

</div>

![SafeKit による Windows の高可用性：デスクトップアプリケーションを実行する 2 台のサーバーがリアルタイムにレプリケーションし、ユーザーは仮想 IP で接続](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![SafeKit のインストール：Windows の高可用性（mirror.safe）](/images/ja/safekit-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ja app="Windows" mod="mirror"  %}}
 

## SafeKit/Windows ソリューションの概要 {#overview-of-the-safekit--windows-solution}

解決策はこちらで説明されています。**💡 [シンプルな Windows 高可用性：2 ノード同期レプリケーションとフェイルオーバー](</ja/solutions/windows-high-availability-software-synchronous-replication-failover/>)**

## SafeKit/Windows ソリューションへのインストール (mirror.safe) {#installation-on-the-safekit--windows-solutions-mirrorsafe}

### 前提条件 {#prerequisites}

  * SafeKit で再起動したいアプリケーションを、2 つのノード（仮想マシンまたは物理サーバー）にインストールする必要があります。



{{%  insert-safekit-installation-package-windows-ja app="" mod="mirror"  %}}
 

注：設定する汎用 **mirror.safe** モジュールは、パッケージ内に同梱されています。

## SafeKit/Windows ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-configuration-ja app="Windows" mod="mirror"  %}}
 

## SafeKit mirror ソリューションのデモンストレーション {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ja  %}}

{{%  insert-safekit-hub-ja app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-ja  %}}