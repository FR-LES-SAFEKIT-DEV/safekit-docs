---
title: "共有ストレージ不要の Hyper-V フェイルオーバークラスター"
canonical: "https://safekit.eviden.com/ja/solutions/hyper-v-replication-automatic-failover-load-balancing/"
description: "SafeKit による Hyper-V の高可用性：2 台のサーバーで仮想マシンの同期レプリケーションと自動フェイルオーバーを実現。SAN、クォーラム監視、Active Directory は不要です。"
category: "solutions"
lang: "ja"
topics: "Hyper-V 環境で SafeKit が保護するもの, hyperv.safe モジュールの仕組み, Hyper-V のフェイルオーバー時の動作, Hyper-V のネイティブ高可用性と SafeKit, 市場の VM HA ソリューションの比較, SafeKit が Hyper-V に適さないケース, Hyper-V 高可用性に関する FAQ, 関連ページ"
hashpart: "safekit-hyperv-ha-cluster, hyperv-safe-module, safekit-hyperv-ha-how-it-works, safekit-hyperv-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, hyperv-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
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
schemaApplications: ["Hyper-V"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Hyper-V Replica", "maker": "Microsoft"}]
---

# 共有ストレージ不要の Hyper-V フェイルオーバークラスター {#hyper-v-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

SAN 不要の Hyper-V 高可用性：SafeKit が 2 台のサーバー間で仮想マシンをリアルタイムにレプリケートし、障害時に自動で再起動します。

</div>

![SafeKit による仮想マシンの高可用性：2 台のハイパーバイザーホスト間で仮想マシンを複製し、障害後に 2 台目で再起動](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit Hyper-V 高可用性クラスター：VM のリアルタイムレプリケーションと自動フェイルオーバー](/images/ja/safekit-vm-repli-720-720.svg "w:512")

## Hyper-V 環境で SafeKit が保護するもの {#safekit-hyperv-ha-cluster}

Hyper-V の役割は両方の Windows サーバーにインストールします。SafeKit は各仮想マシン（VM）のフォルダーをレプリケートします。このフォルダーには **VM のすべてのファイル** が含まれている必要があります。

  * **VM の構成**（`.vmcx`、`.vmrs`）
  * **仮想ハードディスク**（`.vhdx`）
  * VM の **運用チェックポイント**

VM は一方のサーバーにだけ作成します。もう一方のサーバーには、空のフォルダーだけを作成します。フェイルオーバー時に、SafeKit はレプリケートされた構成から、もう一方のサーバーの Hyper-V に VM を登録し、起動します。

レプリケーションは同期型で、ファイルの NTFS アクセス許可を含めてバイトレベルで行われます。仮想ディスクへの書き込みは、両方のサーバーに書き込まれた時点で初めて完了が通知されます。そのため、VM が書き込んだデータが失われることはありません（RPO = 0）。

VM は自身の IP アドレスを保持します。フェイルオーバー後、VM は同じ IP アドレスでもう一方のサーバー上で再起動します。仮想 IP アドレスを構成する必要はありません。両方のサーバーは同じ LAN または VLAN 上にあり、仮想スイッチの名前も同じである必要があります。

各 VM は専用の SafeKit モジュールで動作します（最大 32 VM）。VM ごとにプライマリサーバーを選択できるため、両方のサーバーで VM を実行できます（アクティブ/アクティブ）。

<a class="btn-quick-install" href="/ja/quick-install/safekit-quick-installation-guide-with-hyper-v/">⚡ クイックインストールガイド：Hyper-V (hyperv.safe) ></a>

## hyperv.safe モジュールの仕組み {#hyperv-safe-module}

**hyperv.safe** モジュールは、Windows 上の Hyper-V 用にすぐに使える SafeKit の構成です。SafeKit Web コンソールで、いくつかの値を設定します。

| 設定 | hyperv.safe での値 |
|---|---|
| `VM_PATH` | レプリケーション対象フォルダーのルートです。例：`D:\Repli-Hyper-V` |
| `VM_NAME` | VM の Hyper-V 名です。例：`VM1`。SafeKit はフォルダー `VM_PATH\VM_NAME` をレプリケートします。 |
| `NORMAL_STOP` と `FORCE_STOP` | デフォルトは `stop` です。ゲスト OS がシャットダウンされます。`save` は VM の状態を保存し、`off` は VM の電源を切ります。 |
| 起動 | `start_prim` は Hyper-V 管理サービスを起動し、このサーバーにまだ登録されていなければ VM を登録して起動します。通常の起動に失敗した場合は、保存された状態を削除して、VM を再度起動します。 |
| ブート時の起動 | SafeKit は VM の **Automatic Start Action** を **Nothing** に設定します。VM を起動するのは Hyper-V ホストではなく SafeKit です。 |
| VM チェッカー | カスタムチェッカー（`vmcheck.ps1`）は、VM の **Hyper-V Heartbeat Service** を使用します。VM が応答しなくなった場合（ロック、クラッシュ、停止）、SafeKit は同じサーバーで VM を再起動します。24 時間以内に 3 回再起動すると、VM はもう一方のサーバーにフェイルオーバーします。`stopstart` アクションの場合は、すぐにフェイルオーバーします。チェッカーは VM の起動を 50 秒間待ちます（`-InitialGrace 10`、5 秒単位）。 |
| 既存の VM | VM のファイルが複数のフォルダーに分かれている場合は、VM を 1 つのフォルダーにエクスポートしてから、再度インポートします。モジュールの `preparevm.ps1` スクリプトがこの処理を行います。 |

レプリケーション対象フォルダーは **NTFS** ボリューム上に置く必要があります。ReFS はサポートされていません。**運用チェックポイント** だけを使用してください。標準チェックポイントはサポートされていません。

モジュールのスクリプトは、あらゆる Hyper-V VM に使える汎用スクリプトです。スクリプトを作成する必要はありません。特定の手順が必要な場合は、Web コンソールからカスタマイズできます。

### VM 内で動作するアプリケーションの保護 {#hyperv-applications-in-the-vm}

VM レベルの高可用性では、SafeKit は VM 全体（OS、アプリケーション、そのデータ）を再起動します。アプリケーションについて知っておく必要はありません。

VM チェッカーは、VM の停止、クラッシュ、ロックを検出します。動作中の VM 内でアプリケーションに障害が発生しても、それは検出しません。これを検出するには、次のチェッカーを追加します。

  * **TCP チェッカー：** VM の IP アドレスとアプリケーションのポートに TCP チェッカーを追加します。
  * **カスタムチェッカー：** SQL クエリや HTTP リクエストなどでアプリケーションをテストするスクリプトを追加します。

チェッカーが障害を検出すると、SafeKit は同じサーバーで VM を再起動するか、もう一方のサーバーにフェイルオーバーします。

## Hyper-V のフェイルオーバー時の動作 {#safekit-hyperv-ha-how-it-works}

  1. **通常運用：** VM はプライマリサーバーで動作します。SafeKit は、VM のファイルへのすべての書き込みを、リアルタイムでセカンダリサーバーにレプリケートします。
  2. **障害：** プライマリサーバーが停止すると、セカンダリサーバーがそれを検出します（デフォルトで 30 秒）。VM が Hyper-V のハートビートに応答しなくなった場合、SafeKit はまず同じサーバーで VM を再起動します。
  3. **フェイルオーバー：** セカンダリサーバーは、必要に応じて Hyper-V に VM を登録し、手元にある最新の VM ファイルのコピーから VM を起動します。
  4. **リカバリ：** ゲスト OS は、電源障害の後と同じように起動します。VM 内のファイルシステムとデータベースは、通常のクラッシュリカバリを実行します。すべての書き込みは同期レプリケーションされているため、コミット済みのデータが失われることはありません。
  5. **フェイルバック：** 最初のサーバーが復旧すると、SafeKit は変更されたデータだけをバックグラウンドで再同期します。その間も VM は動作し続けます。

フェイルオーバー時間は、検出時間に VM の起動時間を加えたものです。

Web コンソールから、計画メンテナンスのために VM をもう一方のサーバーに移動することもできます。SafeKit は VM を正常にシャットダウンし、もう一方のサーバーで起動します。これはライブマイグレーションではありません。VM は再起動します。

## Hyper-V のネイティブ高可用性と SafeKit {#safekit-hyperv-ha-comparison}

Windows Server には、Hyper-V 向けのネイティブの高可用性オプションがあります。多数のホストとライブマイグレーションを備えた大規模クラスターには、それらが適切な選択です。共有ストレージ、クォーラム監視、Active Directory を使わない 2 台構成の Hyper-V クラスターが必要な場合は、**SafeKit** の方がシンプルです。

ソリューション | 自動フェイルオーバー | 最小構成 | 備考  
---|---|---|---  
Hyper-V + Windows Server Failover Clustering（SAN 上） | あり | サーバー 2 台 + 共有ストレージ + クォーラム監視 | 通常は Active Directory が必要（Windows Server 2025 以降、Hyper-V でワークグループクラスターをサポート）  
Hyper-V + Storage Spaces Direct | あり | サーバー 2 台 + クォーラム監視 | Windows Server Datacenter エディション  
Hyper-V Replica | なし：手動フェイルオーバー | サーバー 2 台 | 非同期レプリケーション（30 秒、5 分または 15 分ごと）：最近のデータが失われる可能性がある  
SafeKit | あり | サーバー 2 台 | ファイルの同期レプリケーションと VM のフェイルオーバーを 1 つの製品で実現。監視も Active Directory も不要。Windows Server または Windows 11 上の Hyper-V

{{%  insert-safekit-comparison-vm-ha-ja  %}}

## SafeKit が Hyper-V に適さないケース {#safekit-ha-limitations}

  * **3 台以上のホスト、または多数のホスト間でのライブマイグレーションが必要な場合：** 共有ストレージまたは Storage Spaces Direct を使用する Windows Server Failover Clustering を使用してください。
  * **アプリケーションが VM の再起動を許容できない場合：** SafeKit のフェイルオーバーでは VM が再起動します。フェイルオーバーを短くするには、アプリケーションレベルのモジュールでアプリケーション自体を保護してください。たとえば、[SQL Server](/ja/solutions/sql-server-high-availability-synchronous-replication-failover/) モジュールです。
  * **VM のファイルが ReFS 上にある場合、または標準チェックポイントを使用している場合：** ファイルを NTFS ボリュームに移動し、運用チェックポイントを使用してください。
  * **2 つのサイトが遠く離れている場合：** 同期レプリケーションには低いレイテンシーが必要です。一般的にはラウンドトリップ時間が 5 ms 未満です。レイテンシーが高い場合は、Hyper-V Replica などの非同期レプリケーションを使用してください。
  * **VM が非常に大きい場合：** 障害後の再同期には、1 Gb/s ネットワークで 1 TB あたり約 3 時間、10 Gb/s で 1 TB あたり約 1 時間かかります。

すべての制限事項については、[Hyper-V クイックインストールガイド](/ja/quick-install/safekit-quick-installation-guide-with-hyper-v/#safekit-ha-limitations)を参照してください。

## Hyper-V 高可用性に関する FAQ {#hyperv-ha-faq}

### Active Directory、SAN、クォーラム監視は必要ですか？ {#hyperv-no-ad-san-witness}

いいえ。SafeKit は Windows Server Failover Clustering を使用しません。2 台のサーバーは、ローカルディスクだけを使用したワークグループ構成にできます。クォーラム監視の代わりに、スプリットブレインチェッカーを使用します。

### 両方のサーバーで同時に VM を実行できますか？ {#hyperv-active-active}

はい。VM ごとに hyperv.safe モジュールを 1 つデプロイし、そのプライマリサーバーを選択します。たとえば、VM 1 はサーバー 1 で、VM 2 はサーバー 2 で動作します。各 VM はもう一方のサーバーにレプリケートされ、それぞれ独立してフェイルオーバーします。

### フェイルオーバー後も VM は IP アドレスを保持しますか？ {#hyperv-ip-address}

はい。VM は同じ IP アドレスでもう一方のサーバー上で再起動します。両方のサーバーは同じ LAN または VLAN 上にある必要があります。また、VM が使用する仮想スイッチは、両方のサーバーで同じ名前である必要があります。

### VM チェッカーは何を監視しますか？ {#hyperv-heartbeat-checker}

VM 内で動作する統合サービスである Hyper-V Heartbeat Service を使用します。VM がハートビートに応答しない場合、SafeKit は VM を再起動します。メンテナンスの際は、VM を停止する前、またはチェックポイントを復元する前に、チェッカーを一時停止してください。

### どのゲスト OS がサポートされていますか？ {#hyperv-guest-os}

SafeKit はゲスト OS に依存しません。VM のファイルをレプリケートし、Hyper-V で VM を起動するため、Windows の VM も Linux の VM も同じ方法で保護されます。VM チェッカーは Hyper-V Heartbeat Service を使用するため、VM 内の Hyper-V 統合サービスを有効のままにしておいてください。統合サービスは Windows と最近の Linux カーネルに組み込まれています。

### VM 内のアプリケーションを保護できますか？ {#hyperv-application-protection}

はい。[VM 内で動作するアプリケーションの保護](#hyperv-applications-in-the-vm)を参照してください。

## 関連ページ {#related-pages}

  * [クイックインストールガイド：Hyper-V (hyperv.safe)](/ja/quick-install/safekit-quick-installation-guide-with-hyper-v/)
  * [KVM の高可用性](/ja/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [mirror クラスターのアーキテクチャ：リアルタイムレプリケーションとフェイルオーバー](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [VM レベルとアプリケーションレベルの高可用性：どちらを選ぶべきか？](/ja/best-practises/vm-ha-vs-application-ha/)
  * [SQL Server の高可用性](/ja/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Oracle の高可用性](/ja/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [PostgreSQL の高可用性](/ja/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [SafeKit のすべての高可用性ソリューション](/ja/solutions/)

Microsoft、Windows Server、Hyper-V は、Microsoft グループ企業の商標です。

{{%  insert-safekit-4-buttons-ja  %}}