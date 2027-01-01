---
title: "PostgreSQL の高可用性（データ損失ゼロ）"
canonical: "https://safekit.eviden.com/ja/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "SafeKit による PostgreSQL の高可用性：2 ノードでデータベースとそのアプリケーションの同期レプリケーションと自動フェイルオーバーを実現。Patroni、etcd、SAN は不要です。"
category: "solutions"
lang: "ja"
topics: "PostgreSQL 環境で SafeKit が保護するもの, postgresql.safe モジュールの仕組み, PostgreSQL のフェイルオーバー時の動作, PostgreSQL のネイティブ高可用性と SafeKit, SafeKit が PostgreSQL に適さないケース, PostgreSQL 高可用性に関する FAQ, 関連ページ"
hashpart: "safekit-mirror-ha-cluster, postgresql-safe-module, safekit-mirror-cluster, native-postgresql-high-availability-vs-safekit, safekit-ha-limitations, postgresql-ha-faq, related-pages"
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
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "PostgreSQL streaming replication", "maker": "PostgreSQL Global Development Group"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}]
schemaApplications: ["PostgreSQL"]
---

# PostgreSQL の高可用性（データ損失ゼロ） {#postgresql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit は、同期レプリケーションと自動フェイルオーバーを使用する2台のサーバーによる mirror クラスターで PostgreSQL を保護します。共有ストレージは不要です。

サーバーに障害が発生すると、SafeKit は仮想 IP アドレスを移動し、もう一方のサーバーで PostgreSQL を再起動します。このソリューションは Windows と Linux で動作します。

</div>

