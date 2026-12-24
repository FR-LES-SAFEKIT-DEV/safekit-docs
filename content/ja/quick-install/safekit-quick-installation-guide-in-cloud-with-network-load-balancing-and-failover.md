---
title: "SafeKit のインストール：クラウドの負荷分散（farm.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-in-cloud-with-network-load-balancing-and-failover/"
description: "手順ガイド：任意のクラウドに SafeKit の farm.safe モジュールを導入。ロードバランサー向けにアプリケーションの状態を確認し、フェイルオーバーを処理。"
category: "quick-install"
lang: "ja"
topics: "Cloud の高可用性クイックインストールガイド, SafeKit High Availability の制限事項, SafeKit / Cloud ソリューションの概要, Windows および Linux への SafeKit /Cloud ソリューションのインストール (farm.safe), SafeKit / Cloud ソリューションのステップバイステップ設定, SafeKit farm ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--cloud-solution, installation-of-the-safekit--cloud-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--cloud-solution, demonstration-of-the-safekit-farm-solution"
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
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Deploying High-Availability Farm Clusters"
    description: "In this demonstration, we will show how SafeKit implements a farm cluster with network load balancing and automatic failover.0:00 Deploy and manage a farm cl..."
    uploadDate: "2026-02-26"
    duration: 304
---

# SafeKit のインストール：クラウドの負荷分散（farm.safe） {#install-safekit-for-cloud-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

手順ガイド：任意のクラウドに SafeKit の farm.safe モジュールを導入。ロードバランサー向けにアプリケーションの状態を確認し、フェイルオーバーを処理。

以下の手順に従い、クラウド環境向けに SafeKit を設定します。

</div>

![SafeKit によるクラウドの高可用性：2 つのクラウド可用性ゾーンにある 2 台のサーバーでリアルタイムレプリケーションとフェイルオーバー](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![SafeKit のインストール：クラウドの負荷分散（farm.safe）](/images/ja/safekit-farm-cloud-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-ja app="Cloud" mod="farm"  %}}
 

## SafeKit / Cloud ソリューションの概要 {#overview-of-the-safekit--cloud-solution}

解決策はこちらで説明されています：**💡 [SafeKit : クラウドロードバランシングとアプリケーションの高可用性 <span class="notranslate farm-term" translate="no">farm</span> クラスター](</ja/solutions/cloud-load-balancing-cluster-failover/>)**。

## Windows および Linux への SafeKit /Cloud ソリューションのインストール (farm.safe) {#installation-of-the-safekit--cloud-solution-on-windows-and-linux-farmsafe}

### クラウドロードバランサーの構成 {#configuration-of-the-cloud-load-balancer}

ロードバランサーは、仮想 IP アドレスで設定する必要があります。  
また、ロードバランサーは、ノードに定期的にヘルスパケットを送信するように設定する必要があります。  
そのため、SafeKit ノード内で実行されるヘルスチェックを提供します

  * <span class="notranslate farm-term" translate="no">farm</span> モジュールの状態が UP（緑）の場合、OK を返します
  * その他のすべての状態では、NOT FOUND を返します


Cloud ロードバランサーを次のように設定する必要があります

  * HTTP プロトコル
  * ポート 9010、SafeKit ウェブサーバーのポート
  * URL /var/modules/farm/ready.txt (<span class="notranslate farm-term" translate="no">farm</span> 後でデプロイするモジュール名です)


⚠️ 以下のステップバイステップ構成のステップ 4 で、仮想 IP アドレスとロードバランシングルールを設定しないでください。仮想 IP アドレスとロードバランシングルールは、Cloud ロードバランサーで既に設定されています。ステップ 4 で仮想 IP とロードバランシングルールを設定するのは、オンプレミス構成の場合のみです。

### クラウドネットワークセキュリティの構成 {#configuration-of-the-cloud-network-security}

ネットワークセキュリティは、以下のプロトコルとポートの通信を有効にするように設定する必要があります

  * UDP - 4800 (safeadmin サービス用、SafeKit ノード間)
  * UDP - 4803 (<span class="notranslate farm-term" translate="no">farm</span> モジュール内のハートビート用 (SafeKit ノード間))
  * TCP – 9010 は、ロードバランサーのヘルスチェック用、および http モードで実行されている SafeKit Web コンソール用です
  * TCP – 9001 を使用してコンソールの HTTPS モードを設定します
  * TCP – 9453 (https モードで実行されている SafeKit ウェブコンソール用)



{{%  insert-safekit-installation-package-windows-ja app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-ja app="" mod="mirror"  %}}
 

注：設定する汎用 **farm.safe** モジュールは、パッケージ内に同梱されています。

## SafeKit / Cloud ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--cloud-solution}


{{%  insert-safekit-82-farm-configuration-ja app="" mod="farm"  %}}
 

## SafeKit <span class="notranslate farm-term" translate="no">farm</span> ソリューションのデモンストレーション {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}