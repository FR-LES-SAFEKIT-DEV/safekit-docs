---
title: "SafeKit のインストール：KVM の高可用性（kvm.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-with-kvm/"
description: "手順ガイド：SafeKit の kvm.safe モジュールを導入し、Linux 上の KVM 仮想マシンを複製・フェイルオーバー。VM レベルの高可用性を実現。"
category: "quick-install"
lang: "ja"
topics: "KVM の高可用性クイックインストールガイド, SafeKit 高可用性の制限事項, SafeKit/KVM ソリューションの概要, Linux への SafeKit/KVM ソリューションのインストール (kvm.safe), SafeKit/KVM ソリューションのステップバイステップ設定, VM レベルの高可用性ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--kvm-solution, installation-of-the-safekit--kvm-solution-on-linux-kvmsafe, step-by-step-configuration-of-the-safekit--kvm-solution, demonstration-of-a-vm-level-high-availability-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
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

# SafeKit のインストール：KVM の高可用性（kvm.safe） {#install-safekit-for-kvm-high-availability-kvmsafe}

<div class="hero">

<div class="hero-copy">

手順ガイド：SafeKit の kvm.safe モジュールを導入し、Linux 上の KVM 仮想マシンを複製・フェイルオーバー。VM レベルの高可用性を実現。

</div>

![SafeKit による仮想マシンの高可用性：2 台のハイパーバイザーホスト間で仮想マシンを複製し、障害後に 2 台目で再起動](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit のインストール：KVM の高可用性（kvm.safe）](/images/ja/safekit-kvm-repli-720-720-install.svg "w:512")

複数の仮想マシンをアクティブ/アクティブクラスターで実行するには、**kvm.safe** モジュールを異なる名前で複数回デプロイし、仮想マシンごとに 1 つのモジュールを使用します。モジュールごとに、仮想マシン名を指定してこのインストールガイドを 1 回ずつ適用します。その後、各モジュールのプライマリサーバーを選択して、2 台のサーバー間で負荷を分散できます。

![SafeKit KVM アクティブ/アクティブクラスター：VM 1 はサーバー 1、VM 2 はサーバー 2 でプライマリとなり、それぞれもう一方のサーバーにリアルタイムでレプリケートされます](/images/ja/safekit-kvm-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-ja app="KVM" mod="kvm"  %}}
 

## SafeKit/KVM ソリューションの概要 {#overview-of-the-safekit--kvm-solution}

解決策はこちらで説明されています：**💡 [共有ストレージなしで実現するシンプルな Linux KVM 高可用性](</ja/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)**

## Linux への SafeKit/KVM ソリューションのインストール (kvm.safe) {#installation-of-the-safekit--kvm-solution-on-linux-kvmsafe}

### 前提条件 {#prerequisites}

  * 2 台の Linux ノードに KVM をインストールしました。
  * 1 つ以上の仮想マシンにインストールされた重要なアプリケーション。
  * KVM ホストあたり最大 32 台の仮想マシン。
  * レプリケートされるデータの総量は数テラバイトに制限されます。これを超えると、再同期に要する時間が長くなります。
  * ノード間の相互接続は最低 1Gb/s（より高速な再同期のためには 10Gb/s を推奨）。
  * IP フェイルオーバーには、同じ LAN または拡張 LAN（L2）上の両方のノードが必要です。ルーティングされた L3 ネットワークはサポートされていません（🛠️ [クラウドロードバランサー](</ja/resources/safekit-user-guide-82/#Cloud>)を除く）。



{{%  insert-safekit-installation-package-linux-ja app="KVM" mod="kvm"  %}}

{{%  insert-safekit-82-installation-module-linux-ja app="KVM" mod="kvm"  %}}
 

## SafeKit/KVM ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--kvm-solution}


{{%  insert-safekit-82-kvm-configuration-ja app="KVM" mod="kvm"  %}}
 

## VM レベルの高可用性ソリューションのデモンストレーション {#demonstration-of-a-vm-level-high-availability-solution}


{{%  insert-safekit-hyperv-video-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}