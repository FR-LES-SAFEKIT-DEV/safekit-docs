---
title: "Siemens Siveillance Suite の冗長化（自動フェイルオーバー）"
canonical: "https://safekit.eviden.com/ja/solutions/siemens-siveillance-redundancy-high-availability-cluster-active-active/"
description: "Siemens Siveillance スイートの高可用性：SafeKit が Hyper-V 仮想マシンを 2 台のアクティブサーバー間でレプリケートし、自動フェイルオーバー。"
category: "solutions"
lang: "ja"
topics: "SafeKit：SAN 不要の 2 ノード Hyper-V クラスター, SafeKit Hyper-V クラスターはどのように動作しますか？, SafeKit High Availability の制限事項, 比較：SafeKit とネイティブの Hyper-V クラスタリング, ビデオガイド：SafeKit Hyper-V クラスターの構成, SafeKit は SAN なしで Siemens Siveillance 向けの高可用性クラスターをどのように実装しますか？, SafeKit は、セキュリティ市場で認められたソリューションです"
hashpart: "safekit-hyperv-tco, safekit-hyperv-ha-how-it-works, safekit-ha-limitations, safekit-hyperv-ha-comparison, videoguide-safekit-hyperv-cluster, safekit-hyperv-ha-cluster, safekit-a-recognized-solution-on-the-security-market"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "SafeKit で保護された映像監視室：ビデオウォールとカメラがリアルタイムレプリケーションを行う 2 台の冗長サーバーに接続"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Siemens Siveillance"]
videos:
  - id: "foo6YKg5Dmw"
    name: "SafeKit HA: 5-Minute Hyper-V Cluster Deployment"
    description: "SafeKit demonstration. Deploy and manage a Hyper-V cluster with real-time replication of entire virtual machines and automatic failover.0:00 Deploy and manag..."
    uploadDate: "2026-02-26"
    duration: 315
---

# Siemens Siveillance Suite の冗長化（自動フェイルオーバー） {#siemens-siveillance-suite-redundancy-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

Siemens Siveillance スイートの高可用性：SafeKit が Hyper-V 仮想マシンを 2 台のアクティブサーバー間でレプリケートし、自動フェイルオーバー。

以下のソリューションと設定の詳細をご覧ください。

</div>

![SafeKit で保護された映像監視室：ビデオウォールとカメラがリアルタイムレプリケーションを行う 2 台の冗長サーバーに接続](/images/en/safekit-high-availability-solutions-vms.webp)

</div>


{{%  insert-safekit-hyperv-solution-mirror-ja app="Siemens Siveillance"  %}}
 

### 備考 {#notes}

  * Siveillance VMS およびレコーディングサーバーには、SafeKit ではなく統合フェイルオーバーメカニズムを使用します。レコーダーは、両方の物理サーバー上のホストレベル、または両方の物理サーバー上の 2 つの仮想マシンで実行できます（SafeKit によって複製されません）。
  * **💡 [Siemens Siveillance VMS](</ja/solutions/siemens-siveillance-vms-the-simplest-high-availability-cluster-between-two-redundant-servers/>)** には、アプリケーションレベルで、あらゆるインフラストラクチャ（物理サーバー、**VMware** を含むあらゆるハイパーバイザーなど）で動作する別のソリューションが存在します。



{{%  insert-safekit-siemens-license-ja app="Siemens Desigo CC"  %}}

{{%  insert-safekit-security-case-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}