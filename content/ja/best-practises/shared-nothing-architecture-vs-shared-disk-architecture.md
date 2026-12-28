---
title: "シェアードナッシングと共有ディスクアーキテクチャの比較"
canonical: "https://safekit.eviden.com/ja/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/"
description: "シェアードナッシングと共有ディスクアーキテクチャによる高可用性：SafeKit サーバー間でデータを複製し、SAN コストを回避する方法。"
category: "best-practises"
lang: "ja"
topics: "高可用性クラスターにおけるシェアードナッシングアーキテクチャと共有ディスクアーキテクチャ, シェアードナッシングアーキテクチャと共有ディスクアーキテクチャ：長所と短所"
hashpart: "shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters, shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons"
translation: "translate_md 2026-11-20.7 | glossaire 2026-11-20.14 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.jpg"
display_image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp"
image_alt: "ローカルディスクをレプリケーションする共有なしアーキテクチャと、単一のディスクアレイを使う共有ディスクアーキテクチャの比較"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# シェアードナッシングと共有ディスクアーキテクチャの比較 {#shared-nothing-vs-shared-disk-architecture}

<div class="hero">

<div class="hero-copy">

高可用性のためのシェアードナッシングと共有ディスクアーキテクチャの比較：SafeKit がサーバー間でデータを複製し、SAN コストを避けてフェイルオーバーを簡素化する方法。

</div>

![ローカルディスクをレプリケーションする共有なしアーキテクチャと、単一のディスクアレイを使う共有ディスクアーキテクチャの比較](/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp)

</div>

![ローカルストレージを複製するSafeKitのシェアードナッシング構成と共有ディスククラスタの比較](/images/ja/shared-nothing-vs-shared-disk-architecture.svg "w:728")

## 高可用性クラスターにおけるシェアードナッシングアーキテクチャと共有ディスクアーキテクチャ {#shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters}

### 概要 {#overview}

この記事では高可用性クラスターの 2 つのアーキテクチャ、すなわちシェアードナッシングアーキテクチャと共有ディスクアーキテクチャを比較します。それぞれの長所と短所を説明し、ハードウェアの制約、アプリケーションデータの構成への影響、リカバリ時間、実装の簡素化について解説します。


以下の比較表は共有ディスクアーキテクチャと SafeKit の違いを詳しく説明しています。このソフトウェアクラスタリング製品はシェアードナッシングアーキテクチャを実装しています。

### 共有ディスクアーキテクチャは何ですか？ {#what-is-a-shared-disk-architecture}

共有ディスクアーキテクチャはディスクを共有する 2 台のサーバーをベースにしています。ハードウェアまたはソフトウェアに障害が発生した場合、アプリケーションは自動的にもう一方のサーバーで再起動します。Microsoft フェイルオーバークラスタリングは、共有ディスクアーキテクチャの一例です。詳細については、[フェイルオーバークラスタリングのハードウェア要件](<https://learn.microsoft.com/en-us/windows-server/failover-clustering/clustering-requirements>)を参照してください。

このアーキテクチャは、ハードウェア上の制約があります。具体的には、特定の外部共有ストレージ、サーバー内部の特定のカード、およびサーバーと共有ストレージ間の特定のスイッチです。

共有ディスクアーキテクチャはアプリケーションデータの構成に大きな影響を与えます。フェイルオーバー後にアプリケーションを再起動できるように、すべてのアプリケーションデータを共有ディスク上に配置する必要があります。

さらに、フェイルオーバー時には、共有ディスク上でファイルシステムのリカバリ手順を実行する必要があります。これにより、目標復旧時間 (RTO) が長くなります。

最後に、このソリューションは設定が容易ではありません。特定のハードウェアを設定するには、ハードウェアのスキルが必要です。アプリケーションデータを共有ディスクに配置するには、アプリケーションのスキルも必要です。

### シェアードナッシングアーキテクチャとは何ですか？ {#what-is-a-shared-nothing-architecture-}

シェアードナッシングアーキテクチャはリアルタイムでデータを複製する 2 台のサーバーを基盤としています。ハードウェアまたはソフトウェアに障害が発生した場合、アプリケーションは自動的にもう一方のサーバーで再起動します。SafeKit はシェアードナッシングアーキテクチャの例です。

データレプリケーションには、バイトレベルのファイルレプリケーションとブロックレベルのディスクレプリケーションの 2 種類があります。詳細については、[バイトレベルのファイルレプリケーションとブロックレベルのディスクレプリケーション](</ja/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>)を参照してください。この記事では、ブロックレベルのディスクレプリケーションよりも多くの利点があるため、バイトレベルのファイルレプリケーションについて説明します。

シェアードナッシングアーキテクチャには、ハードウェアの制約がありません。サーバーは物理的または仮想的にすることができ、あらゆる種類のディスク構成にすることができます。リアルタイムのファイルレプリケーションは、サーバー間の標準ネットワーク上で実行されます。[同期レプリケーション](</ja/best-practises/synchronous-replication-vs-asynchronous-replication/>)により、データ損失はゼロになります。

このアーキテクチャはアプリケーションデータの構成に影響を与えません。たとえば、アプリケーションデータがシステムディスク上にある場合でも、リアルタイムのファイルレプリケーションは機能します。

フェイルオーバーが発生した場合、目標復旧時間 (RTO) はアプリケーションの再起動時間に短縮されます。アプリケーションは、セカンダリサーバーの複製ファイル上で再起動します。

最後に、このソリューションは非常に簡単に設定できます。レプリケートするディレクトリのパスを設定するだけです。

## シェアードナッシングアーキテクチャと共有ディスクアーキテクチャ：長所と短所 {#shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons}


{{%  insert-safekit-shared-nothing-vs-shared-disk-table-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}