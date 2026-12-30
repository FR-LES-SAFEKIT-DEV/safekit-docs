---
title: "クラウドの高可用性（データ損失ゼロ）"
canonical: "https://safekit.eviden.com/ja/solutions/cloud-high-availability-cluster-synchronous-replication-failover/"
description: "SafeKit によるあらゆるクラウドの高可用性：Windows または Linux VM 2 台間で同期レプリケーションと自動フェイルオーバー。クラウド共有ディスク不要。"
category: "solutions"
lang: "ja"
topics: "クラウド 向けシェアードナッシング高可用性：共有ディスク不要、データ損失ゼロ, クラウド 向け SafeKit mirror クラスターはどのように動作しますか？, SafeKit High Availability の制限事項, 比較：SafeKit とネイティブクラウド HA/DR ソリューション, ビデオガイド：SafeKit mirror HA クラスターの構成, FAQ：SafeKit は クラウド 向けシェアードナッシング高可用性クラスターをどのように実装しますか？, クラウドプロバイダー別のネイティブ HA および DR オプション"
hashpart: "cloud-ha-limitation, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-ha-dr-options-by-cloud-provider"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "SafeKit によるクラウドの高可用性：2 つのクラウド可用性ゾーンにある 2 台のサーバーでリアルタイムレプリケーションとフェイルオーバー"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Azure Site Recovery", "maker": "Microsoft"}, {"name": "Azure managed disks", "maker": "Microsoft"}, {"name": "AWS Elastic Disaster Recovery", "maker": "Amazon Web Services"}, {"name": "Amazon EBS", "maker": "Amazon Web Services"}, {"name": "Amazon FSx for NetApp ONTAP", "maker": "Amazon Web Services"}, {"name": "Regional Persistent Disk", "maker": "Google"}, {"name": "Google Cloud Backup and DR", "maker": "Google"}, {"name": "Filestore", "maker": "Google"}]
---

# クラウドの高可用性（データ損失ゼロ） {#cloud-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit によるあらゆるクラウドの高可用性：Windows または Linux VM 2 台間で同期レプリケーションと自動フェイルオーバー。クラウド共有ディスク不要。

以下のソリューションと設定の詳細をご覧ください。

</div>

![SafeKit によるクラウドの高可用性：2 つのクラウド可用性ゾーンにある 2 台のサーバーでリアルタイムレプリケーションとフェイルオーバー](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>


{{%  insert-safekit-solution-mirror-cloud-ja app="Cloud" guide="/ja/quick-install/safekit-quick-installation-guide-in-cloud-with-real-time-replication-and-failover/" img="/images/ja/safekit-cloud-app-1024.svg"  %}}

## クラウドプロバイダー別のネイティブ HA および DR オプション {#native-ha-dr-options-by-cloud-provider}

各クラウドプロバイダーは、災害復旧とアベイラビリティーゾーン間のデータ冗長性のためのネイティブな構成要素を提供しています。

用途 | Azure | AWS | Google Cloud  
---|---|---|---  
非同期の災害復旧 | Azure Site Recovery | AWS Elastic Disaster Recovery | Backup and DR  
ゾーン間で同期レプリケートされるディスク | Azure ZRS managed disks | Amazon EBS multi-AZ volumes | Regional Persistent Disk, Hyperdisk Balanced High Availability  
複数ゾーンにまたがるファイルストレージ | Azure Files ZRS, Azure NetApp Files | Amazon FSx for NetApp ONTAP Multi-AZ | Filestore (リージョン)  
仮想 IP | Azure Load Balancer | Network Load Balancer (またはルートテーブル) | Internal passthrough Network Load Balancer  

これらの構成要素はデータをレプリケートしたり IP アドレスを移動したりしますが、アプリケーションの障害は検出しません。ディスクの切り替え、アプリケーションの再起動、仮想 IP のリダイレクトは引き続き必要です。**SafeKit** は、どのクラウドでもオンプレミスでも、この 3 つの手順を同じ方法で実行します。[Azure](</ja/solutions/azure-high-availability-cluster-synchronous-replication-failover/>)、[AWS](</ja/solutions/aws-high-availability-cluster-synchronous-replication-failover/>)、[Google Cloud](</ja/solutions/gcp-high-availability-cluster-synchronous-replication-failover/>) の各専用ページを参照してください。

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}