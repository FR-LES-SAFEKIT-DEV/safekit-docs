---
title: "Oracle の高可用性（データ損失ゼロ）"
canonical: "https://safekit.eviden.com/ja/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "SafeKit による Oracle の高可用性：2 ノードで同期レプリケーションと自動フェイルオーバーを実現。SE2 を含むすべてのエディションに対応し、RAC、Data Guard、SAN は不要です。"
category: "solutions"
lang: "ja"
topics: "Oracle 環境で SafeKit が保護するもの, oracle.safe モジュールの仕組み, Oracle のフェイルオーバー時の動作, Oracle のネイティブ高可用性と SafeKit, SafeKit が Oracle に適さないケース, Oracle 高可用性に関する FAQ, 関連ページ"
hashpart: "what-safekit-protects-oracle, oracle-safe-module, oracle-failover-sequence, native-oracle-high-availability-vs-safekit, oracle-safekit-limits, oracle-ha-faq, related-pages"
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
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}, {"name": "Oracle Active Data Guard", "maker": "Oracle"}, {"name": "Oracle Automatic Storage Management", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Oracle の高可用性（データ損失ゼロ） {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit は、同期レプリケーションと自動フェイルオーバーを使用する2台のサーバーによる mirror クラスターで Oracle を保護します。共有ストレージは不要です。

サーバーに障害が発生すると、SafeKit は仮想 IP アドレスを移動し、もう一方のサーバーで Oracle を再起動します。このソリューションは Windows と Linux で動作します。

</div>

![SafeKit によるデータベースの高可用性：同期レプリケーションと自動フェイルオーバーを行う 2 台のデータベースサーバー、その下に接続されたアプリケーション](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Oracle 向け SafeKit mirror クラスター：仮想 IP、自動フェイルオーバー、自動フェイルバック、リアルタイムレプリケーション](/images/ja/safekit-oracle-1024.svg "w:512")

## Oracle 環境で SafeKit が保護するもの {#what-safekit-protects-oracle}

Oracle は両方のサーバーに同じ方法でインストールします。SafeKit は Oracle のソフトウェアをレプリケートしません。レプリケートするのは、データベースの稼働中に変更されるフォルダーだけです。

  * データベースの **データファイル**
  * **制御ファイル**
  * **オンライン REDO ログ**（ARCHIVELOG モードを使用する場合はアーカイブ REDO ログも）

レプリケーションは同期型で、バイトレベルで行われます。書き込みは両方のサーバーに書き込まれた時点で初めて完了が通知されます。そのため、コミット済みのトランザクションが失われることはありません（RPO = 0）。

クライアントは **仮想 IP アドレス** を介して Oracle に接続します。フェイルオーバー後も同じアドレスに再接続するため、クライアント側の変更は不要です。

<a class="btn-quick-install" href="/ja/quick-install/safekit-quick-installation-guide-with-oracle/">⚡ クイックインストールガイド：Oracle (oracle.safe) ></a>

## oracle.safe モジュールの仕組み {#oracle-safe-module}

**oracle.safe** モジュールは、Oracle 用にすぐに使える SafeKit の構成です。Windows 版と Linux 版があります。SafeKit Web コンソールで、いくつかの値を設定します。

| 設定 | Windows | Linux |
|---|---|---|
| SafeKit が起動する Oracle サービス（SERVICES マクロ） | デフォルトは `OracleService` です。インスタンスのサービス名（例：`OracleServiceORCL`）を入力します。リスナーサービスをリストに追加することもできます。 | デフォルトは `oracle` です。Oracle の systemd サービス名を入力します。通常は `dbora` で、`dbstart` と `dbshut` でリスナーとデータベースを起動します。このサービスがない場合は、モジュールを構成する前に作成してください。 |
| ブート時の起動 | SafeKit はこれらのサービスを **手動** に設定します。 | SafeKit はこれらのサービスのブート時の起動を **無効化** します。 |
| プロセスチェッカー | `oracle.exe` を監視します。1 つのインスタンスだけを監視するには、その SID をチェッカーに追加します。 | Oracle のバックグラウンドプロセス（`ora_*`）を監視します。1 つのインスタンスだけを監視するには、その SID をチェッカーに追加します。 |
| リスナーチェッカー | オプション（`tnslsnr.exe`）。デフォルトでは無効です。 | オプション（`tnslsnr`）。デフォルトでは無効です。 |
| 仮想 IP アドレス | Oracle Net (SQL\*Net) リスナーが使用します。`tnsnames.ora` または接続文字列でこのアドレスを指定します。 | Windows と同じです。 |
| レプリケーション対象フォルダー | デフォルトでは空です。データファイル、制御ファイル、REDO ログのフォルダーを入力します。 | Windows と同じです。 |

リスナーなど、ほかのサービスを Oracle と一緒に再起動するには、それらを SERVICES リストに追加します。

モジュールの `start_prim` スクリプトと `stop_prim` スクリプトは汎用です。SERVICES リストの順にサービスを起動し、逆の順に停止します。サービスが起動しない場合、SafeKit はモジュールを停止し、エラーをログに記録します。スクリプトを作成する必要はありません。特定の起動順序や停止順序が必要な場合は、Web コンソールから `start_prim` と `stop_prim` をカスタマイズできます。

### Oracle ベースのアプリケーションの保護 {#oracle-based-application}

アプリケーションが Oracle を使用している場合、SafeKit はデータベースだけでなく、アプリケーション全体を保護できます。

  * **アプリケーションサービス：** アプリケーションのサービスを、SERVICES リストの Oracle サービスの後に追加します。SafeKit はそれらを Oracle の後に起動し、Oracle の前に停止し、データベースと一緒にフェイルオーバーします。
  * **アプリケーションフォルダー：** Oracle データベースのフォルダーに加えて、アプリケーションのフォルダー（ファイル、構成、ドキュメント）をレプリケーション対象フォルダーに追加します。SafeKit はデータベースと同様に、それらを同期レプリケーションします。
  * **アプリケーションチェッカー：** モジュールの `oracle.exe`（Windows）または `ora_*`（Linux）のチェッカーと同様に、アプリケーションの各プロセスにプロセスチェッカーを追加します。より詳細にテストするには、アプリケーションのポートに TCP チェッカーを追加するか、カスタムチェッカーを追加します。カスタムチェッカーは、SQL クエリや HTTP リクエストなどでアプリケーションをテストするために作成するスクリプトです。チェッカーが障害を検出すると、SafeKit はアプリケーションを同じサーバーで再起動するか、もう一方のサーバーにフェイルオーバーします。

これは Oracle のネイティブソリューションとの大きな違いです。Data Guard と RAC が保護するのはデータベースだけです。アプリケーションサーバー、そのサービスとファイルには、別の高可用性ソリューションが必要です。

## Oracle のフェイルオーバー時の動作 {#oracle-failover-sequence}

  1. **通常運用：** Oracle はプライマリサーバーで動作します。SafeKit は、データファイル、制御ファイル、REDO ログへのすべての書き込みを、リアルタイムでセカンダリサーバーにレプリケートします。
  2. **障害：** プライマリサーバーが停止すると、セカンダリサーバーがそれを検出します（デフォルトで 30 秒）。Oracle のプロセスに障害が発生した場合、SafeKit はまず同じサーバーで Oracle を再起動します。
  3. **フェイルオーバー：** セカンダリサーバーが仮想 IP アドレスを引き継ぎ、Oracle サービスを起動します。
  4. **リカバリ：** Oracle はデータベースをオープンし、REDO ログから通常のクラッシュリカバリを実行します。REDO ログは同期レプリケーションされているため、コミット済みのトランザクションはすべて残っています。
  5. **フェイルバック：** 最初のサーバーが復旧すると、SafeKit は変更されたデータだけをバックグラウンドで再同期します。その間も Oracle は動作し続けます。

フェイルオーバー時間は、検出時間に Oracle の起動時間とクラッシュリカバリ時間を加えたものです。

レプリケーション、ハートビート、スプリットブレイン対策の詳細については、[mirror クラスターのアーキテクチャ](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)を参照してください。

## Oracle のネイティブ高可用性と SafeKit {#native-oracle-high-availability-vs-safekit}

Oracle にはネイティブの高可用性オプションがあります。読み取り可能なレプリカ、3 台以上のノード、非常に短いデータベースのフェイルオーバーが必要な場合など、状況によってはそれが適切な選択です。データベースまたはアプリケーションをそのファイルとともに保護する 2 ノードの単一ソリューションを、エディションを問わず、共有ストレージなしで使いたい場合は、**SafeKit** の方がシンプルです。

ソリューション | 自動フェイルオーバー | 最小構成 | 備考  
---|---|---|---  
Oracle Data Guard | あり（オブザーバー使用、Fast-Start Failover） | サーバー 2 台 + オブザーバー | Enterprise Edition  
Oracle Real Application Clusters (RAC) | あり | サーバー 2 台 + 共有ストレージ | 共有ストレージ。Enterprise Edition のオプション  
Oracle Standard Edition High Availability | あり | サーバー 2 台 + 共有ストレージ | 共有ストレージ（Oracle ASM）。Standard Edition 2  
SafeKit | あり | サーバー 2 台 | アプリケーション全体をフェイルオーバー：データベース、その他のアプリケーションサービスとそのデータフォルダー。全エディション対応  

## SafeKit が Oracle に適さないケース {#oracle-safekit-limits}

  * **レポートやバックアップ用に読み取り可能なスタンバイデータベースが必要な場合：** Oracle Active Data Guard を使用してください。SafeKit では、セカンダリサーバーは Oracle がオープンしないスタンバイコピーです。
  * **3 台以上のノード、またはデータベースの負荷分散が必要な場合：** Oracle RAC を使用してください。
  * **2 つのサイトが遠く離れている場合：** 同期レプリケーションには低いレイテンシーが必要です。一般的にはラウンドトリップ時間が 5 ms 未満です。レイテンシーが高い場合は、Data Guard などの非同期レプリケーションを使用してください。
  * **データベースが非常に大きい場合：** 障害後の再同期には、1 Gb/s ネットワークで 1 TB あたり約 3 時間、10 Gb/s で 1 TB あたり約 1 時間かかります。
  * **データベースが Oracle ASM に格納されている場合：** SafeKit は Oracle ASM をサポートしていません。SafeKit はファイルのフォルダーをレプリケートするため、データベースはファイルシステムに格納する必要があります。

セカンダリサーバーに関する Oracle のライセンス条件を確認してください。代替策として、[hyperv.safe](/ja/solutions/hyper-v-replication-automatic-failover-load-balancing/) または [kvm.safe](/ja/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) モジュールによる VM レベルの高可用性があります。この場合、Oracle は仮想マシン内に 1 回だけインストールされ、SafeKit が仮想マシン全体をレプリケートしてフェイルオーバーします。仮想マシン全体が再起動するため、フェイルオーバーには時間がかかります。

すべての制限事項については、[Oracle クイックインストールガイド](/ja/quick-install/safekit-quick-installation-guide-with-oracle/#safekit-ha-limitations)を参照してください。

## Oracle 高可用性に関する FAQ {#oracle-ha-faq}

### SafeKit は Oracle Standard Edition 2 で動作しますか？ {#oracle-se2}

はい。SafeKit はデータベースのファイルをレプリケートするため、Oracle のすべてのエディションで動作します。Data Guard に必要な Enterprise Edition は不要です。

### 同じサーバー上の複数の Oracle インスタンスを保護できますか？ {#oracle-several-instances}

はい。各インスタンスのサービスを SERVICES マクロに列挙し、SID ごとにチェッカーを追加し、各データベースのフォルダーをレプリケーション対象フォルダーに追加します。

### アプリケーションを変更する必要はありますか？ {#oracle-application-changes}

いいえ。アプリケーションは、サーバーのアドレスではなく仮想 IP アドレスに接続します。データベースは通常のフォルダーにそのまま置かれます。

### SafeKit は Oracle を使用するアプリケーションも保護できますか？ {#oracle-application-protection}

はい。[Oracle ベースのアプリケーションの保護](#oracle-based-application)を参照してください。

## 関連ページ {#related-pages}

  * [クイックインストールガイド：Oracle (oracle.safe)](/ja/quick-install/safekit-quick-installation-guide-with-oracle/)
  * [mirror クラスターのアーキテクチャ：リアルタイムレプリケーションとフェイルオーバー](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server の高可用性](/ja/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [PostgreSQL の高可用性](/ja/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL の高可用性](/ja/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [SafeKit のすべての高可用性ソリューション](/ja/solutions/)

Oracle および MySQL は Oracle またはその関連会社の登録商標です。

{{%  insert-safekit-4-buttons-ja  %}}