---
title: "HA クラスターとフォールトトレラントシステムの比較"
canonical: "https://safekit.eviden.com/ja/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "HA クラスターとフォールトトレラントシステム：SafeKit を Stratus ftServer、VMware vSphere FT とコスト、復旧、ソフトウェア障害で比較。"
category: "best-practises"
lang: "ja"
topics: "高可用性とフォールトトレランスの違いは何ですか？, 高可用性とフォールトトレランスの長所と短所, FAQ：HA クラスターとフォールトトレラントシステム"
hashpart: "what-is-the-difference-between-high-availability-and-fault-tolerance, pros-and-cons-of-high-availability-and-fault-tolerance, faq-ha-cluster-vs-fault-tolerant-server"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.25 | Translation LLM | 52 expressions"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "2 台のサーバー間でフェイルオーバーする高可用性クラスターと、同期動作する耐障害システムの比較"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "ソフトウェア HA クラスターは、Stratus ftServer や VMware vSphere Fault Tolerance の代わりになりますか？", "answer": "**主なリスクによって異なります**。Stratus ftServer などのフォールトトレラントサーバーや、仮想マシン向けの VMware vSphere Fault Tolerance は、アプリケーションを再起動せずにハードウェアやホストの障害を隠すように設計されています（RTO = 0）。Stratus ztC Edge と everRun では、仮想マシンごとに、もう一方のノードで再起動する高可用性モードと、中断のないフォールトトレラントモードを選択できます。SafeKit などのソフトウェア HA クラスターは、約 1 分で 2 台目の標準サーバー上でアプリケーションを再起動し、同期レプリケーションによりデータ損失はありません。ソフトウェア障害にも対応し、サーバーを 1 台ずつ更新できます。"}]
schemaMentions: [{"name": "Stratus ftServer", "maker": "Stratus Technologies", "type": "Product"}, {"name": "VMware vSphere Fault Tolerance", "maker": "Broadcom"}, {"name": "Stratus ztC Edge", "maker": "Penguin Solutions", "type": "Product"}, {"name": "Stratus everRun", "maker": "Penguin Solutions", "type": "Product"}]
---

# HA クラスターとフォールトトレラントシステムの比較 {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

HA クラスターとフォールトトレラントシステムの比較：コスト、復旧、ソフトウェア障害への保護を比べ、標準サーバーで動作する SafeKit の仕組みを紹介します。

</div>

