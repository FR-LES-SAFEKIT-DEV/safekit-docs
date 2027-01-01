---
title: "わずか 2 ノードで実現する Kubernetes K3s の高可用性"
canonical: "https://safekit.eviden.com/ja/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "SafeKit による 2 ノードの K3s 高可用性：MariaDB データストアと NFS ボリュームのレプリケーション、仮想 IP、自動フェイルオーバー。etcd クォーラムも Longhorn も不要です。"
category: "solutions"
lang: "ja"
topics: "シンプルな K3s 高可用性：MetalLB と Longhorn ではなく SafeKit を選ぶ理由, Kubernetes K3s で SafeKit mirror クラスターはどのように動作しますか？, k3s.safe モジュールのしくみ, 比較：SafeKit と標準の K3s スタック（MetalLB と Longhorn）, SafeKit が K3s に適さないケース, FAQ：SafeKit は Kubernetes K3s の高可用性クラスターをどのように実装しますか？, 関連ページ"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, k3s-safe-module, safekit-k3s-ha-comparison, safekit-ha-limitations, safekit-mirror-k3s-cluster, related-pages"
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
schemaApplications: ["K3s"]
schemaMentions: [{"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}, {"name": "kube-vip", "maker": "kube-vip project"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# わずか 2 ノードで実現する Kubernetes K3s の高可用性 {#kubernetes-k3s-high-availability-with-just-two-nodes}

<div class="hero">

<div class="hero-copy">

SafeKit による 2 ノードの Kubernetes K3s 高可用性：同期レプリケーションと自動フェイルオーバー。外部ストレージも etcd クォーラムも不要です。

</div>

![SafeKit によるコンテナの高可用性：2 台のサーバー間でコンテナをリアルタイムに複製し、自動フェイルオーバー](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![2 ノード K3s 高可用性のための SafeKit アーキテクチャ：仮想 IP、リアルタイムレプリケーション、自動フェイルオーバー](/images/ja/safekit-mirror-k3s-1024.svg "w:512")

**2 ノード K3s クラスター向けのシェアードナッシング高可用性（HA）**

## シンプルな K3s 高可用性：MetalLB と Longhorn ではなく SafeKit を選ぶ理由 {#safekit-k3s-ha-introduction}

K3s の高可用性で一般的に使われるオープンソースのアドオン（仮想 IP 用の MetalLB または kube-vip、レプリケートされたストレージ用の Longhorn）は、大規模なデータセンターではうまく機能しますが、2 ノードのオンプレミス拠点には複雑です。**SafeKit** は、これらの個別のネットワークツールとストレージツールを 1 つの高可用性エンジンに置き換えます。

### 2 ノード K3s の高可用性（HA）に SafeKit を使う理由 {#why-use-safekit-for-2-node-k3s-high-availability-ha}

  * **本当の 2 ノード高可用性：** SafeKit は、**2 ノード**だけで完全な冗長性を実現します。_etcd_ クォーラムのための 3 台目のノードは不要です。
  * **データ損失ゼロ（RPO=0）：** **バイトレベルの同期レプリケーション**が重いブロックストレージを置き換え、ローカル SSD の性能を発揮します。
  * **ファイルレベルのレプリケーション：** レプリケーションはアプリケーションに対して透過的です。SafeKit は、データベースと関連するすべてのフォルダーやデータを保護します。既存のフォルダーを、インストールされている場所のままレプリケートできます。**システムディスク**上でもかまいません。
  * **組み込みの仮想 IP（VIP）：** SafeKit はクラスターの IP アドレスをカーネルレベルで管理します。**MetalLB** の設定は不要です。
  * **自動フェイルオーバーと自動フェイルバック：** ノードに障害が発生すると、もう一方のノードがすぐに処理を引き継ぎます。障害が発生したノードが修復されると、SafeKit は手動操作なしで**データを自動的に再同期**します。
  * **非常に少ないオーバーヘッド：** SafeKit には、ストレージ Pod（CSI/Longhorn）もネットワーク Pod（CNI/MetalLB）も必要ありません。より多くの RAM と CPU をアプリケーションに使えます。
  * **IT ジェネラリスト向け：** **シンプルな Web コンソール**と自動デプロイスクリプトが、ネットワークとストレージのための複雑な**インフラストラクチャ YAML** を置き換えます。アプリケーションに集中できます。


<a class="btn-quick-install" href="/ja/quick-install/safekit-quick-installation-guide-with-kubernetes/">⚡ Kubernetes HA クラスターのクイックインストールガイド ></a>

## Kubernetes K3s で SafeKit mirror クラスターはどのように動作しますか？ {#safekit-mirror-cluster}

### SafeKit はどのように K3s の高可用性を実現しますか？ {#safekit-k3s-architecture-table}

**SafeKit を使用した 2 ノード K3s クラスターのアーキテクチャと冗長性**

2 ノード K3s クラスター | SafeKit PRIM（プライマリノード） | SafeKit SECOND（セカンダリノード）  
---|---|---  
ワークロード | K3s のマスターサービスとエージェントサービスが稼働しています。クラスターを管理し、Pod を実行します。 | K3s のマスターサービスとエージェントサービスもここで稼働しています。負荷を分担し、高可用性を確保します。  
NFS ストレージと PV |  • 仮想 IP と NFS ポートをホスト<br>• アクティブな NFS エクスポートを管理<br>• K3s の永続ボリューム（PV）を格納  | 同期ミラーリング：SafeKit はすべての永続ボリュームをリアルタイムでレプリケートします。データ損失はありません。  
構成データベース |  • 仮想 IP と MariaDB ポートをホスト<br>• アクティブな K3s 構成データベースを管理  | データベースのレプリケーション：MariaDB データベースは同期的にミラーリングされるため、フェイルオーバー時もクラスターの状態が保持されます。  
  
**自動フェイルオーバー：** プライマリノードに障害が発生すると、SafeKit は仮想 IP とストレージサービスを自動的にセカンダリノードへ移動します。K3s クラスターは動作を続けます。

### ステップ 1. mirror クラスターにおけるバイトレベルのファイルレプリケーション {#step-1-byte-level-file-replication-in-a-mirror-cluster}

このステップは、**サーバー 1（PRIM）** と**サーバー 2（SECOND）** の間の高可用性アーキテクチャを示しています。[アーキテクチャの表](#safekit-k3s-architecture-table)のとおり、両方のサーバーで K3s のマスターとエージェントのコンポーネントが動作します。


![Kubernetes K3s mirror クラスターにおけるバイトレベルのファイルレプリケーション](/images/en/safekit-prim-second-300.png "w:300")


**仮想 IP（VIP）**、**NFS 永続ストレージ**、**MariaDB** は、サーバー 1（PRIM）でのみ稼働します。両方のノードの K3s マスターは、仮想 IP と MariaDB ポートを通じてクラスターの状態を読み取ります。SafeKit は、MariaDB と NFS 永続ファイルの[同期レプリケーション](</ja/best-practises/synchronous-replication-vs-asynchronous-replication/>)を行います。障害が発生しても**データは失われません（RPO=0）**。

K3s マスターは、K3s エージェントと直接通信して、ワークロードを両方のノード（またはそれ以上）に分散します。外部クライアントは、PRIM ノード上の[クラスターの仮想 IP アドレス](</ja/best-practises/how-a-virtual-ip-address-works/>)に接続します。K3s マスターは、Kubernetes の標準的な仕組みで、各ノード上の Pod にトラフィックを送ります。Pod も、仮想 IP と NFS ポートを通じて、PRIM サーバー上の**永続ボリューム（PV）** にアクセスします。

### ステップ 2. 自動フェイルオーバーとサービスの継続 {#step-2-automatic-failover-and-service-continuity}

**サーバー 1（PRIM）** に障害が発生すると、**サーバー 2（SECOND）** が自動的にクラスターを引き継ぎます。


![Kubernetes K3s mirror クラスターにおけるフェイルオーバー](/images/en/safekit-stop-alone-300.png "w:300")


SafeKit は障害を検出し、クラスターの**仮想 IP アドレス**をすぐにサーバー 2 へ移動します。続いて、ローカルの **MariaDB** と **NFS サービス**を起動します。ステップ 1 の同期レプリケーションにより、すべての MariaDB データベースと NFS 永続ボリューム（PV）のファイルは、サーバー 2 上ですでに最新の状態です。データは失われません。

クラスターの状態は保持されるため、サーバー 2 の **K3s マスター**は動作を続けます。サーバー 1 のエージェントが失われたことを検出し、影響を受けた Pod を残りの K3s エージェントに自動的に再スケジュールします。フェイルオーバーの合計時間（RTO）は、障害の検出時間（デフォルトで 30 秒）と、セカンダリノードで K3s が起動するまでの時間の合計です。

サーバー 1 の停止中、MariaDB と NFS はサーバー 2 で動作を続け、変更はローカルにのみ書き込まれます。

### ステップ 3. フェイルバックと自動再統合 {#step-3-failback-and-automatic-reintegration}

**フェイルバック**は、問題を解決した後にサーバー 1 が再起動すると行われます。SafeKit は MariaDB と NFS のファイルを自動的に再同期し、停止中にサーバー 2 で変更されたデータだけをコピーします。再統合の間も**サービスは中断されません**。K3s のマスターとエージェントはサーバー 2 で動作を続けます。


![K3s mirror クラスターにおける自動再同期とフェイルバック](/images/en/safekit-resynchro-alone-300.png "w:300")


SafeKit は、サーバーの停止のしかたに応じて復旧時間を調整します。

  * **正常なシャットダウン：** サーバー 1 で SafeKit が正常に停止された場合、**変更追跡ビットマップ**を使用して、ファイル内の変更された領域だけを再同期します。再統合は非常に高速です。
  * **システムクラッシュ（電源障害など）：** サーバー 1 が異常停止した場合、安全のためビットマップは使用しません。SafeKit は最後の同期ポイント以降に変更されたすべてのファイルを再同期し、**データの完全な整合性**を保証します。


### ステップ 4. 高可用性と負荷分散の回復 {#step-4-restoring-high-availability-and-load-distribution}

再統合の後、クラスターはステップ 1 と同じように再び**完全なミラーモード**になります。高可用性が回復します。**MariaDB** と **NFS** はサーバー 2 で稼働を続け、SafeKit はすべてのファイルの変更をリアルタイムでサーバー 1 へレプリケートします。


![Kubernetes K3s mirror クラスターにおける通常運用への復帰](/images/en/safekit-second-prim-300.png "w:300")


**K3s マスター**と **K3s エージェント**は、サーバー 1 で自動的に再起動します。Kubernetes スケジューラーはサーバー 1 を再び正常なノードと認識し、Pod を戻して両方のサーバーに負荷を分散できます。

MariaDB と NFS を再びサーバー 1（本来の PRIM の役割）で実行したい場合、管理者は適切なタイミングで Web コンソールから手動で**切り替え**を開始できます。構成で自動化することもできます。

## k3s.safe モジュールのしくみ {#k3s-safe-module}

**k3s.safe** モジュールは、Linux 上の 2 ノード K3s クラスター向けの、すぐに使える SafeKit の構成です。モジュールに付属する `k3sconfig.sh` スクリプトは、2 台の Ubuntu 24.04 ノードに MariaDB、NFS サーバー、SafeKit、K3s をインストールし、モジュールを構成します。

| 設定 | k3s.safe での値 |
|---|---|
| `VIRTUALIP` | クラスターの仮想 IP アドレスです。MariaDB と NFS サーバーはこのアドレスで待ち受け、クライアントはこのアドレスを通じて K3s のサービスにアクセスします。 |
| K3s データストア | K3s は、etcd ではなく **MariaDB**（外部データストア）にクラスターの状態を格納します。SafeKit は `/var/lib/mysql` をレプリケートし、`mariadbd` プロセスを監視します（`MYSQLPROC` マクロ）。 |
| `STORAGEDIR` | デフォルトは `/var/SKreplicated-storage` です。XFS ファイルシステムとしてフォーマットされた 1 つのファイル `replicatedVolume` を格納します。SafeKit はこのフォルダーをレプリケートします。 |
| `NFSPROVDIR` | デフォルトは `/var/SKexported-storage` です。プライマリノードは、レプリケートされたボリュームファイルをこのフォルダーにマウントし、NFS でエクスポートします。 |
| 永続ボリューム | `nfs-subdir-external-provisioner` Helm チャートが、`nfs-client` ストレージクラスを使用して、この NFS 共有上に Pod の永続ボリューム（PV）を作成します。 |

モジュールのスクリプトが行う処理：

  * **プライマリノード（`start_prim`）：** 仮想 IP で MariaDB を起動し、レプリケートされたボリュームをマウントし、NFS サーバーを起動して共有をエクスポートします。続いて K3s を起動し、ノードをスケジュール可能にします（`kubectl uncordon`）。
  * **セカンダリノード（`start_second`）：** K3s を起動し、ノードをスケジュール可能にします。両方のノードで Pod が動作します。
  * **停止時（`stop_prim`）：** ノードをドレインし（`kubectl drain`）、K3s を停止し、NFS サーバーを停止してボリュームをアンマウントしてから、MariaDB を停止します。

デプロイで別の処理が必要な場合は、Web コンソールからスクリプトを編集できます。

### K3s で動作するアプリケーションの保護 {#k3s-application-checkers}

アプリケーションは、通常の Kubernetes ツール（Helm、YAML）でデプロイします。永続ボリュームには `nfs-client` ストレージクラスを使用してください。これにより、アプリケーションのデータは SafeKit によってレプリケートされます。K3s のサービスロードバランサー（Klipper）は仮想 IP アドレスで待ち受けるため、フェイルオーバー後もユーザーは `http://<virtual-ip>:<port>` でアプリケーションにアクセスできます。

  * **Kubernetes のプローブ：** K3s は、liveness プローブを使用して、障害が発生した Pod をどちらのノードでも再起動します。
  * **SafeKit のチェッカー：** 重要なサービスの仮想 IP アドレスとポートに TCP チェッカーを追加するか、カスタムチェッカーを追加します。カスタムチェッカーは、HTTP リクエストなどでアプリケーションをテストするスクリプトです。チェッカーが障害を検出すると、SafeKit は同じノードでモジュールを再起動するか、もう一方のノードにフェイルオーバーします。

## 比較：SafeKit と標準の K3s スタック（MetalLB と Longhorn） {#safekit-k3s-ha-comparison}

**比較：SafeKit と標準のオープンソーススタック（MetalLB + Longhorn）**

機能 | SafeKit（k3s.safe） | MetalLB + Longhorn（標準の Kubernetes）  
---|---|---  
アーキテクチャ | オールインワン：ネットワーク、レプリケーション、フェイルオーバーを 1 つのパッケージで提供します。 | 自分で構築するスタック：複数の個別パッケージ（CNI、CSI、ロードバランサー）が必要です。  
ハードウェア | 本当の 2 ノード HA：3 台目の監視ノードなしで完全な冗長性を実現します。 | 組み込み etcd の場合はサーバーノード 3 台、または外部データストア（それ自体が高可用性である必要あり）を使用するサーバーノード 2 台。Longhorn はデフォルトで 3 つのレプリカを保持します。  
ネットワーク（VIP） | ネイティブ：仮想 IP はオペレーティングシステムが管理し、K3s に対して透過的です。 | 複雑：MetalLB を L2 または BGP の構成でインストールする必要があります。speaker Pod が各ノードの CPU と RAM を消費します。  
ストレージ | バイトレベルの同期レプリケーション：既存のフォルダーを標準のシステムディスク上でリアルタイムにレプリケートします。CPU とネットワークの負荷は低く抑えられます。 | ブロックレベル：ストレージ Pod を使用する分散ブロックストレージ（Longhorn）で、より多くのリソースを消費します。  
フェイルオーバー | 独立型：SafeKit はコンテナランタイムの外部で動作します。オペレーティングシステムとハードウェアを直接監視するため、Kubernetes のコントロールプレーンやコンテナエンジンがハングしてもフェイルオーバーが機能します。 | Kubernetes のノード検出に依存：障害が発生したノードは約 1 分後に NotReady になり、Longhorn ボリュームを使用する Pod は約 5～7 分後に別のノードで再起動します。そのためには Longhorn の「Pod Deletion Policy When Node is Down」設定、または手動での強制削除が必要です。  
管理 | シンプル：1 つの Web コンソールで管理でき、Kubernetes の専門家は不要です。 | 専門的：YAML、Helm、Kubernetes コントローラーに関する十分な知識が必要です。  
  
**まとめ**：標準スタック（MetalLB + Longhorn）はモジュール型で Kubernetes の専門家に適していますが、ネットワークとストレージのフェイルオーバーは Kubernetes のノード検出に依存します。**SafeKit** は Kubernetes の外部にある独立したレイヤーとして動作し、独自のハートビートで障害ノードを検出して、仮想 IP、MariaDB、NFS ストレージをもう一方のノードに移します。復旧は自動で、データの一貫性も保たれます。3 ノードのクォーラムも複雑な構成も必要ありません。

SafeKit にも制限があります。クラスターは 2 ノードのみで、永続ボリュームはプライマリノードから NFS で提供されるため、セカンダリノード上の Pod はネットワーク経由でアクセスします。

Kubernetes は The Linux Foundation の登録商標です。

## SafeKit が K3s に適さないケース {#safekit-ha-limitations}

  * **3 台以上のノードや大規模なクラスターが必要な場合：** 3 台のサーバーノード上の組み込み etcd、または高可用性の外部データストアを使用する K3s と、Longhorn などの分散ストレージを使用してください。
  * **Pod に非常に高速なストレージが必要な場合：** 永続ボリュームは、プライマリノードから NFS で提供されます。セカンダリノード上の Pod は、ネットワーク経由でそれらにアクセスします。I/O 負荷の高いデータベースには、Kubernetes の外部で動作するアプリケーションレベルのモジュール（たとえば [PostgreSQL](/ja/solutions/postgresql-high-availability-synchronous-replication-failover/) モジュールや [MySQL](/ja/solutions/mysql-high-availability-synchronous-replication-failover/) モジュール）を検討してください。
  * **2 つのサイトが遠く離れている場合：** 同期レプリケーションには低いレイテンシーが必要です。一般的にはラウンドトリップ時間が 5 ms 未満です。レイテンシーが高い場合は、非同期レプリケーションを使用してください。
  * **ボリュームが非常に大きい場合：** 障害後の再同期には、1 Gb/s ネットワークで 1 TB あたり約 3 時間、10 Gb/s で 1 TB あたり約 1 時間かかります。永続ボリュームは 1 つのボリュームファイルにまとめられているため、Pod 内のファイル数は影響しません。
  * **Linux ディストリビューションが Ubuntu 24.04 ではない場合：** `k3sconfig.sh` は Ubuntu 24.04 向けに書かれています。別のディストリビューションでは、スクリプト内のパッケージ名とパスを調整してください。

すべての制限事項については、[Kubernetes K3s クイックインストールガイド](/ja/quick-install/safekit-quick-installation-guide-with-kubernetes/#safekit-ha-limitations)を参照してください。

## FAQ：SafeKit は Kubernetes K3s の高可用性クラスターをどのように実装しますか？ {#safekit-mirror-k3s-cluster}

### 2 ノードの Kubernetes K3s クラスターで高可用性を実現するには？ {#how-do-i-implement-high-availability-for-a-2-node-kubernetes-k3s-cluster}

**SafeKit の k3s.safe mirror モジュール**を使用します。外部の NFS ストレージも、外部の構成データベースも、Kubernetes の専門知識もなしで、冗長環境を導入できます。

### エッジコンピューティングや IoT に K3s を使う理由は？ {#why-use-k3s-for-edge-and-iot-computing}

[K3s](<https://k3s.io/>) は、**IoT とエッジコンピューティング**で広く選ばれている Kubernetes エンジンです。リソースが限られた環境向けに設計された、軽量で認定済みのディストリビューションです。標準の Kubernetes より運用が簡単で、完全な互換性を保っています。

### k3s.safe mirror モジュールの主な機能は何ですか？ {#what-are-the-key-features-of-the-k3ssafe-mirror-module}

k3s.safe モジュールは、K3s 向けの完全な HA スタックを提供します。

  * **2 つのアクティブノード：** 2 つの K3s マスター/エージェントが同時に動作し、Pod をホストします。
  * **データベースのレプリケーション：** ノード間で MariaDB 構成データベースをリアルタイムでレプリケートします。
  * **永続ストレージ：** 組み込みの NFS 動的プロビジョナー（nfs-client）を通じて永続ボリュームをレプリケートします。
  * **ネットワークの継続性：** 仮想 IP アドレスにより、クライアントは透過的にアクセスできます。
  * **自動復旧：** 自動フェイルオーバーと自動フェイルバック。


### クォーラムのために 3 台目のノードは必要ですか？ {#k3s-no-third-node}

いいえ。K3s は組み込み etcd ではなく MariaDB をデータストアとして使用するため、3 ノードの etcd クォーラムは必要ありません。SafeKit は 2 つのノード間で MariaDB をレプリケートし、スプリットブレインチェッカーでネットワーク分離に対処します。ルーターなど、ネットワーク上の堅牢な要素に ping を送るスプリットブレインチェッカーを追加できます。

### 障害が発生したノードの Pod はどうなりますか？ {#k3s-pods-after-failover}

残りのノードの K3s サーバーは動作を続けます。フェイルオーバー後、そのデータストアと永続ボリュームはすでにこのノード上にあるためです。K3s サーバーは、障害が発生したノードの Pod を再スケジュールします。プライマリになると、モジュールはもう一方のノードをクラスターから削除します。これにより、Kubernetes はノードのタイムアウトを待つ必要がありません。

### アプリケーションではどのストレージクラスを使用する必要がありますか？ {#k3s-storage-class}

nfs-subdir-external-provisioner チャートが作成する `nfs-client` ストレージクラスです。別のストレージクラス（たとえば K3s の local-path プロビジョナー）で作成したボリュームは、1 つのノードのローカルディスク上にあり、レプリケートされません。

### Kubernetes を使わない、よりシンプルなソリューションはありますか？ {#k3s-simpler-without-kubernetes}

はい。Kubernetes API、Helm チャート、自動スケジューリングが不要な場合は、[Docker](/ja/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/) または [Podman](/ja/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/) と汎用の mirror.safe モジュールを使用して、コンテナを直接実行します。コンテナまたはコンテナグループごとに 1 つのモジュールをデプロイします。各モジュールは、独自の仮想 IP アドレスとレプリケートされるボリュームを持ちます。一部のコンテナをサーバー 1 で、ほかのコンテナをサーバー 2 で実行するため、両方のサーバーがアクティブになります（アクティブ/アクティブ）。各モジュールは、独立してもう一方のサーバーにフェイルオーバーします。管理すべき Kubernetes コントロールプレーン、データストア、NFS レイヤーはありません。その代わり、各コンテナを実行するサーバーはユーザーが選択します。自動スケジューリングや自動スケーリングはありません。

## 関連ページ {#related-pages}

  * [クイックインストールガイド：Kubernetes K3s (k3s.safe)](/ja/quick-install/safekit-quick-installation-guide-with-kubernetes/)
  * [Docker の高可用性](/ja/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Podman の高可用性](/ja/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [mirror クラスターのアーキテクチャ：リアルタイムレプリケーションとフェイルオーバー](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [KVM の高可用性](/ja/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [SafeKit のすべての高可用性ソリューション](/ja/solutions/)

{{%  insert-safekit-4-buttons-ja  %}}
