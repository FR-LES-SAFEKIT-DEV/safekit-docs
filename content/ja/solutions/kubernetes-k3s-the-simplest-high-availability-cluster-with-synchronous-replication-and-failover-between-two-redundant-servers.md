---
title: "わずか 2 ノードで実現する Kubernetes K3s の高可用性"
canonical: "https://safekit.eviden.com/ja/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "SafeKit による 2 ノードの Kubernetes K3s 高可用性：同期レプリケーションと自動フェイルオーバー。外部ストレージも etcd クォーラムも不要です。"
category: "solutions"
lang: "ja"
topics: "シンプルな K3s 高可用性：MetalLB と Longhorn ではなく SafeKit を選ぶ理由, Kubernetes K3s で SafeKit mirror クラスターはどのように動作しますか？, SafeKit High Availability の制限事項, 比較：SafeKit と標準の K3s スタック（MetalLB と Longhorn）, ビデオガイド：SafeKit mirror HA クラスターの構成, FAQ：SafeKit は Kubernetes K3s の高可用性クラスターをどのように実装しますか？"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, safekit-ha-limitations, safekit-k3s-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-k3s-cluster"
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
schemaMentions: [{"name": "K3s", "maker": "Cloud Native Computing Foundation"}, {"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}]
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

### SafeKit mirror クラスターを構成するには？ {#safekit-mirror-cluster-configure}


![SafeKit Web コンソール：ハートビートネットワーク、仮想 IP、フォルダーのリアルタイムレプリケーションを備えた mirror クラスターの構成](/images/en/safekit-mirror-cluster-config.png "w:763")


**SafeKit Web コンソール**を使えば、重要なアプリケーションの高可用性を設定できます。わずかな手順で **SafeKit mirror クラスター**を構成できます。

  * **アプリケーションのフェイルオーバー（Macros タブ）：** 障害の後に自動的に再起動するアプリケーションのサービス。
  * **ハートビートネットワーク：** ノードが相互に監視し、フェイルオーバーを判断するために使用するネットワーク経路。
  * **仮想 IP：** フェイルオーバー後もクライアントが透過的に再接続できるようにする仮想 IP（VIP）。
  * **リアルタイムレプリケーション：** バイトレベルの同期レプリケーションでレプリケートする重要なフォルダー。
  * **チェッカー：** アプリケーションを監視し、プロセスに障害が発生した場合は自動復旧を開始します。


SafeKit クラスターには、スプリットブレインチェッカーが含まれています。3 台目の監視サーバーや追加のハートビートネットワークなしで、ネットワーク分離に対処します。詳しくは、[クラスターにおけるハートビート、フェイルオーバー、クォーラム](</ja/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)をご覧ください。

### SafeKit mirror クラスターを監視するには？ {#safekit-mirror-cluster-monitoring}


![SafeKit Web コンソール：PRIM と SECOND の状態と、有効なレプリケーションを表示した 2 ノード mirror クラスターのリアルタイム監視](/images/en/safekit-mirror-cluster-monitor.png "w:478")


**SafeKit コンソール**では、高可用性インフラストラクチャを 1 つの画面で確認できます。管理者は、クラスターの**状態**を確認し、データの同期をリアルタイムで追跡できます。

2 ノードの mirror クラスターでは、コンソールに各サーバーの役割が表示されます。

  * **PRIM（プライマリ）：** アクティブなノードです。アプリケーションを実行し、仮想 IP を保持します。ローカルディスクに書き込み、セカンダリノードへリアルタイムでレプリケートします。
  * **SECOND（セカンダリ）：** スタンバイのノードです。バイトレベルの同期更新を受信します。プライマリノードに障害が発生した場合は、すぐに引き継ぐことができます。
  * **ALONE 状態：** クラスターが 1 つのノードだけで動作していることを示します（メンテナンス中や障害後など）。冗長性は一時的に失われています。
  * **再同期の進行状況：** 障害が発生したノードが復帰すると、バックグラウンドでデータが再同期される間、その状態はオレンジ色になります。ダウンタイムはありません。


コンソールでは、計画メンテナンスのために**ワンクリックでプライマリの役割を切り替える**こともできます。その間もユーザーは作業を続けられます。


{{%  insert-safekit-usage-ja  %}}
 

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

## ビデオガイド：SafeKit mirror HA クラスターの構成 {#videoguide-safekit-mirror-cluster}

### SafeKit ビデオ：アプリケーションレベルのクラスタリング（8:48） {#demo-mirror-ha-cluster}

このビデオでは Microsoft SQL Server を例に SafeKit の高可用性を紹介していますが、SafeKit が K3s を保護するしくみの概要としても役立ちます。SafeKit は、どのデータベースや重要なアプリケーションでも同じように動作します。

### ビデオのハイライト {#video-highlights}

  1. 🎬 [SQL Server を実行する 2 つのノード](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=0s>) (0:32)
  2. 🎬 [クラスターと mirror.safe モジュールの構成](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=32s>) (3:58)
  3. 🎬 [SQL のレプリケーション、移行、クラッシュ時のフェイルオーバーの開始とテスト](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=270s>) (4:17)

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


### SafeKit はほかにどのようなアプリケーションや環境を保護できますか？ {#beyond-k3s-which-applications-and-environments-can-safekit-protect}

SafeKit は、**Windows と Linux** に対応した汎用の高可用性ソリューションです。多くの重要なワークロードに、**リアルタイムの同期レプリケーション**と自動フェイルオーバーを提供します。

  * **仮想環境と物理環境：** Hyper-V または KVM の仮想マシン全体。
  * **コンテナ：** Docker と Podman の環境。
  * **データとサービス：** ファイルディレクトリ、サービス、データベース。
  * **クラウドインフラストラクチャ：** クラウドアプリケーションの高可用性。


SafeKit は **<span class="notranslate farm-term" translate="no">Farm</span> クラスター**も提供します。**Web サーバー**などのステートレスなアプリケーション向けに、ネイティブの**ネットワーク負荷分散とフェイルオーバー**を実現します。

💡 [サポートされている HA ソリューションの一覧をご覧ください。](</ja/solutions/>)


{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}