![2 台のサーバー間でフェイルオーバーする高可用性クラスターと、同期動作する耐障害システムの比較](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

![SafeKit高可用性クラスターとフォールトトレラントシステムの比較：アプリケーションの再起動とハードウェア障害時の無停止切り替え](/images/ja/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

## 高可用性とフォールトトレランスの違いは何ですか？ {#what-is-the-difference-between-high-availability-and-fault-tolerance}

### 概要 {#overview}

この記事では、ハードウェアの制約、ソフトウェアの障害、RTO、RPO に着目し、高可用性クラスターとフォールトトレラントシステムそれぞれの長所と短所を検討します。

以下の比較表では、フォールトトレラントシステムと SafeKit 高可用性ソフトウェアの違いについて詳しく説明します。

フォールトトレラントシステムの例として、Stratus ftServer などのフォールトトレラントサーバーがあります。エッジや産業サイト向けの 2 ノードプラットフォームである Stratus ztC Edge と、標準 x86 サーバー向けのソフトウェア版である Stratus everRun は、仮想マシンを高可用性モード (VM がもう一方のノードで再起動) またはフォールトトレラントモード (VM が中断なくもう一方のノードで継続) で保護します。これらのサーバーは、冗長化されたハードウェアコンポーネントを 1 つのシステム内でロックステップ動作させます。VMware vSphere Fault Tolerance は同じ原理を仮想マシンに適用し、別のホスト上で実行されるセカンダリ VM をプライマリ VM と継続的に同期させます。SafeKit は、2 台の標準サーバー上で動作するソフトウェア高可用性クラスターです。

### 高可用性とは？ {#what-is-high-availability}

高可用性クラスターは 2 台のサーバーをベースにしています。ハードウェアまたはソフトウェアの障害が発生した場合、重要なアプリケーションが再起動されます。クラスターには、ハードウェアクラスターとソフトウェアクラスターの 2 種類があります。

ハードウェアクラスターは共有ディスクを基盤としているため、サーバーと共有ディスクアレイとの接続との間に依存関係が生じます。

SafeKit のようなソフトウェアクラスターは、リアルタイムデータレプリケーションに基づいており、ハードウェアに依存しません。物理サーバー、仮想サーバー、またはクラウドに展開できます。

### フォールトトレランスとは何ですか？ {#what-is-fault-tolerance}

フォールトトレラントシステムは、特殊なハードウェアまたは特殊なハイパーバイザーのいずれかに依存して、ハードウェアの障害を検出し、アプリケーションを再起動することなく、即座に冗長なハードウェアコンポーネントに切り替えます。

フォールトトレラントシステムはハードウェアの障害のみに対処し、システムのダウンタイムの最も一般的な原因であるソフトウェアの障害には対処しません。

## 高可用性とフォールトトレランスの長所と短所 {#pros-and-cons-of-high-availability-and-fault-tolerance}

重要なアプリケーションを障害から保護するには、主に**ソフトウェアクラスタリング**と**フォールトトレラントシステム**の 2 つのアプローチがあります。それぞれのアプローチは、コスト、柔軟性、復旧時間、ハードウェア要件の点で異なるトレードオフを提供します。これらの違いを理解することで、特定のニーズに合った適切なソリューションを選択できます。

**ソフトウェアクラスタリングとフォールトトレラントシステムの比較**

基準 | ソフトウェア高可用性クラスター | フォールトトレラントシステム  
---|---|---  
製品 | [Windows および Linux 上の SafeKit](</ja/>) | フォールトトレラント製品  
ハードウェア/ハイパーバイザー | 専用サーバーも専用ハイパーバイザーも不要です。サーバーおよび PC 用の Windows カーネルに組み込まれている、Windows の標準かつ無料のハイパーバイザーである Hyper-V で動作します。メインラインの Linux カーネルに統合されている、標準かつ無料のハイパーバイザーである KVM（Kernel-based Virtual Machine）で動作します。各[サーバーは、複数のアプリケーションにおいて、互いのフェイルオーバーサーバーとして機能できます](</ja/architectures/active-active-cluster-real-time-replication/>)。 | 専用ハードウェアまたは専用ハイパーバイザー。セカンダリサーバーは、命令レベルで同期された同じアプリケーションの実行専用です。  
ソフトウェアの不具合 | サポート対象：アプリケーションは、別のサーバーの別の OS 環境で再起動されます。 | 非サポート：同じソフトウェア例外が両方のサーバーで同時に、同じ OS 上で発生する場合。  
アプリケーションと OS の円滑なアップグレード/修正 | はい。アプリケーションと OS のアップグレード/修正は、サーバーごとにスムーズに実行可能です。N 版と N+1 版は共存できます。 | いいえ。両方のサーバーで同じアプリケーションと OS イメージを使用しています。  
RTO/RPO | SafeKit を使用すると、復旧時間は約 1 分です。これは、障害を検出し、アプリケーションを再起動するのにかかる時間です。[RTO](</ja/best-practises/what-is-rpo-and-rto-with-examples/>)を参照してください。SafeKit は、レプリケーションが同期であるため、データ損失はありません。[RPO](</ja/best-practises/what-is-rpo-and-rto-with-examples/>)を参照してください。 | フォールトトレラントシステムの復旧時間（RTO）はゼロです。障害が発生した場合、アプリケーションは再起動されず、セカンダリサーバーで実行を継続します。データ損失（RPO）もゼロです。  
柔軟性 | 標準的な Windows および Linux OS を搭載したあらゆる種類のサーバーで実行可能 | 特定のハードウェアまたは特定のハイパーバイザーによって異なります  
適した用途 | [アプリケーションにシンプルな高可用性オプションを追加したいソフトウェアベンダー](</ja/use-cases/application-clustering-software/>) | ハードウェア障害が主な懸念事項となる環境  
  
**要約すると**、SafeKit によるソフトウェアの高可用性は、標準ハードウェア上で動作し、ローリングアップグレードをサポートする費用対効果の高い柔軟なソリューションであり、ダウンタイムはほぼゼロ（RTO 約 1 分）、データ損失もゼロです。フォールトトレラントシステムはインスタントフェイルオーバー（RTO = 0）を提供しますが、専用のハードウェアが必要であり、独立したソフトウェアアップデートに対する柔軟性に欠けます。

## FAQ：HA クラスターとフォールトトレラントシステム {#faq-ha-cluster-vs-fault-tolerant-server}

### ソフトウェア HA クラスターは、Stratus ftServer や VMware vSphere Fault Tolerance の代わりになりますか？ {#can-a-software-ha-cluster-replace-a-fault-tolerant-server}

**主なリスクによって異なります**。Stratus ftServer などのフォールトトレラントサーバーや、仮想マシン向けの VMware vSphere Fault Tolerance は、アプリケーションを再起動せずにハードウェアやホストの障害を隠すように設計されています（RTO = 0）。Stratus ztC Edge と everRun では、仮想マシンごとに、もう一方のノードで再起動する高可用性モードと、中断のないフォールトトレラントモードを選択できます。SafeKit などのソフトウェア HA クラスターは、約 1 分で 2 台目の標準サーバー上でアプリケーションを再起動し、同期レプリケーションによりデータ損失はありません。ソフトウェア障害にも対応し、サーバーを 1 台ずつ更新できます。

Stratus、ftServer、ztC Edge および everRun は、それぞれの所有者の商標です。VMware および vSphere は Broadcom Inc. の商標です。


{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}