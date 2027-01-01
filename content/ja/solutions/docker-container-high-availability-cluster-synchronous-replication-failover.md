---
title: "データ損失ゼロの Docker 高可用性"
canonical: "https://safekit.eviden.com/ja/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/"
description: "SafeKit による Docker の高可用性：2 台のサーバーでボリュームを同期レプリケーションし、コンテナを自動フェイルオーバー。Kubernetes、Swarm、SAN は不要です。"
category: "solutions"
lang: "ja"
topics: "SAN 不要の SafeKit mirror クラスターと Docker の連携, Docker 環境で SafeKit が保護するもの, Docker 向け mirror.safe モジュールの構成方法, Docker 向け SafeKit mirror クラスターはどのように動作しますか？, 比較：SafeKit とコンテナオーケストレーター（Kubernetes/Docker Swarm/Nomad）, 比較：SAN 不要の SafeKit クラスターと従来の Docker HA, 比較：SafeKit とオープンソースの Linux HA（Pacemaker/Corosync/DRBD）, SafeKit が Docker に適さないケース, FAQ：SafeKit は Docker の高可用性をどのように実装しますか？, 関連ページ"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-docker, what-safekit-protects-docker, docker-mirror-safe-configuration, safekit-mirror-cluster, safekit-vs-container-orchestrators, safekit-docker-comparison, safekit-vs-linux-ha-stack, safekit-ha-limitations, how-safekit-implements-docker-ha, related-pages"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "SafeKit によるコンテナの高可用性：2 台のサーバー間でコンテナをリアルタイムに複製し、自動フェイルオーバー"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Docker"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# データ損失ゼロの Docker 高可用性 {#docker-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit による Docker の高可用性：同期レプリケーション、フェイルオーバー、2 台のサーバーでのアクティブ/アクティブを備えた、Kubernetes のシンプルな代替手段です。

</div>

![SafeKit によるコンテナの高可用性：2 台のサーバー間でコンテナをリアルタイムに複製し、自動フェイルオーバー](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit Docker アクティブ/アクティブ クラスター：コンテナ 1 はサーバー 1 でプライマリ、コンテナ 2 はサーバー 2 でプライマリとなり、それぞれもう一方のサーバーにリアルタイムでレプリケートされます](/images/ja/safekit-docker-active-active-720-720.svg "w:512")

**SafeKit の SAN 不要アーキテクチャによる Docker コンテナの高可用性。**

同じ 2 ノードクラスターで複数のコンテナを実行できます。**mirror.safe** モジュールを異なる名前で複数回デプロイし、コンテナまたはコンテナグループごとに 1 つのモジュールを使用します。各モジュールは、独自の仮想 IP アドレス、レプリケートされるディレクトリ、再起動スクリプトを持ちます。

各モジュールは、そのコンテナのデータをリアルタイムでレプリケートし、独立してフェイルオーバーします。コンテナ 1 をサーバー 1 で、コンテナ 2 をサーバー 2 で実行できます。両方のサーバーがアクティブで、負荷を分担します。これが**アクティブ/アクティブ クラスター**です。一方のサーバーに障害が発生すると、もう一方のサーバーがすべてのコンテナを実行します。

SafeKit Web コンソールでは、負荷を分散するために各モジュールを一方のサーバーからもう一方のサーバーへ移動できます。フェイルオーバー後に 1 台ですべてのコンテナを実行できるよう、各サーバーのサイズを決めてください。1 つのクラスターで最大 32 個の mirror モジュールを実行できます。

これは、サーバーが 2 台のサイト向けの **Kubernetes** のシンプルな代替手段です。明確な制限があります。負荷分散は静的（各コンテナを実行するサーバーはユーザーが決定）で、クラスターは 2 ノードのみであり、コンテナの自動スケジューリングや自動スケーリングはありません。その代わり、デプロイと運用ははるかにシンプルです。コントロールプレーン、3 ノードの etcd クォーラム、Ingress や分散ストレージ層を管理する必要はありません。2 台のサーバーで Kubernetes が必要な場合は、[わずか 2 ノードでの Kubernetes K3s の高可用性](</ja/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>)を参照してください。

## SAN 不要の SafeKit mirror クラスターと Docker の連携 {#how-the-sanless-safekit-mirror-cluster-works-with-docker}

SafeKit は、コンテナ向けのシンプルな高可用性ソリューションです。ローカルやエッジのワークロードには **Kubernetes** は重すぎる、または複雑すぎると考える組織向けに設計されています。

