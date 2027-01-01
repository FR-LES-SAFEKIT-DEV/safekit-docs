---
title: "SQL Server の高可用性（データ損失ゼロ）"
canonical: "https://safekit.eviden.com/ja/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "SafeKit による SQL Server の高可用性：2 ノードで同期レプリケーションと自動フェイルオーバーを実現。Express と Standard を含むすべてのエディションに対応し、SAN は不要です。"
category: "solutions"
lang: "ja"
topics: "SQL Server 環境で SafeKit が保護するもの, sqlserver.safe モジュールの仕組み, SQL Server のフェイルオーバー時の動作, SQL Server のネイティブ高可用性と SafeKit, SafeKit が SQL Server に適さないケース, SQL Server 高可用性に関する FAQ, 関連ページ"
hashpart: "what-safekit-protects-sqlserver, sqlserver-safe-module, sqlserver-failover-sequence, native-sqlserver-high-availability-vs-safekit, sqlserver-safekit-limits, sqlserver-ha-faq, related-pages"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "SQL Server Basic availability groups", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# SQL Server の高可用性（データ損失ゼロ） {#sql-server-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit は、同期レプリケーションと自動フェイルオーバーを使用する2台のサーバーによる mirror クラスターで Microsoft SQL Server を保護します。共有ストレージは不要です。

サーバーに障害が発生すると、SafeKit は仮想 IP アドレスを移動し、もう一方のサーバーで SQL Server を再起動します。このソリューションは SQL Server のすべてのエディションに対応します。

</div>

![SafeKit によるデータベースの高可用性：同期レプリケーションと自動フェイルオーバーを行う 2 台のデータベースサーバー、その下に接続されたアプリケーション](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Microsoft SQL Server 向け SafeKit mirror クラスター：仮想 IP、自動フェイルオーバー、自動フェイルバック、リアルタイムレプリケーション](/images/ja/safekit-sql-server-6-1024.svg "w:512")

## SQL Server 環境で SafeKit が保護するもの {#what-safekit-protects-sqlserver}

SQL Server は両方のサーバーに同じ方法でインストールします。SafeKit は SQL Server のソフトウェアをレプリケートしません。レプリケートするのは、SQL Server の稼働中に変更されるフォルダーだけです。

  * データベースの **データファイル**（`.mdf`、`.ndf`）
  * **トランザクションログファイル**（`.ldf`）
  * **システムデータベース**（`master`、`msdb`、`model`）。これにより、ログイン、SQL Server エージェントのジョブ、設定ももう一方のサーバーに存在します。

レプリケーションは同期型で、バイトレベルで行われます。書き込みは両方のサーバーに書き込まれた時点で初めて完了が通知されます。そのため、コミット済みのトランザクションが失われることはありません（RPO = 0）。

クライアントは **仮想 IP アドレス** を介して SQL Server に接続します。フェイルオーバー後も同じアドレスに再接続するため、クライアント側の変更は不要です。

<a class="btn-quick-install" href="/ja/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/">⚡ クイックインストールガイド：SQL Server (sqlserver.safe) ></a>

## sqlserver.safe モジュールの仕組み {#sqlserver-safe-module}

**sqlserver.safe** モジュールは、Windows 上の Microsoft SQL Server 用にすぐに使える SafeKit の構成です。SafeKit Web コンソールで、いくつかの値を設定します。

| 設定 | sqlserver.safe での値 |
|---|---|
| SafeKit が起動する SQL Server サービス（SERVICES マクロ） | デフォルトは既定のインスタンス用の `MSSQLServer` です。名前付きインスタンスの場合は `MSSQL$<instance>` を入力します。 |
| ブート時の起動 | SafeKit はこれらのサービスを **手動** に設定します。 |
| プロセスチェッカー | `sqlservr.exe` を監視します。このプロセスが停止すると、SafeKit は SQL Server を再起動します。 |
| 仮想 IP アドレス | クライアントとアプリケーションはこのアドレスに接続します。たとえば、既定のインスタンスではポート 1433 を使用します。 |
| レプリケーション対象フォルダー | デフォルトは、SQL Server 2022 の既定のインスタンスの `DATA` フォルダーと `Log` フォルダー（`C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` と `...\MSSQL\Log`）です。お使いのバージョン、インスタンス、データベースのフォルダーに合わせて変更してください。 |

SQL Server エージェント（`SQLSERVERAGENT`、名前付きインスタンスの場合は `SQLAgent$<instance>`）など、ほかのサービスを SQL Server と一緒に再起動するには、それらを SERVICES リストに追加します。

