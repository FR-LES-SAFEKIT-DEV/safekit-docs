---
title: "PostgreSQL の高可用性（データ損失ゼロ）"
canonical: "https://safekit.eviden.com/ja/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "SafeKit による PostgreSQL の高可用性：Windows または Linux で同期レプリケーションと自動フェイルオーバーの 2 ノードクラスター。SAN 不要。"
category: "solutions"
lang: "ja"
topics: "SafeKit 高可用性：主なメリット, PostgreSQL 向け SafeKit mirror クラスターはどのように動作しますか？, SafeKit High Availability の制限事項, 比較：SafeKit とほかのクラスタリングソリューション, ビデオガイド：SafeKit mirror クラスターの構成, SafeKit は SAN なしで PostgreSQL 向けの高可用性クラスターをどのように実装しますか？"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster"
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
schemaApplications: ["PostgreSQL"]
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# PostgreSQL の高可用性（データ損失ゼロ） {#postgresql-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

SafeKit は、同期レプリケーションと自動フェイルオーバーを使用する2台のサーバーによる Mirror クラスターで PostgreSQL を保護します。共有ストレージは不要です。

サーバーに障害が発生すると、SafeKit は仮想 IP アドレスを移動し、もう一方のサーバーで PostgreSQL を再起動します。 このソリューションは Windows と Linux で動作します。

</div>

![SafeKit によるデータベースの高可用性：同期レプリケーションと自動フェイルオーバーを行う 2 台のデータベースサーバー、その下に接続されたアプリケーション](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-ja app="PostgreSQL" guide="/ja/quick-install/safekit-quick-installation-guide-with-postgresql/" img="/images/ja/safekit-postgresql-1024.svg"  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}