**SafeKit** は、Linux 上で **Docker 向けの 2 ノード高可用性クラスター**を 1 つのソフトウェアで提供します。自分で構築する必要がある複雑な Linux HA スタック（ノードメンバーシップ用の **Corosync**、リソース管理用の **Pacemaker**、ブロックレベルレプリケーション用の **DRBD**）を置き換えます。

SafeKit は、リアルタイムの同期レプリケーションと**自動的に切り替わる仮想 IP アドレス**を使用します。その結果、**SAN 不要のクラスター**が実現し、高価な共有ストレージは不要です。クライアントは透過的に再接続し、フェイルオーバーは高速かつ自動で、**データ損失はありません（RPO=0）**。

  * ✅ **Kubernetes の代替：** Kubernetes のネットワーク（Ingress、ロードバランサー）やオーケストレーションなしで、コンテナの高可用性を実現します。
  * ✅ **シンプルなアーキテクチャ：** 1 つのソフトウェアで Corosync、Pacemaker、DRBD を置き換えます。
  * ✅ **共有ストレージ不要：** ローカルディスクとバイトレベルのレプリケーションによる SAN 不要のアーキテクチャです。
  * ✅ **仮想 IP（VIP）の自動フェイルオーバー：** フェイルオーバー後、クライアントは透過的に再接続します。
  * ✅ **同期レプリケーション：** 2 つのノード間でデータ損失はありません（RPO=0）。
  * ✅ **自動フェイルオーバーと自動フェイルバック：** 手動スクリプトなしで、アプリケーションはもう一方のノードで素早く再起動します。



<a class="btn-quick-install" href="/ja/quick-install/safekit-quick-installation-guide-with-docker/">⚡ Docker 向け HA クイックインストールガイド ></a>

## Docker 環境で SafeKit が保護するもの {#what-safekit-protects-docker}

Docker Engine は両方のサーバーにインストールし、実行しておきます。SafeKit は Docker 自体をレプリケートしません。レプリケートするのは、コンテナの**永続データ**だけです。

  * コンテナが使用する **Docker ボリューム**（デフォルトでは `/var/lib/docker/volumes/<volume>/_data`）
  * コンテナにマウントされた**ホストのフォルダー**（バインドマウント）
  * オプションで、レプリケーション対象フォルダーに置いた場合は、**Compose ファイル**と構成ファイル

`/var/lib/docker` フォルダー全体はレプリケートしないでください。このフォルダーには Docker Engine の状態が格納されており、Docker Engine は両方のサーバーで動作します。

コンテナの**イメージ**はレプリケートされません。両方のサーバーで、同じタグのイメージを pull してください（同じレジストリからの pull も可能です）。コンテナは、起動せずに両方のサーバーで作成します。たとえば、`docker compose up --no-start` または `docker create` を使用します。

クライアントは**仮想 IP アドレス**を介してアプリケーションに接続します。フェイルオーバー後は、もう一方のサーバー上の同じアドレスに再接続します。

## Docker 向け mirror.safe モジュールの構成方法 {#docker-mirror-safe-configuration}

Docker では、SafeKit に付属する汎用の **mirror.safe** モジュールを使用します。SafeKit Web コンソールで、いくつかの値を設定します。

| 設定 | Docker での値 |
|---|---|
| 仮想 IP アドレス | クライアントが使用するアドレスです。コンテナが仮想 IP アドレスで応答するように、コンテナのポートをホストのすべてのアドレスで公開します（デフォルトの `-p 8080:80`）。 |
| レプリケーション対象フォルダー | Docker ボリュームの `_data` フォルダー（パスは `docker volume inspect <volume>` で確認できます）と、バインドマウントされたホストのフォルダーです。 |
| `start_prim` スクリプト | コンテナを起動します。たとえば、`docker compose -f /opt/app/compose.yaml start` または `docker start <container>` です。 |
| `stop_prim` スクリプト | コンテナを停止します。たとえば、`docker compose -f /opt/app/compose.yaml stop` または `docker stop <container>` です。 |
| 再起動ポリシー | これらのコンテナには、再起動ポリシー `no`（デフォルト）を使用します。Docker がブート時にコンテナを起動してはいけません。コンテナは SafeKit がプライマリサーバーでのみ起動します。 |
| Docker Engine | `docker` サービスは、両方のサーバーで有効にし、実行したままにします。フェイルオーバーの対象ではありません。 |

