---
title: "Firebird の高可用性（データ損失ゼロ）"
canonical: "https://safekit.eviden.com/ja/solutions/firebird-high-availability-synchronous-replication-failover/"
description: "SafeKit による Firebird の高可用性：Windows または Linux 上で、2 ノードによりサーバーとデータベースの同期レプリケーションと自動フェイルオーバーを実現。SAN は不要です。"
category: "solutions"
lang: "ja"
topics: "Firebird 環境で SafeKit が保護するもの, firebird.safe モジュールの仕組み, Firebird のフェイルオーバー時の動作, Firebird のネイティブ高可用性と SafeKit, SafeKit が Firebird に適さないケース, Firebird 高可用性に関する FAQ, 関連ページ"
hashpart: "what-safekit-protects-firebird, firebird-safe-module, firebird-failover-sequence, native-firebird-high-availability-vs-safekit, firebird-safekit-limits, firebird-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "SafeKit によるデータベースの高可用性：同期レプリケーションと自動フェイルオーバーを行う 2 台のデータベースサーバー、その下に接続されたアプリケーション"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Firebird", "maker": "Firebird Project"}, {"name": "Firebird replication", "maker": "Firebird Project"}]
schemaApplications: ["Firebird"]
---

# Firebird の高可用性（データ損失ゼロ） {#firebird-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit は、同期レプリケーションと自動フェイルオーバーを使用する2台のサーバーによる mirror クラスターで Firebird を保護します。共有ストレージは不要です。

サーバーに障害が発生すると、SafeKit は仮想 IP アドレスを移動し、もう一方のサーバーで Firebird を再起動します。このソリューションは Windows と Linux で動作します。

</div>

![SafeKit によるデータベースの高可用性：同期レプリケーションと自動フェイルオーバーを行う 2 台のデータベースサーバー、その下に接続されたアプリケーション](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Firebird 向け SafeKit mirror クラスター：仮想 IP、自動フェイルオーバー、自動フェイルバック、リアルタイムレプリケーション](/images/ja/safekit-firebird-1024.svg "w:512")

## Firebird 環境で SafeKit が保護するもの {#what-safekit-protects-firebird}

Firebird は両方のサーバーに同じ方法でインストールします。SafeKit は Firebird のソフトウェアをレプリケートしません。レプリケートするのは、次のものを格納するフォルダーです。

  * **データベースファイル**（`.fdb`）
  * 変更する構成ファイル（例：`databases.conf`）。そのフォルダーを追加した場合に限ります。

Firebird のデータベースは、書き込みのたびに変更される単一のファイルです。SafeKit は各書き込みを、バイトレベルで同期的にレプリケートします。

レプリケーションは同期型で、バイトレベルで行われます。書き込みは両方のサーバーに書き込まれた時点で初めて完了が通知されます。そのため、コミット済みのトランザクションが失われることはありません（RPO = 0）。

クライアントは **仮想 IP アドレス** を介して Firebird に接続します。フェイルオーバー後も同じアドレスに再接続するため、クライアント側の変更は不要です。

<a class="btn-quick-install" href="/ja/quick-install/safekit-quick-installation-guide-with-firebird/">⚡ クイックインストールガイド：Firebird (firebird.safe) ></a>

## firebird.safe モジュールの仕組み {#firebird-safe-module}

**firebird.safe** モジュールは、Firebird 用にすぐに使える SafeKit の構成です。Windows 版と Linux 版があります。SafeKit Web コンソールで、いくつかの値を設定します。