![SafeKit によるデータベースの高可用性：同期レプリケーションと自動フェイルオーバーを行う 2 台のデータベースサーバー、その下に接続されたアプリケーション](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![PostgreSQL 向け SafeKit mirror クラスター：仮想 IP、自動フェイルオーバー、自動フェイルバック、リアルタイムレプリケーション](/images/ja/safekit-postgresql-1024.svg "w:512")

## PostgreSQL 環境で SafeKit が保護するもの {#safekit-mirror-ha-cluster}

PostgreSQL は両方のサーバーに同じ方法でインストールします。SafeKit は PostgreSQL のソフトウェアをレプリケートしません。レプリケートするのは、データベースクラスターの **データディレクトリ**（`PGDATA`）です。ここには次のものが含まれます。

  * **データベース**
  * **先行書き込みログ**（WAL、`pg_wal`）
  * データディレクトリに格納されている構成ファイル（`postgresql.conf`、`pg_hba.conf`）

データディレクトリの外にあるテーブル空間を使用する場合は、そのフォルダーをレプリケーション対象フォルダーに追加します。

レプリケーションは同期型で、バイトレベルで行われます。書き込みは両方のサーバーに書き込まれた時点で初めて完了が通知されます。そのため、コミット済みのトランザクションが失われることはありません（RPO = 0）。

クライアントは **仮想 IP アドレス** を介して PostgreSQL に接続します。フェイルオーバー後も同じアドレスに再接続するため、クライアント側の変更は不要です。

<a class="btn-quick-install" href="/ja/quick-install/safekit-quick-installation-guide-with-postgresql/">⚡ クイックインストールガイド：PostgreSQL (postgresql.safe) ></a>

## postgresql.safe モジュールの仕組み {#postgresql-safe-module}

**postgresql.safe** モジュールは、PostgreSQL 用にすぐに使える SafeKit の構成です。Windows 版と Linux 版があります。SafeKit Web コンソールで、いくつかの値を設定します。

| 設定 | Windows | Linux |
|---|---|---|
| SafeKit が起動する PostgreSQL サービス（SERVICES マクロ） | デフォルトは `postgresql-9.5` です。サービス名（例：`postgresql-x64-16`）を入力します。 | デフォルトは `postgresql` です。systemd サービスの名前が異なる場合は、その名前を入力します。 |
| ブート時の起動 | SafeKit はこれらのサービスを **手動** に設定します。 | SafeKit はこれらのサービスのブート時の起動を **無効化** します。 |
| プロセスチェッカー | `pg_ctl.exe` を監視します。 | `postgresql` systemd サービスの状態を監視します。 |
| 仮想 IP アドレス | クライアントとアプリケーションはこのアドレスに接続します。デフォルトのポートは 5432 です。 | Windows と同じです。 |
| レプリケーション対象フォルダー | POSTGRESQLDIR マクロで設定するデータディレクトリです（デフォルトは `C:\Program Files\PostgreSQL\9.5\data\`。お使いのバージョンに合わせて変更してください）。`pg_stat_tmp` と `postmaster.pid` はレプリケートされません。 | デフォルトは `/var/lib/pgsql/data` です（Red Hat 系）。`pg_stat_tmp` はレプリケートされません。Debian と Ubuntu では、`/var/lib/postgresql/<version>/main` を入力し、構成を格納する `/etc/postgresql/<version>/main` を追加します。 |
| 強制停止 | サービスが停止しない場合、`stop_prim` は `postmaster.pid` ファイルを削除し、残っている `postgres` プロセスを停止します。 | サービスを標準の方法で停止します。 |

pgBouncer など、ほかのサービスを PostgreSQL と一緒に再起動するには、それらを SERVICES リストに追加します。

モジュールの `start_prim` スクリプトと `stop_prim` スクリプトは汎用です。SERVICES リストの順にサービスを起動し、逆の順に停止します。サービスが起動しない場合、SafeKit はモジュールを停止し、エラーをログに記録します。スクリプトを作成する必要はありません。特定の起動順序や停止順序が必要な場合は、Web コンソールから `start_prim` と `stop_prim` をカスタマイズできます。

### PostgreSQL ベースのアプリケーションの保護 {#postgresql-based-application}

アプリケーションが PostgreSQL を使用している場合、SafeKit はデータベースだけでなく、アプリケーション全体を保護できます。

  * **アプリケーションサービス：** アプリケーションのサービスを、SERVICES リストの PostgreSQL サービスの後に追加します。SafeKit はそれらを PostgreSQL の後に起動し、PostgreSQL の前に停止し、データベースと一緒にフェイルオーバーします。
  * **アプリケーションフォルダー：** PostgreSQL データベースのフォルダーに加えて、アプリケーションのフォルダー（ファイル、構成、ドキュメント）をレプリケーション対象フォルダーに追加します。SafeKit はデータベースと同様に、それらを同期レプリケーションします。
  * **アプリケーションチェッカー：** モジュールの `pg_ctl.exe`（Windows）または `postgresql` サービス（Linux）のチェッカーと同様に、アプリケーションの各プロセスにプロセスチェッカーを追加します。より詳細にテストするには、アプリケーションのポートに TCP チェッカーを追加するか、カスタムチェッカーを追加します。カスタムチェッカーは、SQL クエリや HTTP リクエストなどでアプリケーションをテストするために作成するスクリプトです。チェッカーが障害を検出すると、SafeKit はアプリケーションを同じサーバーで再起動するか、もう一方のサーバーにフェイルオーバーします。

これは PostgreSQL のネイティブソリューションとの大きな違いです。ストリーミングレプリケーションと Patroni が保護するのは PostgreSQL だけです。アプリケーションサーバー、そのサービスとファイルには、別の高可用性ソリューションが必要です。

## PostgreSQL のフェイルオーバー時の動作 {#safekit-mirror-cluster}

  1. **通常運用：** PostgreSQL はプライマリサーバーで動作します。SafeKit は、レプリケーション対象フォルダーへのすべての書き込みを、リアルタイムでセカンダリサーバーにレプリケートします。
  2. **障害：** プライマリサーバーが停止すると、セカンダリサーバーがそれを検出します（デフォルトで 30 秒）。PostgreSQL のプロセスに障害が発生した場合、SafeKit はまず同じサーバーで PostgreSQL を再起動します。
  3. **フェイルオーバー：** セカンダリサーバーが仮想 IP アドレスを引き継ぎ、PostgreSQL サービスを起動します。
  4. **リカバリ：** PostgreSQL が起動し、停電後と同じように先行書き込みログを再生します。WAL は同期レプリケーションされているため、コミット済みのトランザクションはすべて残っています。
  5. **フェイルバック：** 最初のサーバーが復旧すると、SafeKit は変更されたデータだけをバックグラウンドで再同期します。その間も PostgreSQL は動作し続けます。

フェイルオーバー時間は、検出時間に PostgreSQL の起動時間とリカバリ時間を加えたものです。

レプリケーション、ハートビート、スプリットブレイン対策の詳細については、[mirror クラスターのアーキテクチャ](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)を参照してください。

## PostgreSQL のネイティブ高可用性と SafeKit {#native-postgresql-high-availability-vs-safekit}

PostgreSQL にはネイティブの高可用性オプションがあります。読み取り可能なレプリカ、3 台以上のノード、非常に短いデータベースのフェイルオーバーが必要な場合など、状況によってはそれが適切な選択です。データベースまたはアプリケーションをそのファイルとともに保護する 2 ノードの単一ソリューションを、エディションを問わず、共有ストレージなしで使いたい場合は、**SafeKit** の方がシンプルです。

ソリューション | 自動フェイルオーバー | 最小構成 | 備考  
---|---|---|---  
PostgreSQL streaming replication | なし：手動または外部ツールが必要 | サーバー 2 台 | データベースのみ  
Patroni | あり | データベースサーバー 2 台 + 3 ノードの etcd クラスター | データベースのみ。複数のコンポーネント（Patroni、etcd、プロキシ）  
SafeKit | あり | サーバー 2 台 | アプリケーション全体をフェイルオーバー：データベース、その他のアプリケーションサービスとそのデータフォルダー。全エディション対応  

## SafeKit が PostgreSQL に適さないケース {#safekit-ha-limitations}

  * **レポート用に読み取り可能なスタンバイ（ホットスタンバイ）が必要な場合：** PostgreSQL のストリーミングレプリケーションを使用してください。SafeKit では、セカンダリサーバーは PostgreSQL がオープンしないスタンバイコピーです。
  * **3 台以上のノードが必要な場合：** ストリーミングレプリケーションと Patroni を使用してください。
  * **2 つのサイトが遠く離れている場合：** 同期レプリケーションには低いレイテンシーが必要です。一般的にはラウンドトリップ時間が 5 ms 未満です。レイテンシーが高い場合は、非同期レプリケーションを使用してください。
  * **データベースが非常に大きい場合：** 障害後の再同期には、1 Gb/s ネットワークで 1 TB あたり約 3 時間、10 Gb/s で 1 TB あたり約 1 時間かかります。

代替策として、[hyperv.safe](/ja/solutions/hyper-v-replication-automatic-failover-load-balancing/)（Windows）または [kvm.safe](/ja/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)（Linux）モジュールによる VM レベルの高可用性があります。この場合、PostgreSQL は仮想マシン内に 1 回だけインストールされ、SafeKit が仮想マシン全体をレプリケートしてフェイルオーバーします。PostgreSQL のサービス、チェッカー、フォルダーを構成する必要はありません。サーバー全体がそのまま保護されます。仮想マシン全体が再起動するため、フェイルオーバーには時間がかかります。

すべての制限事項については、[PostgreSQL クイックインストールガイド](/ja/quick-install/safekit-quick-installation-guide-with-postgresql/#safekit-ha-limitations)を参照してください。

## PostgreSQL 高可用性に関する FAQ {#postgresql-ha-faq}

### SafeKit はどの PostgreSQL バージョンをサポートしていますか？ {#postgresql-versions}

SafeKit は PostgreSQL のバージョンに依存しません。PostgreSQL サービスを起動し、そのデータディレクトリをレプリケートします。お使いのバージョンのサービス名とデータディレクトリを入力します。

### Patroni、etcd、プロキシは必要ですか？ {#postgresql-no-patroni}

いいえ。SafeKit は 2 台のサーバーで、フェイルオーバー、レプリケーション、仮想 IP アドレスを提供します。etcd クラスター、3 台目のノード、接続プロキシをインストールする必要はありません。

### 同じサーバー上の複数の PostgreSQL クラスターを保護できますか？ {#postgresql-several-clusters}

はい。各クラスターのサービスを SERVICES リストに列挙し、各クラスターのデータディレクトリをレプリケーション対象フォルダーに追加します。

### SafeKit は PostgreSQL を使用するアプリケーションも保護できますか？ {#postgresql-application-protection}

はい。[PostgreSQL ベースのアプリケーションの保護](#postgresql-based-application)を参照してください。

## 関連ページ {#related-pages}

  * [クイックインストールガイド：PostgreSQL (postgresql.safe)](/ja/quick-install/safekit-quick-installation-guide-with-postgresql/)
  * [mirror クラスターのアーキテクチャ：リアルタイムレプリケーションとフェイルオーバー](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server の高可用性](/ja/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [MySQL の高可用性](/ja/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [MariaDB の高可用性](/ja/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Firebird の高可用性](/ja/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Oracle の高可用性](/ja/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [SafeKit のすべての高可用性ソリューション](/ja/solutions/)

{{%  insert-safekit-4-buttons-ja  %}}