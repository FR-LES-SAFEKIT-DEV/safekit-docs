---
title: "SafeKit のインストール：Hyper-V の高可用性（hyperv.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-with-hyper-v/"
description: "ステップバイステップガイド：Hyper-V VM レプリケーションとフェイルオーバーによる、VM レベルの高可用性のための SafeKit hyperv.safe モジュールのインストール。"
category: "quick-install"
lang: "ja"
topics: "Hyper-V の高可用性クイックインストールガイド, SafeKit 高可用性の制限事項, SafeKit/Hyper-V ソリューションの概要, Windows への SafeKit/Hyper-V ソリューションのインストール (hyperv.safe), SafeKit/Hyper-V ソリューションのステップバイステップ設定, SafeKit/Hyper-V ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--hyper-v-solution, installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe, step-by-step-configuration-of-the-safekit--hyper-v-solution, demonstration-of-the-safekit--hyper-v-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "SafeKit による仮想マシンの高可用性：2 台のハイパーバイザーホスト間で仮想マシンを複製し、障害後に 2 台目で再起動"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# SafeKit のインストール：Hyper-V の高可用性（hyperv.safe） {#install-safekit-for-hyper-v-high-availability-hypervsafe}

<div class="hero">

<div class="hero-copy">

手順ガイド：SafeKit の hyperv.safe モジュールを導入し、2 台のサーバー間で Hyper-V VM を複製・フェイルオーバー。VM レベルの高可用性を実現。

</div>

![SafeKit による仮想マシンの高可用性：2 台のハイパーバイザーホスト間で仮想マシンを複製し、障害後に 2 台目で再起動](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit のインストール：Hyper-V の高可用性（hyperv.safe）](/images/ja/safekit-vm-repli-720-720-install.svg "w:512")

複数の仮想マシンをアクティブ/アクティブクラスターで実行するには、**hyperv.safe** モジュールを異なる名前で複数回デプロイし、仮想マシンごとに 1 つのモジュールを使用します。モジュールごとに、仮想マシン名を指定してこのインストールガイドを 1 回ずつ適用します。その後、各モジュールのプライマリサーバーを選択して、2 台のサーバー間で負荷を分散できます。

![SafeKit Hyper-V アクティブ/アクティブクラスター：VM 1 はサーバー 1、VM 2 はサーバー 2 でプライマリとなり、それぞれもう一方のサーバーにリアルタイムでレプリケートされます](/images/ja/safekit-hyperv-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-ja app="Hyper-V" mod="hyperv"  %}}
 

## SafeKit/Hyper-V ソリューションの概要 {#overview-of-the-safekit--hyper-v-solution}

解決策はこちらで説明されています：**💡 [共有ストレージ (SAN) なしで Hyper-V 高可用性を実現する簡単な方法](</ja/solutions/hyper-v-replication-automatic-failover-load-balancing/>)**

## Windows への SafeKit/Hyper-V ソリューションのインストール (hyperv.safe) {#installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe}

### 前提条件 {#prerequisites}

  * Hyper-V 役割は、2 つの Windows ノードにインストールされています（PC 用 Windows を含むすべての Windows バージョンに無料で組み込まれています）。
  * 1 つ以上の仮想マシンにインストールされた重要なアプリケーション。
  * Hyper-V ホストあたり最大 32 台の仮想マシン。
  * レプリケートされるデータの総量は数テラバイトに制限されます。これを超えると、再同期に要する時間が長くなります。
  * ノード間の相互接続は最低 1Gb/s（より高速な再同期のためには 10Gb/s を推奨）。
  * IP フェイルオーバーには、同じ LAN または拡張 LAN（L2）上の両方のノードが必要です。ルーティングされた L3 ネットワークはサポートされていません（🛠️ [クラウドロードバランサー](</ja/resources/safekit-user-guide-82/#Cloud>)を除く）。



{{%  insert-safekit-siemens-license-ja  %}}

{{%  insert-safekit-installation-package-windows-ja app="Hyper-V" mod="hyperv"  %}}

{{%  insert-safekit-82-installation-module-windows-ja app="Hyper-V" mod="hyperv"  %}}
 

## SafeKit/Hyper-V ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-82-hyper-v-configuration-ja app="Hyper-V" mod="hyperv"  %}}
 

## SafeKit/Hyper-V ソリューションのデモンストレーション {#demonstration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-hyperv-video-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}