---
title: "Siemens Siveillance VMS の冗長化（自動フェイルオーバー）"
canonical: "https://safekit.eviden.com/ja/solutions/siemens-siveillance-vms-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "Siemens Siveillance VMS の高可用性：SafeKit の SiveillanceVMS.safe モジュールで 2 台間のリアルタイムレプリケーションとフェイルオーバー。"
category: "solutions"
lang: "ja"
topics: "SafeKit Siemens Siveillance VMS および SQL（SiveillanceVMS.safe mirror モジュール）クイックインストールガイド, SafeKit 高可用性：主なメリット, Siemens Siveillance VMS 向け SafeKit mirror クラスターはどのように動作しますか？, SafeKit 高可用性の制限事項, 比較：SafeKit とほかのクラスタリングソリューション, ビデオガイド：SafeKit mirror クラスターの構成, SafeKit は SAN なしで Siemens Siveillance VMS 向けの高可用性クラスターをどのように実装しますか？"
hashpart: "safekit-quick-installation-guide-with-siemens-siveillance-vms-and-sql-siveillancevmssafe-mirror-module, safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "SafeKit で保護された映像監視室：ビデオウォールとカメラがリアルタイムレプリケーションを行う 2 台の冗長サーバーに接続"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Siemens Siveillance VMS"]
---

# Siemens Siveillance VMS の冗長化（自動フェイルオーバー） {#siemens-siveillance-vms-redundancy-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

Siemens Siveillance VMS の高可用性：SafeKit の SiveillanceVMS.safe モジュールで 2 台間のリアルタイムレプリケーションとフェイルオーバー。

Siemens Siveillance VMS は Milestone XProtect の OEM 版です。SafeKit のソリューションと Milestone のインストールガイドがそのまま適用されます。

以下のソリューションと設定の詳細をご覧ください。

</div>

![SafeKit で保護された映像監視室：ビデオウォールとカメラがリアルタイムレプリケーションを行う 2 台の冗長サーバーに接続](/images/en/safekit-high-availability-solutions-vms.webp)

</div>

## SafeKit Siemens Siveillance VMS および SQL（SiveillanceVMS.safe mirror モジュール）クイックインストールガイド {#safekit-quick-installation-guide-with-siemens-siveillance-vms-and-sql-siveillancevmssafe-mirror-module}

**SiveillanceVMS.safe モジュールをダウンロードし、[Milestone のインストール](</ja/solutions/milestone-xprotect-corporate-high-availability-synchronous-replication-failover/>)の手順で milestone.safe を SiveillanceVMS.safe に置き換えてください**。

<a class="btn-download" href="/downloads/version-82/modules_windows/SiveillanceVMS.safe" download="SiveillanceVMS.safe">Siemens Siveillance VMS モジュール ></a> 


{{%  insert-safekit-solution-mirror-2-ja app="Siemens Siveillance VMS" guide="/ja/quick-install/safekit-quick-installation-guide-with-milestone-xprotect-management-server/" img="/images/ja/safekit-milestone-xprotect-1024.svg"  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}