---
title: "SafeKit と Stratus：HA クラスターかフォールトトレラントサーバーか"
canonical: "https://safekit.eviden.com/ja/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "SafeKit と Stratus ftServer、everRun、ztC の比較：HA クラスターかフォールトトレランスか。RTO、ソフトウェア障害、アップグレード、サイト、コストを比較。"
category: "best-practises"
lang: "ja"
topics: "クイックアンサー：SafeKit vs. Stratus、目次、高可用性とフォールトトレランスの違いは何ですか？、Stratus フォールトトレラント製品ライン、長所と短所：SafeKit，Stratus，VMware FT 比較、Stratus と SafeKit 使い分け、よくある質問：SafeKit と Stratus，およびフォールトトレランス、出典"
hashpart: "quick-answer-safekit-vs-stratus, table-of-contents, what-is-the-difference-between-high-availability-and-fault-tolerance, stratus-product-line, pros-and-cons-of-high-availability-and-fault-tolerance, when-to-choose-stratus-or-safekit, faq-safekit-vs-stratus, sources"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "High availability cluster with failover between two servers versus a fault tolerant system running in lockstep"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Is SafeKit an alternative to Stratus everRun?", "answer": "**Yes, for applications that can restart.** Both run on two standard servers. everRun protects whole virtual machines on its own KVM-based host, with an HA level and a fault-tolerant (FT) level. SafeKit runs on your existing Windows or Linux servers, VMs or cloud instances and protects either the application or the VM, with real-time replication and automatic failover in about one minute."}, {"question": "Does fault tolerance protect against software failures?", "answer": "**Not against failures inside the protected system.** A fault-tolerant server or VM runs the operating system and the application as a single image. It masks hardware failures, but a crash or hang of the application or of the guest operating system occurs in that single image. SafeKit detects application failures with checkers and restarts the application, locally or on the other server, in a separate operating system."}, {"question": "What is the recovery time of SafeKit compared with Stratus?", "answer": "On a hardware failure, a fault-tolerant system has a recovery time (RTO) of zero: the application keeps running. SafeKit restarts the application on the other server in about one minute. Both lose no committed data (RPO = 0): SafeKit uses synchronous replication."}, {"question": "Can Stratus or SafeKit run across two sites?", "answer": "**Yes, both, within metro distances.** Stratus documents everRun SplitSite with a mandatory quorum service and a maximum round-trip latency of 10 ms for HA VMs and 2 ms for FT VMs. SafeKit runs its two nodes in two computer rooms or two sites on a low-latency LAN or stretched VLAN. Stratus ftServer and ztC Endurance are single systems located in one place."}, {"question": "Does SafeKit require specific hardware?", "answer": "**No.** SafeKit is software installed on standard physical servers, virtual machines or cloud instances running Windows or Linux, with no shared storage and no dedicated hypervisor."}]
translation: "translate_md 2026-12-28.8 | glossary 2026-12-28.2 | Translation LLM | 52 expressions"
---

# SafeKit と Stratus の比較：HA クラスターとフォールトトレラントサーバーのどちらが良いか？ {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

SafeKit と Stratus ftServer、everRun、ztC の比較：HA クラスターとフォールトトレランスのどちらが良いか？RTO は、ソフトウェアの障害、アップグレード、サイト、コストを比較します。

</div>