SafeKit は、プライマリサーバーで `start_prim` を実行し、フェイルオーバーまたはスイッチオーバーの前に `stop_prim` を実行します。これらのスクリプトには任意のコマンドを記述できます。たとえば、複数のコンテナを決まった順序で起動できます。

### コンテナ内で動作するアプリケーションの保護 {#docker-application-checkers}

  * **アプリケーションごとに 1 つのモジュール：** 1 つのアプリケーションのコンテナ（たとえば Web サーバーとそのデータベース）を、そのボリュームとともに同じモジュールに配置します。SafeKit はそれらを一緒に起動、停止、フェイルオーバーします。
  * **アプリケーションチェッカー：** 仮想 IP アドレスとアプリケーションのポートに TCP チェッカーを追加するか、カスタムチェッカーを追加します。カスタムチェッカーは、HTTP リクエストや SQL クエリなどでアプリケーションをテストするスクリプト、または `docker ps` でコンテナが動作していることを確認するスクリプトです。チェッカーが障害を検出すると、SafeKit は同じサーバーでコンテナを再起動するか、もう一方のサーバーにフェイルオーバーします。

## Docker 向け SafeKit mirror クラスターはどのように動作しますか？ {#safekit-mirror-cluster}

  1. **通常運用：** コンテナはプライマリサーバーで動作します。SafeKit は、ボリュームとフォルダーへのすべての書き込みを、リアルタイムかつ同期でセカンダリサーバーにレプリケートします（RPO = 0）。
  2. **障害：** プライマリサーバーが停止すると、セカンダリサーバーがそれを検出します（デフォルトで 30 秒）。チェッカーがアプリケーションの障害を検出した場合、SafeKit はまず同じサーバーでコンテナを再起動します。
  3. **フェイルオーバー：** セカンダリサーバーが仮想 IP アドレスを引き継ぎ、`start_prim` を実行します。コンテナは最新のボリュームから起動します。
  4. **リカバリ：** コンテナ内のアプリケーションは、電源障害の後と同じように起動します。すべての書き込みは同期レプリケーションされているため、コミット済みのデータが失われることはありません。
  5. **フェイルバック：** 最初のサーバーが復旧すると、SafeKit は変更されたデータだけをバックグラウンドで再同期します。その間もコンテナは動作し続けます。

フェイルオーバー時間は、検出時間にコンテナの起動時間を加えたものです。

レプリケーション、ハートビート、スプリットブレイン対策の詳細については、[mirror クラスターのアーキテクチャ](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)を参照してください。

## 比較：SafeKit とコンテナオーケストレーター（Kubernetes/Docker Swarm/Nomad） {#safekit-vs-container-orchestrators}

項目 | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
HA に必要な最小ノード数 | 2 | コントロールプレーン 3 ノード（etcd クォーラム） | マネージャー 3 台（Raft クォーラム） | サーバー 3 台（Raft クォーラム）  
永続データのレプリケーション | 内蔵：同期レプリケーション | 別のストレージ層：SAN/NAS または分散ストレージ（CSI） | 外部ストレージ（ボリュームプラグインまたは CSI） | 外部ストレージ（CSI プラグイン）  
負荷分散 | 静的：各コンテナのサーバーをユーザーが選択 | 自動スケジューリングと自動スケーリング | レプリケートされたサービスの自動スケジューリング | 自動スケジューリング  
デプロイと運用 | シンプル：1 つの製品と Web コンソール | 複雑：コントロールプレーン、ネットワーク、ストレージの管理が必要 | Kubernetes よりシンプル | Kubernetes よりシンプル  

Kubernetes は The Linux Foundation の登録商標です。Docker および Docker Swarm は Docker, Inc. の商標です。HashiCorp および Nomad は HashiCorp, Inc. の商標です。DRBD は LINBIT の登録商標です。

## 比較：SAN 不要の SafeKit クラスターと従来の Docker HA {#safekit-docker-comparison}

機能 | 従来の HA（Kubernetes / 共有ストレージ） | SafeKit（SAN 不要の mirror）  
---|---|---  
ストレージアーキテクチャ | 高価な **SAN または NAS**（共有ディスク）が必要 | シェアードナッシング：ローカルディスクのみ  
レプリケーションの種類 | 多くの場合ブロックレベル（設定が複雑） | バイトレベルのファイルレプリケーション（透過的）  
データの整合性 | 外部ストレージの信頼性に依存 | 同期レプリケーション（RPO=0）  
ネットワーク設定 | 複雑（ロードバランサー、Ingress など） | 仮想 IP（VIP）の自動フェイルオーバー  
必要なスキル | エキスパート（Kubernetes とクラスタリングの専門家） | シンプル：特別なスキルは不要  
フェイルバック | 手動または複雑な再同期 | 変更されたデータの自動再同期  
  
