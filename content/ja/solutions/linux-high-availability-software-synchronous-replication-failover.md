---
title: "Linux 高可用性ソフトウェア：フェイルオーバークラスター、SAN 不要"
canonical: "https://safekit.eviden.com/ja/solutions/linux-high-availability-software-synchronous-replication-failover/"
description: "あらゆるアプリケーション向けの Linux 高可用性ソフトウェア：同期レプリケーション、仮想 IP、自動フェイルオーバーを備えた 2 ノードクラスター。SAN も Pacemaker も不要です。"
category: "solutions"
lang: "ja"
topics: "Linux 環境で SafeKit が保護するもの, Linux での mirror.safe モジュールの仕組み, Linux 向け SafeKit mirror クラスターはどのように動作しますか？, Linux のネイティブ高可用性と SafeKit, SafeKit が Linux に適さないケース, Linux 高可用性に関する FAQ, 関連ページ"
hashpart: "what-safekit-protects-linux, linux-mirror-safe-module, safekit-mirror-cluster, native-linux-high-availability-vs-safekit, safekit-ha-limitations, linux-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "SafeKit による Linux の高可用性：コマンドラインアプリケーションを実行する 2 台のサーバーがリアルタイムにレプリケーションし、ユーザーは仮想 IP で接続"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Linux 高可用性ソフトウェア：フェイルオーバークラスター、SAN 不要 {#linux-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit は Linux 向けの高可用性ソフトウェアです。2 台のサーバーによる mirror クラスターで、あらゆるアプリケーションを保護します。同期レプリケーション、仮想 IP アドレス、自動フェイルオーバーを備え、共有ストレージは不要です。

サーバーまたはアプリケーションに障害が発生すると、SafeKit は仮想 IP アドレスを移動し、もう一方のサーバーで最新のデータを使ってアプリケーションを再起動します。

</div>