![2 台のサーバー間でフェイルオーバーを行う高可用性クラスターと、ロックステップで動作するフォールトトレラントシステム](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

## クイックアンサー：SafeKit vs. Stratus {#quick-answer-safekit-vs-stratus}

**Stratus** は、フォールトトレラントプラットフォーム（ztC Endurance、ftServer、ztC Edge）とフォールトトレラントソフトウェア（everRun）を販売しています。これらは、サーバーまたは仮想マシンを、**再起動なしで（RTO = 0）** ハードウェア障害から稼働させ続けます。

**SafeKit** は、Windows および Linux 向けの高可用性ソフトウェアです。2 台の標準サーバー間でデータを同期的に複製し、**約 1 分でアプリケーションをもう一方のサーバーで再起動します**。データ損失はありません（RPO = 0）。

一切の割り込みが許容されず、主なリスクがハードウェアである場合は、フォールトトレラントシステムを選択してください。**アプリケーションやオペレーティングシステムの障害**、**サーバーごとのアップグレード**、**2 つのコンピュータールームまたはサイト**、**標準ハードウェア、VM、またはクラウド**に対する保護も必要な場合は、SafeKit を選択してください。

{{%  insert-safekit-4-buttons-ja  %}}

## 目次 {#table-of-contents}

  * [高可用性とフォールトトレランスの違いは何ですか？](#what-is-the-difference-between-high-availability-and-fault-tolerance)
  * [Stratus フォールトトレラント製品ライン](#stratus-product-line)
  * [長所と短所：SafeKit、Stratus、VMware FT 比較](#pros-and-cons-of-high-availability-and-fault-tolerance)
  * [Stratus と SafeKit 使い分け](#when-to-choose-stratus-or-safekit)
  * [よくある質問：SafeKit と Stratus、およびフォールトトレランス](#faq-safekit-vs-stratus)
  * [出典](#sources)
  * [🔍 SafeKit を探索する](#hub)

## 高可用性とフォールトトレランスの違いは何ですか？ {#what-is-the-difference-between-high-availability-and-fault-tolerance}

![SafeKit 高可用性クラスターとフォールトトレントシステムとの比較：アプリケーションの再起動と中断のないハードウェアフェイルオーバー](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

### 高可用性とは？ {#what-is-high-availability}

**高可用性 (HA) クラスターは** 2 台のサーバを使用します。ハードウェアまたはソフトウェアの障害が発生すると、重要なアプリケーションは別のサーバで**再起動されます**。短い中断とは、障害を検出し、アプリケーションを再起動するのに必要な時間です。

HA クラスターには 2 つのタイプがあります：

  * **ハードウェアクラスターは**共有ディスクに依存しており、サーバーと共有ディスクアレイとの間に依存関係が生じます。
  * SafeKit はなどの**ソフトウェアクラスターは** **リアルタイムのデータレプリケーション**に依存しており、ハードウェアに依存しません。物理サーバー、仮想マシン、またはクラウドで実行されます。

### フォールトトレランスとは何ですか？ {#what-is-fault-tolerance}

**フォールトトレラント（FT）システムは**、ハードウェアまたは仮想マシンを複製し、両方のコピーを同期させます。コンポーネントに障害が発生した場合、冗長コピーはオペレーティングシステムまたはアプリケーション**を再起動することなく**継続します。

フォールトトレランスは、以下の 3 つの方法で実装されます：

  * **フォールトトレラントハードウェア**：単一のサーバーとして提示される冗長コンポーネント（Stratus ztC Endurance、Stratus ftServer）。
  * **2 台のサーバー上のフォールトトレランスソフトウェア**：専用の仮想化レイヤーが、2 台の物理マシン間で VM を同期させます（Stratus everRun FT レベル）。
  * **ハイパーバイザー機能**：VM のセカンダリコピーが別のホスト上のプライマリ VM に追従します（VMware vSphere Fault Tolerance）。

3 つのケースすべてにおいて、オペレーティングシステムとアプリケーションは**単一のイメージ**として実行されます。フォールトトレランスはハードウェアの障害をマスクしますが、アプリケーションまたはゲストオペレーティングシステムのクラッシュまたはハングは、その単一のイメージ内で発生し、マスクされません。

## Stratus フォールトトレラント製品ライン {#stratus-product-line}

Stratus 製品は現在、Penguin Solutions 社が販売しています。ベンダーが説明する現在のラインナップは以下の通りです：

製品 | 種類 | 主な特徴（ベンダーのドキュメント）  
---|---|---  
**Stratus ztC Endurance** | フォールトトレラントハードウェア | 冗長化されたホットスワップ可能な 4 組のモジュール（コンピューティング、ストレージ、I/O、電源）が単一のシステムとして機能します。Windows Server（オプションの Hyper-V 対応）、Red Hat Enterprise Linux、Oracle Linux、VMware vSphere をサポートします。認定部品、有効なサポート契約、推奨されるアップデートを条件に、99.99999% の可用性を謳っています。  
**Stratus ftServer** | フォールトトレラントハードウェア | 単一障害点のないハードウェアベースのフォールトトレランスで、99.999% 以上の可用性を実現します。  
**Stratus everRun** | 標準サーバー 2 台にソフトウェアをインストール | 2 台の物理マシンにインストールされた KVM ベースのホスト上の仮想マシンを保護します。VM ごとに 2 つのレベルがあります。**HA**（数分間の中断を許容するアプリケーションの場合、一部の障害で自動 VM 再起動が必要）、**FT**（ハードウェア障害時にダウンタイムなし）。2 サイト用の SplitSite オプション。  
**Stratus ztC Edge** | エッジプラットフォーム | OT サイト向けに仮想化と自動保護機能を内蔵した堅牢なエッジコンピューティングプラットフォーム。  
  
SafeKit に最も近い製品は **everRun** です。どちらも 2 台の標準的なサーバーを使用します。違いは保護レベルです。everRun 独自の仮想化ホスト上の**仮想マシン**を保護しますが、SafeKit 既存の Windows または Linux サーバー、VM、またはクラウドインスタンス上の**アプリケーションまたは VM** を保護します。

## 長所と短所：SafeKit、Stratus、VMware FT 比較 {#pros-and-cons-of-high-availability-and-fault-tolerance}

**SafeKit は Stratus フォールトトレラント製品、VMware vSphere Fault Tolerance の比較**

基準 | SafeKit（ソフトウェア HA クラスター） | Stratus ztC Endurance/ftServer | Stratus everRun | VMware vSphere FT  
---|---|---|---|---  
ハードウェア | 標準的な物理サーバー、VM、またはクラウドインスタンス | Stratus フォールトトレラントハードウェア | everRun ホストを搭載した 2 台の標準 x86 サーバー | vMotion 互換 CPU と 10Gbit のロギングネットワークを搭載した ESXi ホスト  
オペレーティングシステム | Windows と Linux | Windows Server、RHEL、Oracle Linux、VMware vSphere | everRun KVM ベースのホスト上のゲスト VM | vSphere 上のゲスト VM  
保護対象 | アプリケーション（または Hyper-V または KVM を使用した完全な VM） | サーバー全体 | VM 全体 | VM 全体  
ハードウェアの故障 | アプリケーションが別のサーバーで再起動されました | 中断なし | FT レベル：中断なし。HA レベル：一部の障害で VM の再起動が必要 | 中断なし  
アプリケーションまたは OS の障害 | チェッカーによって検出されました。アプリケーションは、ローカルまたは別のサーバーの別の OS で再起動されました | ハードウェアの障害をカバーします。単一システムイメージでアプリケーションまたは OS のクラッシュが発生し、再起動が必要な場合 | FT レベルはハードウェア障害をカバーします。アプリケーションまたはゲスト OS のクラッシュが単一の VM イメージで発生し、再起動が必要な場合です | ホスト障害をカバーします。単一の VM イメージでアプリケーションまたはゲスト OS のクラッシュが発生し、再起動が必要な場合  
復旧時間 (RTO) | 約 1 分 | ハードウェア障害の場合は 0 | 0 (FT) または VM の再起動 (HA) | ホスト障害時の動作：0  
データ損失 (RPO) | 0 (同期レプリケーション) | 0 | 0 | 0  
OS とアプリケーションのアップグレード | サーバーごとに、バージョン N と N+1 を共存させることができます | 単一イメージ：再起動が必要なアップデートによりアプリケーションが中断されます | 単一 VM イメージ | 単一 VM イメージ  
2 部屋または 2 サイト | はい、低遅延の LAN またはストレッチ VLAN で可能です | シングルシャーシ：1 つのシステム、1 か所に冗長コンポーネントを配置 | はい、SplitSite の場合：クォーラムが必要、RTT ≤10 ミリ秒（HA VM）、RTT ≤2 ミリ秒（FT VM） | vSphere 8 の Metro Cluster Fault Tolerance オプション (ベンダーのドキュメントを参照)  
サイズ制限 | 数 TB、mirror モジュールあたり約 100 万件未満のレプリケートファイル。クラスターあたり最大 32 個の mirror モジュール | プラットフォームごとのモデル | everRun システムあたり | FT VM あたり最大 2 vCPU（vSphere Standard/Enterprise）、最大 8（Enterprise Plus、VVF）  
コストモデル | 既存のサーバーに適用される、サーバーごとの永続的なソフトウェアライセンス | 専用ハードウェアおよびサポート契約 | ソフトウェアライセンスおよび 2 台のサーバーに対するサポート | vSphere エディションに含まれています。vSphere ライセンスが必要です  
  
**要約すると**、フォールトトレラントシステムは、**ハードウェア障害が発生しても中断を一切**発生させません。SafeKit は **1 分での再起動を**可能にするだけでなく、**ソフトウェア障害**、**ローリングアップグレード**、**2 サイト**にも対応しており、**共有ストレージなし**の**標準サーバー**で利用できます。

## Stratus と SafeKit 使い分け {#when-to-choose-stratus-or-safekit}

### フォールトトレラントシステムがより良い選択肢となる場合 {#when-to-choose-fault-tolerance}

  * **中断は許容されません**。1 分たりとも許容されません。例えば、再起動時に状態や接続を失うプロセスなどです。
  * アプリケーション**をクリーンに再起動できない**か、自動再起動用のスクリプトを作成できません。
  * 遠隔地や工業施設に設置するなら、現地スタッフが保守できるホットスワップ対応の部品を搭載した**ボックスが 1 つ**あれば十分です。
  * 主なリスクは**ハードウェアの故障**であり、ソフトウェアは安定しています。

### SafeKit が最適な選択肢となる場合 {#when-to-choose-safekit}

  * アプリケーションは**数秒から数分で再起動し**、約 1 分間の RTO は許容範囲内です。
  * ダウンタイムの最も一般的な原因である、**アプリケーションやオペレーティングシステムの障害**から保護する必要があります。
  * システム全体の計画停止なしに、**サーバーごとにパッチ適用とアップグレードを**行いたい。
  * 2 つのノードは、**2 つのコンピュータールームまたは 2 つのサイト**に配置する必要があります。
  * 専用のハードウェアや専用のハイパーバイザーを使用せずに、**標準的なサーバー、VM、またはクラウドインスタンス**（Windows または Linux を使用したい場合。
  * あなたは[、アプリケーションにシンプルな高可用性オプション](</ja/use-cases/application-clustering-software/>)を追加したい**ソフトウェアベンダー**です。

リカバリ目標の詳細については、[RPO と RTO](</ja/best-practises/what-is-rpo-and-rto-with-examples/>)、[VM HA アプリケーション HA](</ja/best-practises/vm-ha-vs-application-ha/>)、[エッジの高可用性](</ja/use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/>)を参照してください。

## よくある質問：SafeKit と Stratus、およびフォールトトレランス {#faq-safekit-vs-stratus}

### SafeKit Stratus everRun の代替製品ですか？ {#is-safekit-an-alternative-to-stratus-everrun}

**はい、再起動可能なアプリケーションの場合です**。どちらも 2 台の標準的なサーバーで動作します。everRun、独自の KVM ベースのホスト上で、HA レベルとフォールトトレラント（FT）レベルで仮想マシン全体を保護します。SafeKit は、既存の Windows または Linux サーバー、VM、またはクラウドインスタンス上で動作し、アプリケーションまたは VM を保護します。リアルタイムレプリケーションと自動フェイルオーバーにより、約 1 分で復旧します。

### フォールトトレランスはソフトウェアの障害から保護しますか？ {#does-fault-tolerance-protect-against-software-failures}

**保護されたシステム内部の障害には対応していません**。フォールトトレラントサーバーまたは VM は、オペレーティングシステムとアプリケーションを単一のイメージとして実行します。ハードウェアの障害はマスクされますが、アプリケーションまたはゲストオペレーティングシステムのクラッシュやハングは、その単一のイメージ内で発生します。SafeKit は、チェッカーでアプリケーションの障害を検出し、ローカルまたは別のサーバーの個別のオペレーティングシステムでアプリケーションを再起動します。

### SafeKit の復旧時間は、Stratus と比較してどのくらいですか？ {#recovery-time-safekit-vs-stratus}

ハードウェア障害が発生した場合、フォールトトレラントシステムはリカバリ時間（RTO）がゼロで、アプリケーションは稼働し続けます。SafeKit は、約 1 分でアプリケーションをもう一方のサーバーで再起動します。どちらもコミットされたデータは失われません (RPO = 0): SafeKit 同期レプリケーションを使用します。

### Stratus または SafeKit 2 つのサイトにまたがって実行できますか？ {#two-sites-stratus-safekit}

**はい、どちらも地下鉄の範囲内です**。Stratus、HA VM で最大 10 ミリ秒、FT VM で最大 2 ミリ秒の往復遅延時間と、必須のクォーラムサービスを備えた everRun SplitSite 文書化しています。SafeKit は、2 つのノードを 2 つのコンピュータールームまたは 2 つのサイトで、低遅延の LAN またはストレッチ VLAN 上で実行します。Stratus ftServer と ztC Endurance は、1 か所に設置される単一システムです。

### SafeKit は特定のハードウェアを必要としますか？ {#does-safekit-require-specific-hardware}

**いいえ**。SafeKit は、Windows または Linux を実行する標準的な物理サーバー、仮想マシン、またはクラウドインスタンスにインストールされるソフトウェアで、共有ストレージや専用のハイパーバイザーは必要ありません。

## 出典 {#sources}

サードパーティ製品に関する情報は、ベンダーの公開ドキュメント（2026 年 12 月 28 日確認）に基づいています：

  * Penguin Solutions：[フォールトトレラントコンピューティングプラットフォーム（Stratus）](https://www.penguinsolutions.com/en-us/solutions/fault-tolerant-computing-platforms)
  * Penguin Solutions：[Stratus ztC Endurance](https://www.penguinsolutions.com/en-us/products/stratus-ztc-endurance)
  * Stratus everRun ドキュメント：[動作モード](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/N_ModesOfOp.htm)、[高可用性動作](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/O_HA_Ops.htm)、[SplitSite 構成の作成](https://everrundoc.stratus.com/7.9.4.1/en-us/Content/Help/P02_Support/C03_SysRef/S05_ALSRConfig/N_ALSR.htm)
  * Broadcom: [vSphere Fault Tolerance の要件、制限事項、およびライセンス](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-availability/providing-fault-tolerance-for-virtual-machines/fault-tolerance-requirements-limits-and-licensing.html)

Stratus、ftServer、everRun、SplitSite、ztC は、Penguin Solutions の商標です。VMware および vSphere、Broadcom の商標です。その他のすべての商標は、それぞれの所有者に帰属します。


{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}
