---
title: "SafeKit による高可用性とディザスタリカバリ"
canonical: "https://safekit.eviden.com/ja/best-practises/high-availability-disaster-recovery-hadr/"
description: "SafeKit 高可用性（同期レプリケーション、RPO 0）と非同期バックアップを組み合わせて、Windows および Linux でオフサイトのディザスタリカバリを実現します。"
category: "best-practises"
lang: "ja"
topics: "HA のための同期 SafeKit レプリケーションと DR のための非同期バックアップレプリケーションの比較, 目次, 同期 HADR：高速ネットワーク（LAN/VLAN）経由でのゼロデータロス, 非同期 HADR：低速ネットワーク（WAN）を介したディザスタリカバリ, HADR とバックアップを組み合わせて、システム全体の耐障害性を高める方法, HADR アーキテクチャの比較：高速ネットワークと低速ネットワーク, ビデオガイド：SafeKit で HADR を実装する方法"
hashpart: "synchronous-safekit-replication-for-ha-vs-asynchronous-backup-replication-for-dr, table-of-contents, synchronous-hadr-fast-network, asynchronous-hadr-slow-network, hadr-resilience-strategy, hadr-architectures-comparison, videoguide-hadr-safekit"
image: "/images/en/safekit-high-availability-disaster-recovery-hadr.jpg"
display_image: "/images/en/safekit-high-availability-disaster-recovery-hadr.webp"
image_alt: "SafeKit high availability with synchronous replication on the main site, combined with asynchronous backup to a remote disaster recovery site"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Veeam Backup & Replication", "maker": "Veeam Software"}, {"name": "Commvault Cloud", "maker": "Commvault"}, {"name": "Zerto", "maker": "Hewlett Packard Enterprise"}]
trainingui:
  duration: "再生時間"
  language: "言語"
  subtitles: "字幕"
  video_language: "英語"
  part_of: ""
videos:
  - id: "g5zcTjiY7T4"
    name: "SafeKit: How to implement High Availability and Disaster Recovery (HADR)"
    description: "SafeKit を使用して、高可用性とディザスタリカバリを単一の HADR 戦略に統合します。同期ミラーリング、フェイルオーバー、低速 WAN 設計に対応しています。"
    uploadDate: "2026-03-04T00:00:00+01:00"
    duration: 460
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Introduction to SafeKit HADR over Stretched VLANs"
        start: 0
      - name: "How Synchronous Mirroring & Double-Acknowledgment Works"
        start: 65
      - name: "Failover Mechanics: Gratuitous ARP (GARP) & Virtual IP"
        start: 166
      - name: "Designing for Slow WAN: HA vs. Backup Strategies"
        start: 296
translation: "translate_md 2026-12-28.7 | glossary 2026-12-28.1 | Translation LLM | 52 expressions"
---

# SafeKit による高可用性とディザスタリカバリ {#high-availability-and-disaster-recovery-with-safekit}

<div class="hero">

<div class="hero-copy">

SafeKit 高可用性（同期レプリケーション、RPO 0）と非同期バックアップを組み合わせて、Windows および Linux でオフサイトのディザスタリカバリを実現します。

</div>

![メインサイトでの同期レプリケーションと、リモートの災害復旧サイトへの非同期バックアップを組み合わせた SafeKit 高可用性](/images/en/safekit-high-availability-disaster-recovery-hadr.webp)

</div>

![高可用性（SafeKit）とバックアップが補完的な関係にある理由を示す技術図：SafeKit 同期レプリケーションによってハードウェア/ソフトウェアのフェイルオーバーを処理し、非同期バックアップはランサムウェアや論理エラーから保護します。](/images/en/safekit-backup-3-nodes-5-1024.svg "w:512")

## HA のための同期 SafeKit レプリケーションと DR のための非同期バックアップレプリケーションの比較 {#synchronous-safekit-replication-for-ha-vs-asynchronous-backup-replication-for-dr}

