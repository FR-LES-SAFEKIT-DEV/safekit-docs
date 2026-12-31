---
title: "N-1 冗長構成：N 台のサーバーに 1 台のバックアップ"
canonical: "https://safekit.eviden.com/ja/architectures/n-1-redundancy/"
aliases:
  - "/n-1-redundancy/"
  - "/products/high-availability-software-for-application-clustering/n-1-redundancy/"
description: "SafeKit の N-1 冗長化：N+1 台のサーバー上の N 個のアプリケーションが 1 台のバックアップサーバーを共有。リアルタイムレプリケーションと自動フェイルオーバー、SAN 不要。"
category: "architectures"
lang: "ja"
topics: "N 台のサーバーから 1 台へのデータレプリケーションとアプリケーションフェイルオーバーによる高可用性"
hashpart: "high-availability-with-data-replication-and-application-failover-from-n-servers-to-1"
translation: "translate_md 2026-11-22.1 | glossaire 2026-11-22.2 | Translation LLM | 52 expressions"
image: "/images/en/safekit-n-1-redundancy.jpg"
display_image: "/images/en/safekit-n-1-redundancy.webp"
image_alt: "SafeKit の N-1 冗長構成：3 台のプライマリーサーバーがそれぞれのアプリケーションを 1 台のバックアップサーバーにレプリケーション"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# N-1 冗長構成：N 台のサーバーに 1 台のバックアップ {#n-1-redundancy-one-backup-for-n-servers}

<div class="hero">

<div class="hero-copy">

SafeKit の N-1 冗長化：N+1 台のサーバー上の N 個のアプリケーションが 1 台のバックアップサーバーを共有。リアルタイムレプリケーションと自動フェイルオーバー、SAN 不要。

</div>

![SafeKit の N-1 冗長構成：3 台のプライマリーサーバーがそれぞれのアプリケーションを 1 台のバックアップサーバーにレプリケーション](/images/en/safekit-n-1-redundancy.webp)

</div>

## N 台のサーバーから 1 台へのデータレプリケーションとアプリケーションフェイルオーバーによる高可用性 {#high-availability-with-data-replication-and-application-failover-from-n-servers-to-1}

### N-1 冗長化 {#n-1-redundancy}


![SafeKit による N-1 冗長化クラスター](/images/en/safekit-n-1-300-3.png "w:300")


### N-1 冗長化の仕組みとは？ {#how-the-n-1-redundancy-works}

SafeKit は、シンプルな N-1 冗長クラスターを提供します。N 個のアプリケーションが N 個のプライマリサーバーで実行され、障害発生時には単一のバックアップサーバーが引き継ぎます。SafeKit N-1 冗長クラスターでは、各アプリケーションはそれぞれ複製されたディレクトリ上で動作します。

[アクティブ/アクティブクラスター](</ja/architectures/active-active-cluster-real-time-replication/>)とは異なり、プライマリサーバーの 1 つに障害が発生した場合でも、バックアップサーバーが 2 倍のワークロードを処理する必要はありません。

これは、N-1 冗長クラスターで一度に 1 つのプライマリサーバーのみが障害を起こすことを前提としています。このソリューションは、複数のプライマリサーバーの障害を同時に処理することもできます。この場合、単一のバックアップサーバーが、障害を起こしたすべてのサーバーの結合されたワークロードを実行します。

### N-1 冗長化の導入方法 {#how-to-implement-n-1-redundancy}

SafeKit N-1 冗長クラスターを構成するには、N+1 台のサーバーに N 個の mirror モジュールをデプロイするだけです。

備考：

  * アプリケーションのフェイルオーバーのため、すべてのアプリケーション (Appli1、Appli2、Appli3) をバックアップサーバーにインストールする必要があります。
  * 各 mirror モジュールは、独自の仮想 IP アドレス、独自のレプリケートされたファイルディレクトリ、および独自のリカバリスクリプトを備えています。



### N-1 冗長化が仮想マシンとコンテナーに特に適しているのはなぜですか？ {#why-n-1-redundancy-suits-virtual-machines-and-containers}

N-1 冗長化は、Hyper-V や KVM の仮想マシン、または Docker や Podman のコンテナーで動作するアプリケーションに特に適しています。フェイルオーバー後は、異なるプライマリーサーバーのアプリケーションが同じバックアップサーバーで動作します。 各アプリケーションは独自の仮想マシンまたはコンテナー内で分離されているため、互いに干渉しません。ポート、ファイル、ライブラリ、バージョン、システム設定の競合は発生しません。

これらの環境向けの SafeKit ソリューション：

  * [Hyper-V の高可用性](</ja/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [KVM の高可用性](</ja/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Docker の高可用性](</ja/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Podman の高可用性](</ja/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}