モジュールの `start_prim` スクリプトと `stop_prim` スクリプトは汎用です。SERVICES リストの順にサービスを起動し、逆の順に停止します。サービスが起動しない場合、SafeKit はモジュールを停止し、エラーをログに記録します。スクリプトを作成する必要はありません。特定の起動順序や停止順序が必要な場合は、Web コンソールから `start_prim` と `stop_prim` をカスタマイズできます。

### SQL Server ベースのアプリケーションの保護 {#sqlserver-based-application}

アプリケーションが SQL Server を使用している場合、SafeKit はデータベースだけでなく、アプリケーション全体を保護できます。

  * **アプリケーションサービス：** アプリケーションのサービスを、SERVICES リストの SQL Server サービスの後に追加します。SafeKit はそれらを SQL Server の後に起動し、SQL Server の前に停止し、データベースと一緒にフェイルオーバーします。
  * **アプリケーションフォルダー：** SQL Server データベースのフォルダーに加えて、アプリケーションのフォルダー（ファイル、構成、ドキュメント）をレプリケーション対象フォルダーに追加します。SafeKit はデータベースと同様に、それらを同期レプリケーションします。
  * **アプリケーションチェッカー：** モジュールの `sqlservr.exe` のチェッカーと同様に、アプリケーションの各プロセスにプロセスチェッカーを追加します。より詳細にテストするには、アプリケーションのポートに TCP チェッカーを追加するか、カスタムチェッカーを追加します。カスタムチェッカーは、SQL クエリや HTTP リクエストなどでアプリケーションをテストするために作成するスクリプトです。チェッカーが障害を検出すると、SafeKit はアプリケーションを同じサーバーで再起動するか、もう一方のサーバーにフェイルオーバーします。

これは SQL Server のネイティブソリューションとの大きな違いです。Always On 可用性グループとフェールオーバー クラスター インスタンスが保護するのは SQL Server だけです。アプリケーションサーバー、そのサービスとファイルには、別の高可用性ソリューションが必要です。

## SQL Server のフェイルオーバー時の動作 {#sqlserver-failover-sequence}

  1. **通常運用：** SQL Server はプライマリサーバーで動作します。SafeKit は、レプリケーション対象フォルダーへのすべての書き込みを、リアルタイムでセカンダリサーバーにレプリケートします。
  2. **障害：** プライマリサーバーが停止すると、セカンダリサーバーがそれを検出します（デフォルトで 30 秒）。SQL Server のプロセスに障害が発生した場合、SafeKit はまず同じサーバーで SQL Server を再起動します。
  3. **フェイルオーバー：** セカンダリサーバーが仮想 IP アドレスを引き継ぎ、SQL Server サービスを起動します。
  4. **リカバリ：** SQL Server が起動し、トランザクションログから通常のクラッシュリカバリを実行します。ログは同期レプリケーションされているため、コミット済みのトランザクションはすべて残っています。
  5. **フェイルバック：** 最初のサーバーが復旧すると、SafeKit は変更されたデータだけをバックグラウンドで再同期します。その間も SQL Server は動作し続けます。

フェイルオーバー時間は、検出時間に SQL Server の起動時間とリカバリ時間を加えたものです。

レプリケーション、ハートビート、スプリットブレイン対策の詳細については、[mirror クラスターのアーキテクチャ](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)を参照してください。

## SQL Server のネイティブ高可用性と SafeKit {#native-sqlserver-high-availability-vs-safekit}

SQL Server にはネイティブの高可用性オプションがあります。読み取り可能なレプリカ、3 台以上のノード、非常に短いデータベースのフェイルオーバーが必要な場合など、状況によってはそれが適切な選択です。データベースまたはアプリケーションをそのファイルとともに保護する 2 ノードの単一ソリューションを、エディションを問わず、共有ストレージなしで使いたい場合は、**SafeKit** の方がシンプルです。

ソリューション | 自動フェイルオーバー | 最小構成 | 備考  
---|---|---|---  
SQL Server Always On availability groups | あり | サーバー 2 台 + クォーラム監視 | Enterprise Edition（Standard Edition では基本的な可用性グループ：グループごとに 1 データベース）  
SQL Server Always On failover cluster instances | あり | サーバー 2 台 + クォーラム監視 | 共有ストレージ  
SafeKit | あり | サーバー 2 台 | アプリケーション全体をフェイルオーバー：データベース、その他のアプリケーションサービスとそのデータフォルダー。全エディション対応  

