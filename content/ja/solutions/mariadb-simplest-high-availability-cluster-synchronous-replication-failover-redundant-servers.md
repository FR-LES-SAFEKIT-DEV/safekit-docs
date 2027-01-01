---
title: "MariaDB の高可用性（データ損失ゼロ）"
canonical: "https://safekit.eviden.com/ja/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "SafeKit による MariaDB の高可用性：2 ノードで同期レプリケーションと自動フェイルオーバーを実現。Galera の 3 台目のノード、MaxScale、SAN は不要です。"
category: "solutions"
lang: "ja"
topics: "MariaDB 環境で SafeKit が保護するもの, MariaDB での mysql.safe モジュールの仕組み, MariaDB のフェイルオーバー時の動作, MariaDB のネイティブ高可用性と SafeKit, SafeKit が MariaDB に適さないケース, MariaDB 高可用性に関する FAQ, 関連ページ"
hashpart: "what-safekit-protects-mariadb, mariadb-safe-module, mariadb-failover-sequence, native-mariadb-high-availability-vs-safekit, mariadb-safekit-limits, mariadb-ha-faq, related-pages"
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
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}, {"name": "MariaDB replication", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# MariaDB の高可用性（データ損失ゼロ） {#mariadb-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit は、同期レプリケーションと自動フェイルオーバーを使用する2台のサーバーによる mirror クラスターで MariaDB を保護します。共有ストレージは不要です。

サーバーに障害が発生すると、SafeKit は仮想 IP アドレスを移動し、もう一方のサーバーで MariaDB を再起動します。このソリューションは Windows と Linux で動作します。

</div>

![SafeKit によるデータベースの高可用性：同期レプリケーションと自動フェイルオーバーを行う 2 台のデータベースサーバー、その下に接続されたアプリケーション](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![MariaDB 向け SafeKit mirror クラスター：仮想 IP、自動フェイルオーバー、自動フェイルバック、リアルタイムレプリケーション](/images/ja/safekit-mariadb-1024.svg "w:512")

## MariaDB 環境で SafeKit が保護するもの {#what-safekit-protects-mariadb}

MariaDB は両方のサーバーに同じ方法でインストールします。SafeKit は MariaDB のソフトウェアをレプリケートしません。レプリケートするのは **MariaDB のデータディレクトリ** です。ここには次のものが含まれます。

  * **データベース** と InnoDB テーブルスペース
  * **InnoDB の REDO ログ** と **バイナリログ**
  * Windows では、デフォルトでデータフォルダーにある `my.ini` 構成ファイル

レプリケーションは同期型で、バイトレベルで行われます。書き込みは両方のサーバーに書き込まれた時点で初めて完了が通知されます。そのため、コミット済みのトランザクションが失われることはありません（RPO = 0）。

クライアントは **仮想 IP アドレス** を介して MariaDB に接続します。フェイルオーバー後も同じアドレスに再接続するため、クライアント側の変更は不要です。

<a class="btn-quick-install" href="/ja/quick-install/safekit-quick-installation-guide-with-mariadb/">⚡ クイックインストールガイド：MariaDB (mysql.safe) ></a>

## MariaDB での mysql.safe モジュールの仕組み {#mariadb-safe-module}

MariaDB は **mysql.safe** モジュールを使用します。これは、MySQL と MariaDB 用にすぐに使える SafeKit の構成です。Windows 版と Linux 版があります。SafeKit Web コンソールで、いくつかの値を設定します。

| 設定 | Windows | Linux |
|---|---|---|
| SafeKit が起動する MariaDB サービス（SERVICES マクロ） | MariaDB サービスの名前を入力します。デフォルトは `MariaDB` です。 | MariaDB の systemd サービスの名前である `mariadb` を入力します。 |
| ブート時の起動 | SafeKit はこれらのサービスを **手動** に設定します。 | SafeKit はこれらのサービスのブート時の起動を **無効化** します。 |
| プロセスチェッカー | `mariadbd.exe`（MariaDB 10.5 以降）または `mysqld.exe` を入力します。 | `mariadbd`（MariaDB 10.5 以降）または `mysqld` を入力します。 |
| 仮想 IP アドレス | クライアントとアプリケーションはこのアドレスに接続します。デフォルトのポートは 3306 です。 | Windows と同じです。 |
| レプリケーション対象フォルダー | データフォルダー（例：`C:\Program Files\MariaDB <version>\data`）を入力します。 | デフォルトは `/var/lib/mysql` です。 |

ほかのサービスを MariaDB と一緒に再起動するには、それらを SERVICES リストに追加します。

モジュールの `start_prim` スクリプトと `stop_prim` スクリプトは汎用です。SERVICES リストの順にサービスを起動し、逆の順に停止します。サービスが起動しない場合、SafeKit はモジュールを停止し、エラーをログに記録します。スクリプトを作成する必要はありません。特定の起動順序や停止順序が必要な場合は、Web コンソールから `start_prim` と `stop_prim` をカスタマイズできます。

### MariaDB ベースのアプリケーションの保護 {#mariadb-based-application}

アプリケーションが MariaDB を使用している場合、SafeKit はデータベースだけでなく、アプリケーション全体を保護できます。

  * **アプリケーションサービス：** アプリケーションのサービスを、SERVICES リストの MariaDB サービスの後に追加します。SafeKit はそれらを MariaDB の後に起動し、MariaDB の前に停止し、データベースと一緒にフェイルオーバーします。
  * **アプリケーションフォルダー：** MariaDB データベースのフォルダーに加えて、アプリケーションのフォルダー（ファイル、構成、ドキュメント）をレプリケーション対象フォルダーに追加します。SafeKit はデータベースと同様に、それらを同期レプリケーションします。
  * **アプリケーションチェッカー：** モジュールの `mariadbd` のチェッカーと同様に、アプリケーションの各プロセスにプロセスチェッカーを追加します。より詳細にテストするには、アプリケーションのポートに TCP チェッカーを追加するか、カスタムチェッカーを追加します。カスタムチェッカーは、SQL クエリや HTTP リクエストなどでアプリケーションをテストするために作成するスクリプトです。チェッカーが障害を検出すると、SafeKit はアプリケーションを同じサーバーで再起動するか、もう一方のサーバーにフェイルオーバーします。

これは MariaDB のネイティブソリューションとの大きな違いです。MariaDB レプリケーション、MaxScale、Galera Cluster が保護するのは MariaDB だけです。アプリケーションサーバー、そのサービスとファイルには、別の高可用性ソリューションが必要です。

## MariaDB のフェイルオーバー時の動作 {#mariadb-failover-sequence}

  1. **通常運用：** MariaDB はプライマリサーバーで動作します。SafeKit は、レプリケーション対象フォルダーへのすべての書き込みを、リアルタイムでセカンダリサーバーにレプリケートします。
  2. **障害：** プライマリサーバーが停止すると、セカンダリサーバーがそれを検出します（デフォルトで 30 秒）。MariaDB のプロセスに障害が発生した場合、SafeKit はまず同じサーバーで MariaDB を再起動します。
  3. **フェイルオーバー：** セカンダリサーバーが仮想 IP アドレスを引き継ぎ、MariaDB サービスを起動します。
  4. **リカバリ：** MariaDB が起動し、InnoDB が REDO ログから通常のクラッシュリカバリを実行します。REDO ログは同期レプリケーションされているため、コミット済みのトランザクションはすべて残っています。
  5. **フェイルバック：** 最初のサーバーが復旧すると、SafeKit は変更されたデータだけをバックグラウンドで再同期します。その間も MariaDB は動作し続けます。

フェイルオーバー時間は、検出時間に MariaDB の起動時間とリカバリ時間を加えたものです。

レプリケーション、ハートビート、スプリットブレイン対策の詳細については、[mirror クラスターのアーキテクチャ](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)を参照してください。

## MariaDB のネイティブ高可用性と SafeKit {#native-mariadb-high-availability-vs-safekit}

MariaDB にはネイティブの高可用性オプションがあります。読み取り可能なレプリカ、3 台以上のノード、非常に短いデータベースのフェイルオーバーが必要な場合など、状況によってはそれが適切な選択です。データベースまたはアプリケーションをそのファイルとともに保護する 2 ノードの単一ソリューションを、エディションを問わず、共有ストレージなしで使いたい場合は、**SafeKit** の方がシンプルです。

ソリューション | 自動フェイルオーバー | 最小構成 | 備考  
---|---|---|---  
MariaDB replication + MaxScale | あり（MariaDB MaxScale 使用） | サーバー 2 台 + MaxScale | データベースのみ  
MariaDB Galera Cluster | あり | サーバー 3 台 | データベースのみ。マルチプライマリ  
SafeKit | あり | サーバー 2 台 | アプリケーション全体をフェイルオーバー：データベース、その他のアプリケーションサービスとそのデータフォルダー。全エディション対応  

## SafeKit が MariaDB に適さないケース {#mariadb-safekit-limits}

  * **読み取り負荷を分散するためにリードレプリカが必要な場合：** MariaDB レプリケーションを使用してください。SafeKit では、セカンダリサーバーは MariaDB がオープンしないスタンバイコピーです。
  * **3 台以上のノード、またはマルチプライマリでの書き込みが必要な場合：** MariaDB Galera Cluster を使用してください。
  * **2 つのサイトが遠く離れている場合：** 同期レプリケーションには低いレイテンシーが必要です。一般的にはラウンドトリップ時間が 5 ms 未満です。レイテンシーが高い場合は、非同期レプリケーションを使用してください。
  * **データベースが非常に大きい場合：** 障害後の再同期には、1 Gb/s ネットワークで 1 TB あたり約 3 時間、10 Gb/s で 1 TB あたり約 1 時間かかります。

代替策として、[hyperv.safe](/ja/solutions/hyper-v-replication-automatic-failover-load-balancing/)（Windows）または [kvm.safe](/ja/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)（Linux）モジュールによる VM レベルの高可用性があります。この場合、MariaDB は仮想マシン内に 1 回だけインストールされ、SafeKit が仮想マシン全体をレプリケートしてフェイルオーバーします。MariaDB のサービス、チェッカー、フォルダーを構成する必要はありません。サーバー全体がそのまま保護されます。仮想マシン全体が再起動するため、フェイルオーバーには時間がかかります。

すべての制限事項については、[MariaDB クイックインストールガイド](/ja/quick-install/safekit-quick-installation-guide-with-mariadb/#safekit-ha-limitations)を参照してください。

## MariaDB 高可用性に関する FAQ {#mariadb-ha-faq}

### MariaDB で mysql.safe モジュールを使用するのはなぜですか？ {#mariadb-mysql-module}

MariaDB は MySQL と互換性があり、サービス、プロセス、データディレクトリという同じ方法で管理されます。モジュールで変更するのは、サービス名、チェッカー、データフォルダーだけです。

### 3 台目のサーバーや MaxScale は必要ですか？ {#mariadb-no-third-server}

いいえ。Galera Cluster には少なくとも 3 台のサーバーが必要で、レプリケーションで自動フェイルオーバーを行うには MaxScale が必要です。SafeKit は 2 台のサーバーで動作し、仮想 IP アドレスも SafeKit 自身が提供します。

### SafeKit は MariaDB を使用するアプリケーションも保護できますか？ {#mariadb-application-protection}

はい。[MariaDB ベースのアプリケーションの保護](#mariadb-based-application)を参照してください。

## 関連ページ {#related-pages}

  * [クイックインストールガイド：MariaDB (mysql.safe)](/ja/quick-install/safekit-quick-installation-guide-with-mariadb/)
  * [mirror クラスターのアーキテクチャ：リアルタイムレプリケーションとフェイルオーバー](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server の高可用性](/ja/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [PostgreSQL の高可用性](/ja/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL の高可用性](/ja/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Firebird の高可用性](/ja/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Oracle の高可用性](/ja/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [SafeKit のすべての高可用性ソリューション](/ja/solutions/)

{{%  insert-safekit-4-buttons-ja  %}}