---
title: "SafeKit のインストール：クラウドの高可用性（mirror.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-in-cloud-with-real-time-replication-and-failover/"
description: "手順ガイド：任意のクラウドに SafeKit の mirror.safe モジュールを導入し、Windows または Linux VM 2 台間でリアルタイムレプリケーションとフェイルオーバーを実現。"
category: "quick-install"
lang: "ja"
topics: "Cloud の高可用性クイックインストールガイド, SafeKit High Availability の制限事項, SafeKit / Cloud mirror ソリューションの概要, Windows および Linux への SafeKit / Cloud mirror ソリューションのインストール (mirror.safe), SafeKit / Cloud mirror ソリューションのステップバイステップ設定, SafeKit mirror ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--cloud-mirror-solution, installation-of-the-safekit--cloud-mirror-solution-on-windows-and-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--cloud-mirror-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "SafeKit によるクラウドの高可用性：2 つのクラウド可用性ゾーンにある 2 台のサーバーでリアルタイムレプリケーションとフェイルオーバー"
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

# SafeKit のインストール：クラウドの高可用性（mirror.safe） {#install-safekit-for-cloud-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

手順ガイド：任意のクラウドに SafeKit の mirror.safe モジュールを導入し、Windows または Linux VM 2 台間でリアルタイムレプリケーションとフェイルオーバーを実現。

以下の手順に従い、クラウド環境向けに SafeKit を設定します。

</div>

![SafeKit によるクラウドの高可用性：2 つのクラウド可用性ゾーンにある 2 台のサーバーでリアルタイムレプリケーションとフェイルオーバー](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![SafeKit のインストール：クラウドの高可用性（mirror.safe）](/images/ja/safekit-cloud-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ja app="Cloud" mod="mirror"  %}}
 

## SafeKit / Cloud mirror ソリューションの概要 {#overview-of-the-safekit--cloud-mirror-solution}

解決策については、こちらで説明しています。**💡 [に依存しない高可用性：SafeKit 同期レプリケーションとフェイルオーバー](</ja/solutions/cloud-high-availability-cluster-synchronous-replication-failover/>)**。

## Windows および Linux への SafeKit / Cloud mirror ソリューションのインストール (mirror.safe) {#installation-of-the-safekit--cloud-mirror-solution-on-windows-and-linux-mirrorsafe}

### クラウドロードバランサーの構成 {#configuration-of-the-cloud-load-balancer}

仮想 IP アドレスを実装する場合は、ロードバランサーを設定する必要があります。  
また、ロードバランサーは、ノードに定期的にヘルスパケットを送信するように設定する必要があります。  
そのため、SafeKit ノード内で実行されるヘルスチェックを提供します

  * mirror モジュールの状態が PRIM（緑）または ALONE（緑）の場合、OK を返します
  * その他のすべての状態では、NOT FOUND を返します


Cloud ロードバランサーを次のように設定する必要があります

  * HTTP プロトコル
  * ポート 9010、SafeKit ウェブサーバーのポート
  * URL /var/modules/mirror/ready.txt (mirror は、後でデプロイするモジュール名です)


⚠️ 以下のステップバイステップ構成のステップ 4 で仮想 IP アドレスを設定しないでください。仮想 IP アドレスは、クラウドロードバランサーに既に設定されています。ステップ 4 で仮想 IP を設定するのは、オンプレミス構成の場合のみです。

### クラウドネットワークセキュリティの構成 {#configuration-of-the-cloud-network-security}

ネットワークセキュリティは、以下のプロトコルとポートの通信を有効にするように設定する必要があります

  * UDP - 4800 (safeadmin サービス用、SafeKit ノード間)
  * UDP - 8888 (モジュールハートビート用、SafeKit ノード間)
  * TCP – 5600 (モジュールのリアルタイムファイルレプリケーション用 (SafeKit ノード間))
  * TCP – 9010 は、ロードバランサーのヘルスチェック用、および http モードで実行されている SafeKit Web コンソール用です
  * TCP – 9001 を使用してコンソールの HTTPS モードを設定します
  * TCP – 9453 (https モードで実行されている SafeKit ウェブコンソール用)



{{%  insert-safekit-installation-package-windows-ja app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-ja app="" mod="mirror"  %}}
 

注：設定する汎用 **mirror.safe** モジュールは、パッケージ内に同梱されています。

## SafeKit / Cloud mirror ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--cloud-mirror-solution}


{{%  insert-safekit-82-configuration-ja app="Windows" mod="mirror"  %}}
 

## SafeKit mirror ソリューションのデモンストレーション {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}