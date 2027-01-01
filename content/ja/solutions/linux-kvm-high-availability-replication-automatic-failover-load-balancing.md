---
title: "共有ストレージ不要の Linux KVM フェイルオーバークラスター"
canonical: "https://safekit.eviden.com/ja/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "SafeKit による KVM の高可用性：2 台のサーバーで Linux KVM 仮想マシンの同期レプリケーションと自動フェイルオーバーを実現。SAN、Ceph、DRBD は不要です。"
category: "solutions"
lang: "ja"
topics: "KVM 環境で SafeKit が保護するもの, kvm.safe モジュールの仕組み, KVM のフェイルオーバー時の動作, KVM のネイティブ高可用性と SafeKit, 市場の VM HA ソリューションの比較, SafeKit が KVM に適さないケース, KVM 高可用性に関する FAQ, 関連ページ"
hashpart: "safekit-kvm-ha-cluster, kvm-safe-module, safekit-kvm-ha-how-it-works, safekit-kvm-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, kvm-ha-faq, related-pages"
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
schemaApplications: ["KVM"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Proxmox VE HA", "maker": "Proxmox Server Solutions"}, {"name": "Ceph", "maker": "Ceph Foundation"}]
---

# 共有ストレージ不要の Linux KVM フェイルオーバークラスター {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

SAN 不要の KVM 高可用性：SafeKit が 2 台のサーバー間で Linux 仮想マシンをリアルタイムにレプリケートし、障害時に自動で再起動します。

</div>

![SafeKit による仮想マシンの高可用性：2 台のハイパーバイザーホスト間で仮想マシンを複製し、障害後に 2 台目で再起動](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit KVM 高可用性クラスター：VM のリアルタイムレプリケーションと自動フェイルオーバー](/images/ja/safekit-kvm-repli-720-720.svg "w:512")

## KVM 環境で SafeKit が保護するもの {#safekit-kvm-ha-cluster}

KVM と libvirt は両方の Linux サーバーにインストールします。SafeKit は各仮想マシン（VM）のフォルダーをレプリケートします。このフォルダーには次のものが含まれます。

  * VM の **仮想ディスク**（`.qcow2` または raw イメージファイル）
  * オプションで、VM の libvirt **スナップショットメタデータ**（`/var/lib/libvirt/qemu/snapshot/<VM>`）

VM の定義（libvirt の XML ファイル）はレプリケートされません。同じ XML ファイルから、`virsh define` で両方のサーバーに VM を定義します。一方のサーバーで VM の構成を変更した場合は、もう一方のサーバーにも同じ変更を適用してください。

レプリケーションは同期型で、バイトレベルで行われます。仮想ディスクへの書き込みは、両方のサーバーに書き込まれた時点で初めて完了が通知されます。そのため、VM が書き込んだデータが失われることはありません（RPO = 0）。

VM は自身の IP アドレスを保持します。フェイルオーバー後、VM は同じ IP アドレスでもう一方のサーバー上で再起動します。仮想 IP アドレスを構成する必要はありません。両方のサーバーは同じ LAN または VLAN 上にある必要があります。

各 VM は専用の SafeKit モジュールで動作します（最大 32 VM）。VM ごとにプライマリサーバーを選択できるため、両方のサーバーで VM を実行できます（アクティブ/アクティブ）。

<a class="btn-quick-install" href="/ja/quick-install/safekit-quick-installation-guide-with-kvm/">⚡ クイックインストールガイド：KVM (kvm.safe) ></a>

## kvm.safe モジュールの仕組み {#kvm-safe-module}

**kvm.safe** モジュールは、Linux 上の KVM 用にすぐに使える SafeKit の構成です。SafeKit Web コンソールで、`VM_PATH` と `VM_NAME` の 2 つの値を設定します。

| 設定 | kvm.safe での値 |
|---|---|
| `VM_PATH` | デフォルトは `/var/lib/libvirt/images` です。レプリケーション対象フォルダーのルートです。 |
| `VM_NAME` | デフォルトは `vm1` です。VM の libvirt 名です。SafeKit はフォルダー `VM_PATH/VM_NAME` をレプリケートします。 |
| 起動 | `start_prim` は `virsh start` を実行し、VM が `running` 状態になることを確認します。この状態にならない場合、SafeKit はエラーをログに記録し、モジュールを停止します。 |
| 停止 | `stop_prim` は `virsh shutdown` を実行します。ゲスト OS は正常にシャットダウンされます。強制停止では `virsh destroy --graceful` を実行します。 |
| VM チェッカー | カスタムチェッカー（`vmcheck`）が、`virsh domstate` で 5 秒ごとに VM の状態を読み取ります。VM が動作していない場合、SafeKit は同じサーバーで VM を再起動します。24 時間以内に 3 回再起動すると、VM はもう一方のサーバーにフェイルオーバーします。`stopstart` アクションの場合は、すぐにフェイルオーバーします。 |
| ブート時の起動 | 両方のサーバーで、VM の libvirt 自動起動を無効にします（`virsh autostart <VM> --disable`）。VM は SafeKit が起動します。 |
| スナップショット | VM の libvirt スナップショットをレプリケートするには、モジュールの 2 つ目のレプリケーション対象フォルダー（`/var/lib/libvirt/qemu/snapshot/VM_NAME`）を有効にします。 |

モジュールを構成する前に、各 VM を専用のフォルダーに配置してください。たとえば、`vm1.qcow2` を `/var/lib/libvirt/images/vm1/` に移動し、`virsh edit` でディスクのパスを変更します。クラッシュ後のデータ整合性を確保するため、ディスクキャッシュを `none`（`cache='none'`）に設定してください。

`start_prim` スクリプトと `stop_prim` スクリプトは、あらゆる KVM VM に使える汎用スクリプトです。スクリプトを作成する必要はありません。特定の手順が必要な場合は、Web コンソールからカスタマイズできます。

### VM 内で動作するアプリケーションの保護 {#kvm-applications-in-the-vm}

VM レベルの高可用性では、SafeKit は VM 全体（OS、アプリケーション、そのデータ）を再起動します。アプリケーションについて知っておく必要はありません。

VM チェッカーは、VM の停止やクラッシュを検出します。動作中の VM 内でアプリケーションに障害が発生しても、それは検出しません。これを検出するには、次のチェッカーを追加します。

  * **TCP チェッカー：** VM の IP アドレスとアプリケーションのポートに TCP チェッカーを追加します。
  * **カスタムチェッカー：** SQL クエリや HTTP リクエストなどでアプリケーションをテストするスクリプトを追加します。

チェッカーが障害を検出すると、SafeKit は同じサーバーで VM を再起動するか、もう一方のサーバーにフェイルオーバーします。

## KVM のフェイルオーバー時の動作 {#safekit-kvm-ha-how-it-works}

  1. **通常運用：** VM はプライマリサーバーで動作します。SafeKit は、仮想ディスクへのすべての書き込みを、リアルタイムでセカンダリサーバーにレプリケートします。
  2. **障害：** プライマリサーバーが停止すると、セカンダリサーバーがそれを検出します（デフォルトで 30 秒）。VM が停止またはクラッシュした場合、SafeKit はまず同じサーバーで VM を再起動します。
  3. **フェイルオーバー：** セカンダリサーバーは、手元にある最新の仮想ディスクのコピーから、`virsh start` で VM を起動します。
  4. **リカバリ：** ゲスト OS は、電源障害の後と同じように起動します。VM 内のファイルシステムとデータベースは、通常のクラッシュリカバリを実行します。すべての書き込みは同期レプリケーションされているため、コミット済みのデータが失われることはありません。
  5. **フェイルバック：** 最初のサーバーが復旧すると、SafeKit は変更されたデータだけをバックグラウンドで再同期します。その間も VM は動作し続けます。

フェイルオーバー時間は、検出時間に VM の起動時間を加えたものです。

Web コンソールから、計画メンテナンスのために VM をもう一方のサーバーに移動することもできます。SafeKit は VM を正常にシャットダウンし、もう一方のサーバーで起動します。これはライブマイグレーションではありません。VM は再起動します。

## KVM のネイティブ高可用性と SafeKit {#safekit-kvm-ha-comparison}

Linux には、KVM 向けの高可用性スタックがいくつかあります。多数のホストとライブマイグレーションを備えた大規模クラスターには、それらが適切な選択です。共有ストレージ、分散ストレージ、クォーラムデバイスを使わない 2 台構成の KVM クラスターが必要な場合は、**SafeKit** の方がシンプルです。

ソリューション | 自動フェイルオーバー | 最小構成 | 備考  
---|---|---|---  
Pacemaker + DRBD | あり | サーバー 2 台 + フェンシング（STONITH）、多くの場合クォーラムデバイスも必要 | 構成するコンポーネントが多い：Corosync、Pacemaker、DRBD、libvirt リソース  
Proxmox VE HA + Ceph | あり | サーバー 3 台 | 分散ストレージ（Ceph）  
Proxmox VE HA + ZFS レプリケーション | あり | サーバー 3 台（またはサーバー 2 台 + 外部 QDevice） | 非同期レプリケーション（1 分以上の間隔）：最後のレプリケーション以降に書き込まれたデータは失われる可能性がある  
SafeKit | あり | サーバー 2 台 | ファイルの同期レプリケーションと VM のフェイルオーバーを 1 つの製品で実現。クォーラムデバイス不要

{{%  insert-safekit-comparison-vm-ha-ja  %}}

## SafeKit が KVM に適さないケース {#safekit-ha-limitations}

  * **3 台以上のホスト、または多数のホスト間でのライブマイグレーションが必要な場合：** 共有ストレージまたは分散ストレージを使用する KVM クラスター（Ceph を使用した Proxmox VE など）を使用してください。
  * **アプリケーションが VM の再起動を許容できない場合：** SafeKit のフェイルオーバーでは VM が再起動します。フェイルオーバーを短くするには、アプリケーションレベルのモジュールでアプリケーション自体を保護してください。たとえば、[PostgreSQL](/ja/solutions/postgresql-high-availability-synchronous-replication-failover/) モジュールや [MySQL](/ja/solutions/mysql-high-availability-synchronous-replication-failover/) モジュールです。
  * **仮想ディスクがファイルではない場合：** SafeKit はファイルのフォルダーをレプリケートします。LVM 論理ボリューム、Ceph RBD、iSCSI LUN に格納された VM ディスクは、事前にイメージファイルに変換する必要があります。
  * **2 つのサイトが遠く離れている場合：** 同期レプリケーションには低いレイテンシーが必要です。一般的にはラウンドトリップ時間が 5 ms 未満です。レイテンシーが高い場合は、非同期レプリケーションを使用してください。
  * **VM が非常に大きい場合：** 障害後の再同期には、1 Gb/s ネットワークで 1 TB あたり約 3 時間、10 Gb/s で 1 TB あたり約 1 時間かかります。

すべての制限事項については、[KVM クイックインストールガイド](/ja/quick-install/safekit-quick-installation-guide-with-kvm/#safekit-ha-limitations)を参照してください。

## KVM 高可用性に関する FAQ {#kvm-ha-faq}

### 共有ストレージ、Ceph、DRBD は必要ですか？ {#kvm-no-shared-storage}

いいえ。SafeKit は、2 台のサーバーのローカルディスク間で VM のファイルをレプリケートします。管理すべき SAN、分散ストレージ、独立したレプリケーション層はありません。

### 両方のサーバーで同時に VM を実行できますか？ {#kvm-active-active}

はい。VM ごとに kvm.safe モジュールを 1 つデプロイし、そのプライマリサーバーを選択します。たとえば、VM 1 はサーバー 1 で、VM 2 はサーバー 2 で動作します。各 VM はもう一方のサーバーにレプリケートされ、それぞれ独立してフェイルオーバーします。

### フェイルオーバー後も VM は IP アドレスを保持しますか？ {#kvm-ip-address}

はい。VM は同じ IP アドレスでもう一方のサーバー上で再起動します。両方のサーバーは同じ LAN または VLAN 上にある必要があります。

### どのゲスト OS がサポートされていますか？ {#kvm-guest-os}

SafeKit はゲスト OS に依存しません。仮想ディスクをレプリケートし、libvirt で VM を起動するため、Linux の VM も Windows の VM も同じ方法で保護されます。

### VM 内のアプリケーションを保護できますか？ {#kvm-application-protection}

はい。[VM 内で動作するアプリケーションの保護](#kvm-applications-in-the-vm)を参照してください。

## 関連ページ {#related-pages}

  * [クイックインストールガイド：KVM (kvm.safe)](/ja/quick-install/safekit-quick-installation-guide-with-kvm/)
  * [Hyper-V の高可用性](/ja/solutions/hyper-v-replication-automatic-failover-load-balancing/)
  * [mirror クラスターのアーキテクチャ：リアルタイムレプリケーションとフェイルオーバー](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [VM レベルとアプリケーションレベルの高可用性：どちらを選ぶべきか？](/ja/best-practises/vm-ha-vs-application-ha/)
  * [SQL Server の高可用性](/ja/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Oracle の高可用性](/ja/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [PostgreSQL の高可用性](/ja/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [SafeKit のすべての高可用性ソリューション](/ja/solutions/)

{{%  insert-safekit-4-buttons-ja  %}}