## 比較：SafeKit とオープンソースの Linux HA（Pacemaker/Corosync/DRBD） {#safekit-vs-linux-ha-stack}

機能 | Linux HA スタック（Pacemaker + Corosync + DRBD） | SafeKit（SAN 不要の mirror）  
---|---|---  
アーキテクチャ | モジュール型：3 つ以上の個別ツールとカーネルモジュールを管理する必要があります。 | オールインワン：レプリケーションとフェイルオーバーを 1 つのソフトウェアで実現します。  
レプリケーションのレベル | ブロックレベル（DRBD）：パーティションまたはディスクボリューム全体をレプリケートします。 | バイトレベル（SafeKit）：ファイル内の変更されたデータのみをレプリケートします。  
設定 | 複雑：順序制約（仮想 IP、マウント）、復旧スクリプト、クォーラム/フェンシングのルールをプログラムするには、コマンドラインの専門知識が必要です。 | シンプル：Web コンソールとすぐに使えるアプリケーションモジュール。  
フェンシング（STONITH） | データ破損を防ぐために必須：STONITH（Shoot The Other Node In The Head）は、フェンスデバイスを使用して障害が発生したサーバーの電源を切るか再起動します。たとえば、サーバーの管理ボード（IPMI/iDRAC/iLO）、SBD 付きのウォッチドッグ、クラウド API などです。 | ソフトウェアベース：[追加ハードウェアなしでスプリットブレインを解決します。](</ja/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
フェイルバック | 手動で技術的：再同期中にデータの不一致やスプリットブレインが発生するリスクがあります。 | 自動かつ透過的：バックグラウンドでの再同期と安全なフェイルバック。  
保守 | 各コンポーネントの更新とトラブルシューティングには専門スキルが必要です。 | システム管理者が Web コンソールで簡単に保守できます。  

## SafeKit が Docker に適さないケース {#safekit-ha-limitations}

  * **自動スケジューリング、自動スケーリング、または 3 台以上のノードが必要な場合：** Kubernetes や Docker Swarm などのオーケストレーターを使用してください。SafeKit では、コンテナグループごとに実行するサーバーをユーザーが選択します。
  * **コンテナがステートレスな場合：** データを保持しないコンテナであれば、ロードバランサーの背後に複数のインスタンスを置くだけで十分な場合があります。SafeKit は、ステートレスなアプリケーション向けに、負荷分散を備えた [farm クラスター](/ja/architectures/network-load-balancing-cluster/)も提供しています。
  * **2 つのサイトが遠く離れている場合：** 同期レプリケーションには低いレイテンシーが必要です。一般的にはラウンドトリップ時間が 5 ms 未満です。レイテンシーが高い場合は、非同期レプリケーションを使用してください。
  * **データボリュームが非常に大きい場合、または数百万のファイルを含む場合：** 障害後の再同期には、1 Gb/s ネットワークで 1 TB あたり約 3 時間、10 Gb/s で 1 TB あたり約 1 時間かかります。ファイル数が約 1,000,000 を超える場合も、再同期に時間がかかります。
  * **32 個を超える独立したモジュールが必要な場合：** 1 つの SafeKit クラスターで実行できる mirror モジュールは最大 32 個です。

すべての制限事項については、[Docker クイックインストールガイド](/ja/quick-install/safekit-quick-installation-guide-with-docker/#safekit-ha-limitations)を参照してください。

## FAQ：SafeKit は Docker の高可用性をどのように実装しますか？ {#how-safekit-implements-docker-ha}

### 2 台のサーバーで Docker の高可用性を実現するには？ {#how-can-i-achieve-high-availability-for-docker-on-two-servers}

**SafeKit** は、共有ディスクなしで 2 台の冗長サーバー間の高可用性を提供します。コンテナの永続データを含むディレクトリの**リアルタイムレプリケーション**を設定します。サーバーに障害が発生すると、SafeKit は自動的にフェイルオーバーし、数秒でもう一方のサーバー上のコンテナを再起動します。

### Docker コンテナの自動ネットワークフェイルオーバーはどのように機能しますか？ {#how-does-automatic-network-failover-work-for-docker-containers}

SafeKit は**自動的に切り替わる仮想 IP（VIP）アドレス**を使用します。クライアントはこの 1 つのアドレスに接続します。プライマリサーバーに障害が発生すると、SafeKit は **Gratuitous ARP** を使用して仮想 IP をもう一方のサーバーに移動します。クライアントは、アプリケーションが再起動したサーバー上の同じ IP アドレスに透過的に再接続します。

### Docker 向けの「SAN 不要」クラスターとは何ですか？ {#what-is-a-sanless-cluster-for-docker}

**SAN 不要のクラスター**は、高価なストレージエリアネットワーク（SAN）やネットワーク接続ストレージ（NAS）なしで高可用性を提供します。**SafeKit** は**同期レプリケーション**を使用して、2 台のサーバーのローカルディスク間でデータをコピーします。共有ストレージが単一障害点ではなくなり、**目標復旧時点（RPO）はゼロ**です。つまり、フェイルオーバー中にデータは失われません。

### Kubernetes のスキルがなくても Docker クラスターを構築できますか？ {#is-it-possible-to-set-up-a-docker-cluster-without-kubernetes-skills}

はい。この記事では、クラスタリングのスキルも Kubernetes も使わずに [Docker クラスターを素早く構築する方法](</ja/quick-install/safekit-quick-installation-guide-with-docker/>)を説明します。SafeKit の**再起動スクリプト**がコンテナを自動的に起動・停止します。このソリューションは、Kubernetes よりもはるかに簡単に導入・保守できます。

### SafeKit のレプリケーションは、DRBD のようなブロックレベルのソリューションとどう違いますか？ {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-docker}

DRBD など、SAN 不要のソリューションの多くは**ブロックレベルのレプリケーション**を使用します。**SafeKit** は**ファイルレベルのレプリケーション**を使用します。これはアプリケーションに対して透過的です。データを新しいレプリケーション用ディスクボリュームに移動する必要はありません。**システムディスク**上にあっても、既存のアプリケーションフォルダーをレプリケーション対象として設定するだけです。ディスクの再構成やアプリケーションの変更なしで、アプリケーションがすでにインストールされている場所で高可用性を実装できます。

### SafeKit はほかのアプリケーションにも高可用性を提供できますか？ {#can-safekit-provide-high-availability-for-applications-beyond-docker}

はい。**SafeKit** は **Windows と Linux** に対応した汎用の高可用性ソフトウェアです。あらゆるディレクトリ、サービス、データベースに**リアルタイムレプリケーションと自動フェイルオーバー**を提供します。**Hyper-V と KVM の仮想マシン**、**Docker**、**K3s**、**クラウドアプリケーション**など、多くのテクノロジーをサポートします。SafeKit は、専用ハードウェアなしで、あらゆる IT 環境の重要なワークロードを保護します。

### アクティブ/アクティブ クラスターで複数の Docker コンテナを実行できますか？ {#can-i-run-several-docker-containers-in-an-active-active-cluster}

はい。コンテナごとに異なる名前で **mirror.safe** モジュールを 1 つずつデプロイします。各モジュールは、独自の仮想 IP アドレスを使用して、そのコンテナを独立してレプリケートおよび再起動します。一部のコンテナはサーバー 1 で、その他はサーバー 2 で実行されるため、両方のサーバーがアクティブになります。SafeKit コンソールでは、負荷を分散するために各コンテナを一方のサーバーからもう一方のサーバーへ移動できます。

### どの Docker データをレプリケートする必要がありますか？ {#docker-which-data-to-replicate}

コンテナの永続データだけです。つまり、Docker ボリュームの `_data` フォルダーと、コンテナにマウントされたホストのフォルダーです。イメージ、コンテナの定義、Docker Engine の状態は、各サーバーに残ります。

### Docker Compose を使用できますか？ {#docker-compose}

はい。`docker compose up --no-start` で、両方のサーバーにアプリケーションを作成します。次に、`start_prim` に `docker compose start` を、`stop_prim` に `docker compose stop` を記述します。Compose ファイルのボリュームをレプリケートします。

## 関連ページ {#related-pages}

  * [クイックインストールガイド：Docker (mirror.safe)](/ja/quick-install/safekit-quick-installation-guide-with-docker/)
  * [Podman の高可用性](/ja/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [2 ノードでの Kubernetes K3s の高可用性](/ja/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/)
  * [mirror クラスターのアーキテクチャ：リアルタイムレプリケーションとフェイルオーバー](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [KVM の高可用性](/ja/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [SafeKit のすべての高可用性ソリューション](/ja/solutions/)

{{%  insert-safekit-4-buttons-ja  %}}