| 設定 | Windows | Linux |
|---|---|---|
| SafeKit が起動する Firebird サービス（SERVICES マクロ） | デフォルトは `Firebird Server - DefaultInstance` です。 | デフォルトは `firebird` です。systemd サービスの名前が異なる場合は、その名前を入力します。 |
| ブート時の起動 | SafeKit はこれらのサービスを **手動** に設定します。 | SafeKit はこれらのサービスのブート時の起動を **無効化** します。 |
| プロセスチェッカー | `firebird.exe` を監視します。 | `firebird` を監視します。 |
| 仮想 IP アドレス | クライアントとアプリケーションはこのアドレスに接続します。デフォルトのポートは 3050 です。 | Windows と同じです。 |
| レプリケーション対象フォルダー | デフォルトは Firebird 3.0 のサンプルデータベースのフォルダー（`C:\Program Files\Firebird\Firebird_3_0\examples\empbuild`）です。お使いのデータベースのフォルダーに置き換えてください。 | デフォルトは `/opt/firebird/examples/empbuild` です。お使いのデータベースのフォルダーに置き換えてください。 |

ほかのサービスを Firebird と一緒に再起動するには、それらを SERVICES リストに追加します。

モジュールの `start_prim` スクリプトと `stop_prim` スクリプトは汎用です。SERVICES リストの順にサービスを起動し、逆の順に停止します。サービスが起動しない場合、SafeKit はモジュールを停止し、エラーをログに記録します。スクリプトを作成する必要はありません。特定の起動順序や停止順序が必要な場合は、Web コンソールから `start_prim` と `stop_prim` をカスタマイズできます。

### Firebird ベースのアプリケーションの保護 {#firebird-based-application}

アプリケーションが Firebird を使用している場合、SafeKit はデータベースだけでなく、アプリケーション全体を保護できます。

  * **アプリケーションサービス：** アプリケーションのサービスを、SERVICES リストの Firebird サービスの後に追加します。SafeKit はそれらを Firebird の後に起動し、Firebird の前に停止し、データベースと一緒にフェイルオーバーします。
  * **アプリケーションフォルダー：** Firebird データベースのフォルダーに加えて、アプリケーションのフォルダー（ファイル、構成、ドキュメント）をレプリケーション対象フォルダーに追加します。SafeKit はデータベースと同様に、それらを同期レプリケーションします。
  * **アプリケーションチェッカー：** モジュールの `firebird` のチェッカーと同様に、アプリケーションの各プロセスにプロセスチェッカーを追加します。より詳細にテストするには、アプリケーションのポートに TCP チェッカーを追加するか、カスタムチェッカーを追加します。カスタムチェッカーは、SQL クエリや HTTP リクエストなどでアプリケーションをテストするために作成するスクリプトです。チェッカーが障害を検出すると、SafeKit はアプリケーションを同じサーバーで再起動するか、もう一方のサーバーにフェイルオーバーします。

これは Firebird のネイティブソリューションとの大きな違いです。Firebird レプリケーションが保護するのはデータベースだけで、自動フェイルオーバーもありません。アプリケーションサーバー、そのサービスとファイルには、別の高可用性ソリューションが必要です。

## Firebird のフェイルオーバー時の動作 {#firebird-failover-sequence}

  1. **通常運用：** Firebird はプライマリサーバーで動作します。SafeKit は、レプリケーション対象フォルダーへのすべての書き込みを、リアルタイムでセカンダリサーバーにレプリケートします。
  2. **障害：** プライマリサーバーが停止すると、セカンダリサーバーがそれを検出します（デフォルトで 30 秒）。Firebird のプロセスに障害が発生した場合、SafeKit はまず同じサーバーで Firebird を再起動します。
  3. **フェイルオーバー：** セカンダリサーバーが仮想 IP アドレスを引き継ぎ、Firebird サービスを起動します。
  4. **リカバリ：** Firebird が起動し、データベースをオープンします。すべての書き込みは同期レプリケーションされているため、コミット済みのトランザクションはすべて残っています。
  5. **フェイルバック：** 最初のサーバーが復旧すると、SafeKit は変更されたデータだけをバックグラウンドで再同期します。その間も Firebird は動作し続けます。

フェイルオーバー時間は、検出時間に Firebird の起動時間とリカバリ時間を加えたものです。