詳細：[SQL Server Express および Standard 向けの Always On の代替となる SafeKit](</ja/best-practises/alternative-always-on-sql-server-express-standard-editions/>)。

## SafeKit が SQL Server に適さないケース {#sqlserver-safekit-limits}

  * **レポートやバックアップ用に読み取り可能なセカンダリが必要な場合：** Always On 可用性グループ（Enterprise Edition）を使用してください。
  * **3 台以上のノードが必要な場合：** Always On 可用性グループまたはフェールオーバー クラスター インスタンスを使用してください。
  * **2 つのサイトが遠く離れている場合：** 同期レプリケーションには低いレイテンシーが必要です。一般的にはラウンドトリップ時間が 5 ms 未満です。レイテンシーが高い場合は、非同期レプリケーションを使用してください。
  * **データベースが非常に大きい場合：** 障害後の再同期には、1 Gb/s ネットワークで 1 TB あたり約 3 時間、10 Gb/s で 1 TB あたり約 1 時間かかります。

セカンダリサーバーに関する Microsoft のライセンス条件を確認してください。代替策として、[hyperv.safe](/ja/solutions/hyper-v-replication-automatic-failover-load-balancing/) モジュールによる VM レベルの高可用性があります。この場合、SQL Server は仮想マシン内に 1 回だけインストールされ、SafeKit が仮想マシン全体をレプリケートしてフェイルオーバーします。仮想マシン全体が再起動するため、フェイルオーバーには時間がかかります。

すべての制限事項については、[SQL Server クイックインストールガイド](/ja/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/#safekit-ha-limitations)を参照してください。

## SQL Server 高可用性に関する FAQ {#sqlserver-ha-faq}

### SafeKit は SQL Server Express と Standard で動作しますか？ {#sqlserver-express-standard}

はい。SafeKit はデータベースのファイルをレプリケートするため、Express を含む SQL Server のすべてのエディションで動作します。複数のデータベースと読み取り可能なセカンダリを持つ Always On 可用性グループには、Enterprise Edition が必要です。[SQL Server Express および Standard 向けの Always On の代替となる SafeKit](/ja/best-practises/alternative-always-on-sql-server-express-standard-editions/) も参照してください。

### 名前付きインスタンスや複数のインスタンスを保護できますか？ {#sqlserver-named-instances}

はい。各インスタンスのサービス（`MSSQL$<instance>`）を SERVICES リストに入力し、各インスタンスのフォルダーをレプリケーション対象フォルダーに追加します。

### SQL Server エージェントのジョブとログインもフェイルオーバーされますか？ {#sqlserver-agent-logins}

はい。システムデータベースがレプリケーション対象フォルダーにあれば、フェイルオーバーされます。新しいプライマリサーバーでジョブが実行されるように、SQL Server エージェントのサービスを SERVICES リストに追加します。

### Active Directory や Windows のフェイルオーバークラスターは必要ですか？ {#sqlserver-no-ad}

いいえ。SafeKit は Windows Server Failover Clustering を使用しません。ドメイン、クォーラム監視、共有ストレージも必要ありません。

### SafeKit は Linux 上の SQL Server を保護できますか？ {#sqlserver-linux}

はい。sqlserver.safe モジュールは Windows 用です。Linux では、汎用の **mirror.safe** モジュールから始めます。SERVICES リストに `mssql-server` サービスを入力し、`sqlservr` プロセスにチェッカーを追加し、データベースとそのログを格納する `/var/opt/mssql` フォルダーをレプリケートします。

### SafeKit は SQL Server を使用するアプリケーションも保護できますか？ {#sqlserver-application-protection}

はい。[SQL Server ベースのアプリケーションの保護](#sqlserver-based-application)を参照してください。

## 関連ページ {#related-pages}

  * [クイックインストールガイド：SQL Server (sqlserver.safe)](/ja/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
  * [mirror クラスターのアーキテクチャ：リアルタイムレプリケーションとフェイルオーバー](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [PostgreSQL の高可用性](/ja/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL の高可用性](/ja/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [MariaDB の高可用性](/ja/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Firebird の高可用性](/ja/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Oracle の高可用性](/ja/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [SafeKit のすべての高可用性ソリューション](/ja/solutions/)

Microsoft および SQL Server は Microsoft グループの商標です。

{{%  insert-safekit-4-buttons-ja  %}}