![SafeKit による Linux の高可用性：コマンドラインアプリケーションを実行する 2 台のサーバーがリアルタイムにレプリケーションし、ユーザーは仮想 IP で接続](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![Linux 向け SafeKit mirror クラスター：仮想 IP、自動フェイルオーバー、自動フェイルバック、リアルタイムレプリケーション](/images/ja/safekit-linux-app-1024.svg "w:512")

## Linux 環境で SafeKit が保護するもの {#what-safekit-protects-linux}

アプリケーションは両方のサーバーに同じ方法でインストールします。SafeKit は、アプリケーションのソフトウェアやオペレーティングシステムをレプリケートしません。レプリケートするのは、アプリケーションの稼働中に変更されるフォルダーだけです。たとえば `/var/lib/<app>`、`/etc/<app>`、`/opt/<app>/data` などです。

  * データベースを含む、アプリケーションの **データ**
  * アプリケーションの **構成ファイル**
  * アプリケーションの **ログ**、またはフェイルオーバー後も残す必要があるその他のフォルダー

レプリケーションは同期型で、ファイル内のバイトレベルで行われます。書き込みは両方のサーバーに書き込まれた時点で初めて完了が通知されます。そのため、フェイルオーバー時にデータが失われることはありません（RPO = 0）。フォルダーはアプリケーションが想定する場所にそのまま置かれます。共有ディスクに移動する必要はありません。

クライアントは **仮想 IP アドレス** を介してアプリケーションに接続します。フェイルオーバー後も同じアドレスに再接続するため、クライアント側の変更は不要です。

<a class="btn-quick-install" href="/ja/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/">⚡ クイックインストールガイド：Linux (mirror.safe) ></a>

## Linux での mirror.safe モジュールの仕組み {#linux-mirror-safe-module}

**mirror.safe** モジュールは、あらゆる Linux アプリケーション向けの SafeKit の汎用モジュールです。SafeKit に付属しています。SafeKit Web コンソールでカスタマイズする空のモジュールで、サービスもレプリケーション対象フォルダーも事前に設定されていません。アプリケーションの値を入力するだけで、スクリプトを作成する必要はありません。

| 設定 | 値 |
|---|---|
| SafeKit が起動するサービス（SERVICES マクロ） | デフォルトでは空です。アプリケーションの systemd サービス名を、起動順にカンマ区切りで入力します。 |
| ブート時の起動 | SafeKit はこれらのサービスのブート時の起動を **無効化** します。サービスを起動するのは SafeKit だけで、プライマリサーバー上でのみ起動します。 |
| 仮想 IP アドレス | 2 台のサーバーと同じサブネット内のアドレスです。クライアントはこのアドレス、またはこのアドレスを指す DNS 名を使用します。クラウドでは、クラウドのロードバランサーが仮想 IP アドレスの代わりになります。 |
| レプリケーション対象フォルダー | デフォルトでは空です。アプリケーションのデータ、構成、ログのフォルダーを入力します。これらのフォルダーは両方のサーバーに存在する必要があります。 |
| プロセスチェッカー | デフォルトではありません。アプリケーションのプロセスを追加します。監視対象のプロセスが停止すると、SafeKit はアプリケーションを再起動します。 |
| `start_prim` スクリプトと `stop_prim` スクリプト | ほかのアプリケーションモジュールと同じです。SERVICES リストの順にサービスを起動し、逆の順に停止します。サービスが起動しない場合、SafeKit はモジュールを停止し、エラーをログに記録します。Web コンソールで編集できます。たとえば、独自の起動コマンドと停止コマンドを実行できます。 |

### アプリケーション全体の保護 {#linux-application-protection}

  * **複数のサービス：** アプリケーションのすべてのサービスを SERVICES マクロに列挙します。たとえば、データベースサービス、次にアプリケーションサーバー、次に Web フロントエンドの順です。SafeKit はこの順にサービスを起動し、まとめてフェイルオーバーします。
  * **systemd サービスではないアプリケーション：** 起動コマンドと停止コマンドを `start_prim` スクリプトと `stop_prim` スクリプトに記述します。
  * **アプリケーションチェッカー：** プロセスチェッカーに加えて、アプリケーションのポートに TCP チェッカーを追加するか、カスタムチェッカーを追加します。カスタムチェッカーは、HTTP リクエストや SQL クエリなどでアプリケーションをテストするために作成するスクリプトです。チェッカーが障害を検出すると、SafeKit はアプリケーションを同じサーバーで再起動するか、もう一方のサーバーにフェイルオーバーします。

## Linux 向け SafeKit mirror クラスターはどのように動作しますか？ {#safekit-mirror-cluster}

  1. **通常運用：** アプリケーションはプライマリサーバーで動作します。SafeKit は、レプリケーション対象フォルダーへのすべての書き込みを、リアルタイムかつ同期でセカンダリサーバーにレプリケートします（RPO = 0）。
  2. **障害：** プライマリサーバーが停止すると、セカンダリサーバーがそれを検出します（デフォルトで 30 秒）。チェッカーがアプリケーションの障害を検出した場合、SafeKit はまず同じサーバーでアプリケーションを再起動します。
  3. **フェイルオーバー：** セカンダリサーバーが仮想 IP アドレスを引き継ぎ、`start_prim` を実行します。`start_prim` がアプリケーションのサービスを起動します。
  4. **リカバリ：** アプリケーションは、電源障害の後と同じように、最新のデータで起動します。データベースは通常のクラッシュリカバリを実行します。
  5. **フェイルバック：** 最初のサーバーが復旧すると、SafeKit は変更されたデータだけをバックグラウンドで再同期します。その間もアプリケーションは動作し続けます。

フェイルオーバー時間は、検出時間にアプリケーションの起動時間を加えたものです。

レプリケーション、ハートビート、スプリットブレイン対策の詳細については、[mirror クラスターのアーキテクチャ](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)を参照してください。

## Linux のネイティブ高可用性と SafeKit {#native-linux-high-availability-vs-safekit}

Linux にはネイティブの高可用性ツールがあります。3 台以上のノードを実行する場合や、独自のクラスタースタックを構築する場合など、状況によってはそれが適切な選択です。共有ストレージなしで、アプリケーションをそのファイルとともに保護する 2 ノードの単一製品を使いたい場合は、**SafeKit** の方がシンプルです。

ソリューション | 自動フェイルオーバー | 最小構成 | 備考  
---|---|---|---  
Pacemaker + Corosync + DRBD | あり | サーバー 2 台（クォーラムデバイス推奨） | 複数のツールの構成が必要。フェンシング必須  
SafeKit | あり | サーバー 2 台 | アプリケーション全体をフェイルオーバー：アプリケーションサービスとそのデータフォルダー。レプリケーション、仮想 IP、フェイルオーバーを 1 つの製品で実現  

DRBD は LINBIT の登録商標です。

## SafeKit が Linux に適さないケース {#safekit-ha-limitations}

  * **3 台以上のノード、または同じアプリケーションのスケールアウトが必要な場合：** クラスタースタック、またはアプリケーションのネイティブクラスタリングを使用してください。SafeKit の mirror モジュールは 2 台のサーバーで動作します。
  * **アプリケーションがデータを保持しない場合：** ロードバランサーの背後に複数のインスタンスを置くだけで十分な場合があります。SafeKit は、ステートレスなアプリケーション向けに、負荷分散を備えた [farm クラスター](/ja/architectures/network-load-balancing-cluster/)も提供しています。
  * **2 つのサイトが遠く離れている場合：** 同期レプリケーションには低いレイテンシーが必要です。一般的にはラウンドトリップ時間が 5 ms 未満です。レイテンシーが高い場合は、非同期レプリケーションを使用してください。
  * **データボリュームが非常に大きい場合、または数百万のファイルを含む場合：** 障害後の再同期には、1 Gb/s ネットワークで 1 TB あたり約 3 時間、10 Gb/s で 1 TB あたり約 1 時間かかります。ファイル数が約 1,000,000 を超える場合も、再同期に時間がかかります。
  * **32 個を超える独立したモジュールが必要な場合：** 1 つの SafeKit クラスターで実行できる mirror モジュールは最大 32 個です。

アプリケーションをよく知らない場合は、[kvm.safe](/ja/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) モジュールによる VM レベルの高可用性が代替策になります。SafeKit が仮想マシン全体をレプリケートしてフェイルオーバーします。仮想マシン全体が再起動するため、フェイルオーバーには時間がかかります。

すべての制限事項については、[Linux クイックインストールガイド](/ja/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/#safekit-ha-limitations)を参照してください。

## Linux 高可用性に関する FAQ {#linux-ha-faq}

### アプリケーションを変更する必要はありますか？ {#linux-application-changes}

いいえ。アプリケーションは通常のフォルダーにそのまま置かれます。クライアントは、サーバーのアドレスではなく仮想 IP アドレスに接続します。

### systemd サービスではないアプリケーションを保護できますか？ {#linux-non-service-application}

はい。Web コンソールから、モジュールの `start_prim` スクリプトと `stop_prim` スクリプトに起動コマンドと停止コマンドを記述します。

### レプリケーション対象フォルダーがマウントポイントの場合はどうなりますか？ {#linux-mount-point}

この場合、構成が失敗することがあります。解決方法については、[SafeKit ナレッジベース](https://github.com/FR-LES-SAFEKIT-DEV/safekit-packages/releases/download/v8.2/SafeKit_8.2_Knowledge_Base.pdf)の SK-0030 を参照してください。

### 同じ 2 台のサーバーで複数のアプリケーションを保護できますか？ {#linux-several-applications}

はい。アプリケーションごとに 1 つの mirror モジュールを作成し、それぞれに独自の仮想 IP アドレスとフォルダーを設定します。各モジュールは異なるプライマリサーバーで実行できます。これにより、[アクティブ/アクティブ クラスター](/ja/architectures/active-active-cluster-real-time-replication/)になります。

### クラウドで動作しますか？ {#linux-cloud}

はい。AWS、Azure、Google Cloud では、クラウドのロードバランサーが仮想 IP アドレスの代わりになります。[mirror クラスターによるクラウドの高可用性](/ja/solutions/cloud-high-availability-cluster-synchronous-replication-failover/)を参照してください。

## 関連ページ {#related-pages}

  * [クイックインストールガイド：Linux (mirror.safe)](/ja/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
  * [Windows の高可用性](/ja/solutions/windows-high-availability-software-synchronous-replication-failover/)
  * [Linux の負荷分散とフェイルオーバー](/ja/solutions/linux-load-balancing-failover/)
  * [mirror クラスターのアーキテクチャ：リアルタイムレプリケーションとフェイルオーバー](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [2 ノードクラスターにおけるハートビート、フェイルオーバー、クォーラム](/ja/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [SafeKit のすべての高可用性ソリューション](/ja/solutions/)

{{%  insert-safekit-4-buttons-ja  %}}