---
title: "共有ストレージ不要の Linux KVM フェイルオーバークラスター"
canonical: "https://safekit.eviden.com/ja/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "SAN 不要の KVM 高可用性：SafeKit が 2 台のサーバー間で Linux 仮想マシンをリアルタイムにレプリケートし、障害時に自動で再起動します。"
category: "solutions"
lang: "ja"
topics: "SafeKit：SAN 不要の 2 ノード KVM クラスター, SafeKit KVM クラスターはどのように動作しますか？, SafeKit 高可用性の制限事項, 比較：SafeKit と従来のクラスタリング, ビデオガイド：SafeKit KVM クラスターの構成, SafeKit は SAN なしで 重要なアプリケーション 向けの高可用性クラスターをどのように実装しますか？, 市場の VM HA ソリューションの比較"
hashpart: "safekit-kvm-tco, safekit-kvm-ha-how-it-works, safekit-ha-limitations, safekit-kvm-ha-comparison, videoguide-safekit-kvm-cluster, safekit-kvm-ha-cluster, vm-ha-solutions-without-a-san"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "SafeKit による仮想マシンの高可用性：2 台のハイパーバイザーホスト間で仮想マシンを複製し、障害後に 2 台目で再起動"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["KVM"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}]
---

# 共有ストレージ不要の Linux KVM フェイルオーバークラスター {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

SAN 不要の KVM 高可用性：SafeKit が 2 台のサーバー間で Linux 仮想マシンをリアルタイムにレプリケートし、障害時に自動で再起動します。

</div>

![SafeKit による仮想マシンの高可用性：2 台のハイパーバイザーホスト間で仮想マシンを複製し、障害後に 2 台目で再起動](/images/en/safekit-high-availability-solutions-vm.webp)

</div>


{{%  insert-safekit-kvm-solution-mirror-ja app="重要なアプリケーション"  %}}

{{%  insert-safekit-comparison-vm-ha-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}