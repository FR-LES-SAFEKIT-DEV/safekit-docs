---
title: "SafeKit クラスターのアーキテクチャ"
canonical: "https://safekit.eviden.com/ja/architectures/"
aliases:
  - "/high-availability-architectures/"
  - "/products/high-availability-software-for-application-clustering/high-availability-architectures/"
description: "SafeKit のクラスターアーキテクチャ：リアルタイムレプリケーションの mirror クラスター、負荷分散の farm クラスター、アクティブ/アクティブ、N-1 冗長化。SAN 不要。"
category: "architectures"
lang: "ja"
topics: "SafeKit にはどのような高可用性アーキテクチャとソフトウェアクラスターがありますか？, SafeKit で高可用性クラスターを構築する方法"
hashpart: "what-are-the-different-high-availability-architectures-and-the-different-software-clusters-with-safekit, how-to-build-high-availability-clusters-with-safekit"
translation: "translate_md 2026-11-06.18 | glossaire 2026-11-06.13 | Translation LLM | 27 expressions"
image: "/images/en/safekit-high-availability-architectures.jpg"
display_image: "/images/en/safekit-high-availability-architectures.webp"
image_alt: "SafeKit の高可用性アーキテクチャ：ミラークラスター、ファームクラスター、アクティブ・アクティブクラスター、N-1 冗長構成"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "CollectionPage"
---

# SafeKit クラスターのアーキテクチャ {#safekit-cluster-architectures}

<div class="hero">

<div class="hero-copy">

SafeKit のクラスターアーキテクチャ：リアルタイムレプリケーションの mirror クラスター、負荷分散の farm クラスター、アクティブ/アクティブ、N-1 冗長化。SAN 不要。

</div>

![SafeKit の高可用性アーキテクチャ：ミラークラスター、ファームクラスター、アクティブ・アクティブクラスター、N-1 冗長構成](/images/en/safekit-high-availability-architectures.webp)

</div>

## SafeKit にはどのような高可用性アーキテクチャとソフトウェアクラスターがありますか？ {#what-are-the-different-high-availability-architectures-and-the-different-software-clusters-with-safekit}

### Mirror クラスター {#mirror-cluster}


![SafeKit mirror クラスター](/images/en/safekit-prim-second-300.png "w:300")


[詳細情報](</ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/>)

### <span class="notranslate farm-term" translate="no">Farm</span> クラスター {#farm-cluster}


![SafeKit farm クラスター](/images/en/safekit-up-up-up-300.png "w:300")


[詳細情報](</ja/architectures/network-load-balancing-cluster/>)

### <span class="notranslate farm-term" translate="no">Farm</span> ＋ mirror クラスター {#farmmirror-cluster}


![SafeKit farm + mirror クラスター](/images/en/safekit-farm-mirror-300-4.png "w:300")


[詳細情報](</ja/architectures/clustering-software-load-balancing-mirroring/>)

### アクティブ/アクティブクラスター {#activeactive-cluster}


![リアルタイムレプリケーション対応の SafeKit アクティブ・アクティブクラスター](/images/en/safekit-mirror-mirror-300-1.png "w:300")


[詳細情報](</ja/architectures/active-active-cluster-real-time-replication/>)

### N-1 クラスター {#n-1-cluster}


![SafeKit N-1 冗長化クラスター](/images/en/safekit-n-1-300-3.png "w:300")


[詳細情報](</ja/architectures/n-1-redundancy/>)

## SafeKit で高可用性クラスターを構築する方法 {#how-to-build-high-availability-clusters-with-safekit}

### アプリケーションモジュールを使用する {#use-high-availability-modules}

アプリケーションモジュールは、アプリケーション向けの SafeKit のカスタマイズです。モジュールには、リアルタイムデータレプリケーションとフェイルオーバーを備えた mirror モジュールと、ロードバランシングとフェイルオーバーを備えた <span class="notranslate farm-term" translate="no">farm</span> モジュールの 2 種類があります。

mirror モジュールを 2 台のサーバーにデプロイすると、mirror クラスターが作成されます。<span class="notranslate farm-term" translate="no">farm</span> モジュールを N 台のサーバーにデプロイすると、<span class="notranslate farm-term" translate="no">farm</span> クラスターが作成されます。

複数のアプリケーションモジュールを同じサーバーにデプロイできます。したがって、以前に提示されたもの（<span class="notranslate farm-term" translate="no">farm</span> + mirror、アクティブ/アクティブ、N-1）のような高度なクラスタリングアーキテクチャを実装できます。

### アプリケーションモジュールとは何ですか？ {#what-is-an-application-module}

実際には、アプリケーションモジュールは、以下を含む「.Safe」ファイル（zip 形式）です

1 - 以下の内容を含む設定ファイル userconfig.xml :

  * クラスターの仮想 IP アドレス
  * リアルタイムで複製するファイルディレクトリ（mirror モジュール用）
  * ネットワーク負荷分散基準（<span class="notranslate farm-term" translate="no">farm</span> モジュール用）
  * ソフトウェアおよびハードウェア障害検出器の構成


2 - アプリケーションの起動と停止を行うスクリプト。

### アプリケーションモジュールのプラグアンドプレイ展開 {#plug-and-play-deployment-of-high-availability-modules}

アプリケーションモジュールをアプリケーションで設定してテストすれば、導入に特別な IT スキルは必要ありません

  1. アプリケーションを 2 台の標準サーバー（物理または仮想）にインストールします
  2. 両方のサーバーに SafeKit ソフトウェアをインストールします
  3. 両方のサーバーにアプリケーションモジュールをインストールします。



{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}