SafeKit は、高価な共有ストレージを必要としない、柔軟なソフトウェアベースの**高可用性およびディザスタリカバリ（HADR）アーキテクチャ**を提供します。サーバー 1 とサーバー 2 間のストレッチ VLAN で**同期レプリケーションを**実装することにより、SafeKit は、重要なアプリケーションが 2 つの冗長サイト間で「ライブ」かつ一貫した状態を維持することを保証します。

帯域幅の狭い WAN の制約に対処するため、SafeKit は**バックアップおよびリカバリソリューション**と連携するように設計されています。これにより、組織は自動フェイルオーバーによって 24 時間 365 日の稼働時間を維持しながら、オフサイトの災害復旧のために履歴データを保護することができます。

その結果、SafeKit によってハードウェアまたはソフトウェアの障害から環境が保護され、バックアップソリューションによって論理エラーやランサムウェアなどのサイバー脅威から保護されます。
## 目次 {#table-of-contents}

  * [同期 HADR：高速ネットワーク（LAN/VLAN）経由でのゼロデータロス](#synchronous-hadr-fast-network)
  * [非同期 HADR：低速ネットワーク（WAN）を介したディザスタリカバリ](#asynchronous-hadr-slow-network)
  * [HADR とバックアップを組み合わせて、システム全体の耐障害性を高める方法](#hadr-resilience-strategy)
  * [HADR アーキテクチャの比較：高速ネットワークと低速ネットワーク](#hadr-architectures-comparison)
  * [ビデオガイド：SafeKit で HADR を実装する方法](#videoguide-hadr-safekit)
  * [🔍 SafeKit を探索する](#hub)



{{%  insert-safekit-4-buttons-ja  %}}
 

## 同期 HADR：高速ネットワーク（LAN/VLAN）経由でのゼロデータロス {#synchronous-hadr-fast-network}

### 高速ネットワーク上で HADR を実装する方法 {#hadr-fast-network-architecture}


![共有ディスクを使用しない高可用性とディザスタリカバリ（HADR）を組み合わせたアーキテクチャ](/images/en/remote-datacenters.png "w:256")


高速ネットワーク上で HADR を実装するには、2 つのノードをリモートサイトに展開して、高可用性とディザスタリカバリを同時に提供します。この設定により、共有ストレージインフラストラクチャの複雑さなしに、サイト全体が障害を起こした場合でもアプリケーションが引き続き利用可能になります。

### 高速ネットワークで SAN 不要の HADR ソリューションを使用する理由とは？ {#sanless-hadr-solution}

SafeKit のような SAN 不要のソリューションは、共有ディスクなしで 2 つのノード間でデータを同期的にリアルタイムで複製するため、不可欠です。同期レプリケーションはデータ損失ゼロ（RPO = 0）を保証するため、ハードウェアまたはソフトウェアの障害が発生した場合、ソフトウェアは自動アプリケーションフェイルオーバーを即座にトリガーできます。

### 同期 HADR のネットワーク要件は何ですか？ {#extended-lan-vlan-requirements}

同期 HADR には、3 つの重要な理由から、拡張 LAN またはストレッチ VLAN 必要です：

  * **仮想 IP フェイルオーバー：** 単一のサブネットが必要です。[仮想 IP アドレス](</ja/best-practises/how-a-virtual-ip-address-works/>)は、ノード間で自動的に移動できます。
  * **低レイテンシ：** データ損失なしの[同期レプリケーション](</ja/best-practises/synchronous-replication-vs-asynchronous-replication/>)には、通常 5 ミリ秒未満のネットワーク往復時間が必要です。
  * **高帯域幅：** フェイルバック中に高速なデータ再同期を確実に行うには、1 Gb/s 以上の接続が必要です。


## 非同期 HADR：低速ネットワーク（WAN）を介したディザスタリカバリ {#asynchronous-hadr-slow-network}

### 低速ネットワークで HADR を実装する方法 {#hadr-slow-network-architecture}


![HADR アーキテクチャ高可用性と災害復旧の分離](/images/en/hadr-slow-network-1.png "w:256")


低速ネットワーク (WAN) 上で HADR を実装するには、アーキテクチャ通常、**高可用性**と**災害復旧を**分離します。このシナリオでは、ローカル冗長性のためにプライマリサイトに 2 つのノードがデプロイされ、別のバックアップまたは非同期レプリケーション戦略を使用して、遠隔地のサイトのデータを保護します。

### 低帯域幅接続に最適な HADR ソリューションは何ですか？ {#sanless-ha-with-remote-dr}

最適なソリューションは、同期リアルタイムレプリケーションと自動フェイルオーバーを使用して、ローカルの高可用性のためにプライマリサイトに **SafeKit** デプロイすることです。ディザスタリカバリサイトでは、データは低速ネットワークを介した非同期レプリケーションまたはスケジュールされたバックアップによって保護され、WAN の遅延によってボトルネックになることなくローカルの稼働時間が維持されます。このアーキテクチャを実現するには、リモートサイトでのデータ転送と復元を管理するために、専用の**バックアップソリューション**（SafeKit 以外）が必要です。 

### リモートの災害復旧サイトでは、フェイルオーバーはどのように機能しますか？ {#dr-site-failover-process}

低速ネットワークでの非同期レプリケーションには、データ損失の可能性があるため (RPO > 0)、ディザスタリカバリサイトへのフェイルオーバープロセスは通常、手動で管理者が行います：

  * **データ復元：** バックアップは、DR サイトのセカンダリサーバーに復元されます。最新のソリューションでは、仮想マシン (VM) を迅速に復元して、復旧時間を短縮します。例としては、**Veeam** が挙げられます。
  * **DNS リルート：** トラフィックは DNS レベルで DR サイトにリダイレクトされます。復旧時間は DNS キャッシュのタイムアウト（TTL）に依存し、一部のクライアントアプリケーションでは新しい IP アドレスを認識するために再起動が必要になる場合があります。
  * **手動による決定：** 管理者は、セカンダリデータセンターへの切り替えを承認する前に、リモートサイトのデータの整合性を検証する必要があります。


## HADR とバックアップを組み合わせて、システム全体の耐障害性を高める方法 {#hadr-resilience-strategy}

### 高可用性とデータバックアップの比較 {#ha-vs-backup-comparison}


![SafeKit 高可用性ソフトウェアのロゴ](/images/en/safekit-icon-512x512-1.png "w:64")

 

![データバックアップ戦略のアイコン](/images/en/backup-icon.png "w:64")


どちらもデータ保護に不可欠ですが、**高可用性（HA）** と**バックアップソリューションは**異なるリスクを対象としています。SafeKit を搭載した**高可用性機能**は、サーバーの停止やハードウェアの故障時にもアプリケーションへのアクセスを維持するための「ライブ」フェイルオーバーメカニズムを提供します。対照的に、**バックアップソリューションは**「履歴」アーカイブとして機能します。HA はリアルタイムでデータを複製することで 99.99% のシステム可用性を確保しますが、バックアップはデータの整合性に重点を置き、論理エラー、偶発的な削除、またはランサムウェア攻撃から復旧するために必要な復元ポイントを提供します。

### 高可用性はバックアップ戦略の代わりになるか？ {#ha-vs-backup-ransomware}

いいえ、高可用性とバックアップは補完的なものであり、置き換えられるものではありません。**SafeKit** は、ハードウェアのクラッシュ時にもアプリケーションを稼働させ続けることで**事業継続性を**確保しますが、論理エラー、偶発的な削除、またはランサムウェア攻撃からは保護しません。たとえば、リアルタイムレプリケーションはすべての変更を即座にミラーリングするため、プライマリノードに対するランサムウェア攻撃はセカンダリノードに即座に複製されます。このようなサイバー脅威や偶発的な削除から復旧するには、堅牢な保持ポリシーを備えた専用の**バックアップソリューションが**必要です。これにより、破損が発生する前の正常な状態に環境を「巻き戻す」ことができます。Veeam Backup & Replication、Commvault Cloud、Zerto など、保持ポリシーを備えたバックアップソリューションと SafeKit の比較については、[同期レプリケーションと非同期レプリケーションの比較](</ja/best-practises/synchronous-replication-vs-asynchronous-replication/#which-backup-solutions-complement-safekit>)を参照してください。

Veeam は Veeam Software の商標です。Commvault および Commvault Cloud は Commvault Systems, Inc. の商標です。Zerto は Hewlett Packard Enterprise の商標です。

### RTO と RPO 最適化：HA とバックアップの相乗効果 {#ha-backup-rpo-rto}

真に回復力のあるインフラストラクチャを構築するには、高可用性とバックアップの両方を統合された戦略に組み込む必要があります。これら 2 つのテクノロジーは、目標復旧時間 (RTO) と目標復旧時点 (RPO) の異なる側面に対応します。詳細については、[RTO と RPO の例](</ja/best-practises/what-is-rpo-and-rto-with-examples/>)を参照してください。

  * **高可用性（SafeKit 経由）：** 目標は**インスタントリカバリ**です。SafeKit は、お客様の環境のライブで同期されたコピーを維持します。RTO はほぼゼロです。RPO はゼロです。サーバーに障害が発生した場合、アプリケーションはセカンダリノードで直ちに再開されるため、切り替え中にサービスの中断やデータ損失が発生することはありません。
  * **バックアップソリューション：** その目標は**データのレジリエンス**です。HA がサービスを「ライブ」に保つのに対し、バックアップは「不変の」履歴を作成します。バックアップは、ライブデータ自体が侵害された場合のセーフティネットです。ウイルスや偶発的な削除が発生する前の特定の時点から、データベースのクリーンなバージョンを復元できます。


## HADR アーキテクチャの比較：高速ネットワークと低速ネットワーク {#hadr-architectures-comparison}

基準 | 高速ネットワーク（LAN/VLAN） | ネットワーク（WAN）が遅い  
---|---|---  
主な範囲 | ローカル冗長性と高可用性 | サイト間ディザスタリカバリ  
ユースケース | 同一データセンターまたはキャンパス | リモートデータセンターまたはクラウドリージョン  
レプリケーションの種類 | 同期（リアルタイム） | 非同期/バックアップ  
RPO（データ損失） | ゼロ (RPO = 0) | 潜在的なデータ損失 (RPO > 0)  
フェイルオーバープロセス | 自動 | 手動（Admin 判断）  
交通経路の変更 | 仮想 IP アドレス（VIP） | DNS レベル（TTL に依存）  
レイテンシ要件 | 低（通常 5 ミリ秒未満） | 高レイテンシに対応  
主な回復目標 | 即時事業継続 | データの安全性と保存  
  
## ビデオガイド：SafeKit で HADR を実装する方法 {#videoguide-hadr-safekit}

###  SafeKit を使用した HADR の実装：同期レプリケーションとフェイルオーバー {#how-to-implement-hadr-with-safekit-synchronous-replication--failover}

SafeKit を使用して、**高可用性 (HA)** と**ディザスタリカバリ (DR)** を単一の HADR 戦略に統合する方法を学びます。このビデオガイドでは、共有ディスクを必要とせずに 100% のアプリケーション稼働時間を実現するために必要なアーキテクチャについて説明します。

### 動画ハイライト {#video-highlights}

  1. 🎬 [SafeKit HADR over ストレッチ VLAN の紹介](<https://www.youtube.com/watch?v=g5zcTjiY7T4&t=0s>) (1:06)
  2. 🎬 [同期ミラーリングとダブル承認の仕組み](<https://www.youtube.com/watch?v=g5zcTjiY7T4&t=65s>) (1:41)
  3. 🎬 [フェイルオーバーの仕組み：Gratuitous ARP（GARP）と仮想 IP](<https://www.youtube.com/watch?v=g5zcTjiY7T4&t=166s>) (2:10)
  4. 🎬 [低速 WAN 向けの設計：HA とバックアップ戦略](<https://www.youtube.com/watch?v=g5zcTjiY7T4&t=296s>) (2:45)


### SafeKit ビデオ：SafeKit で高可用性とディザスタリカバリ（HADR）を実装する方法 (7:40) {#safekit-video-how-to-implement-high-availability-and-disaster-recovery-hadr-with-safekit-740}

{{< safekit-video >}}




{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}