レプリケーション、ハートビート、スプリットブレイン対策の詳細については、[mirror クラスターのアーキテクチャ](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)を参照してください。

## Firebird のネイティブ高可用性と SafeKit {#native-firebird-high-availability-vs-safekit}

Firebird にはネイティブの高可用性オプションがあります。読み取り可能なレプリカ、3 台以上のノード、非常に短いデータベースのフェイルオーバーが必要な場合など、状況によってはそれが適切な選択です。データベースまたはアプリケーションをそのファイルとともに保護する 2 ノードの単一ソリューションを、エディションを問わず、共有ストレージなしで使いたい場合は、**SafeKit** の方がシンプルです。

ソリューション | 自動フェイルオーバー | 最小構成 | 備考  
---|---|---|---  
Firebird replication | なし：手動または外部ツールが必要 | サーバー 2 台 | データベースのみ。同期または非同期（Firebird 4 以降）  
SafeKit | あり | サーバー 2 台 | アプリケーション全体をフェイルオーバー：データベース、その他のアプリケーションサービスとそのデータフォルダー。全エディション対応  

## SafeKit が Firebird に適さないケース {#firebird-safekit-limits}

  * **2 つのサイトが遠く離れている場合：** 同期レプリケーションには低いレイテンシーが必要です。一般的にはラウンドトリップ時間が 5 ms 未満です。レイテンシーが高い場合は、非同期レプリケーションを使用してください。
  * **データベースが非常に大きい場合：** 障害後の再同期には、1 Gb/s ネットワークで 1 TB あたり約 3 時間、10 Gb/s で 1 TB あたり約 1 時間かかります。

代替策として、[hyperv.safe](/ja/solutions/hyper-v-replication-automatic-failover-load-balancing/)（Windows）または [kvm.safe](/ja/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)（Linux）モジュールによる VM レベルの高可用性があります。この場合、Firebird は仮想マシン内に 1 回だけインストールされ、SafeKit が仮想マシン全体をレプリケートしてフェイルオーバーします。Firebird のサービス、チェッカー、フォルダーを構成する必要はありません。サーバー全体がそのまま保護されます。仮想マシン全体が再起動するため、フェイルオーバーには時間がかかります。

すべての制限事項については、[Firebird クイックインストールガイド](/ja/quick-install/safekit-quick-installation-guide-with-firebird/#safekit-ha-limitations)を参照してください。

## Firebird 高可用性に関する FAQ {#firebird-ha-faq}

### SafeKit はどの Firebird バージョンをサポートしていますか？ {#firebird-versions}

SafeKit は Firebird のバージョンに依存しません。Firebird サービスを起動し、データベースファイルをレプリケートします。モジュールのデフォルト値は Firebird 3.0 用です。お使いのバージョンに合わせて、サービス名とフォルダーを変更してください。

### Firebird レプリケーションで自動フェイルオーバーはできますか？ {#firebird-native-failover}

いいえ。Firebird 4 以降はデータベースをレプリケートしますが、レプリカへの切り替えは手動で行うか、外部ツールが必要です。SafeKit は、自動フェイルオーバー、仮想 IP アドレス、アプリケーションのレプリケーションを追加します。

### SafeKit は Firebird を使用するアプリケーションも保護できますか？ {#firebird-application-protection}

はい。[Firebird ベースのアプリケーションの保護](#firebird-based-application)を参照してください。

## 関連ページ {#related-pages}

  * [クイックインストールガイド：Firebird (firebird.safe)](/ja/quick-install/safekit-quick-installation-guide-with-firebird/)
  * [mirror クラスターのアーキテクチャ：リアルタイムレプリケーションとフェイルオーバー](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server の高可用性](/ja/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [PostgreSQL の高可用性](/ja/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL の高可用性](/ja/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [MariaDB の高可用性](/ja/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Oracle の高可用性](/ja/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [SafeKit のすべての高可用性ソリューション](/ja/solutions/)

{{%  insert-safekit-4-buttons-ja  %}}