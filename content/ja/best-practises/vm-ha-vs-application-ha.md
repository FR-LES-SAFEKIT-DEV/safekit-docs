---
title: "VM HA とアプリケーション HA の比較"
canonical: "https://safekit.eviden.com/ja/best-practises/vm-ha-vs-application-ha/"
description: "VM HA とアプリケーション HA：SafeKit を vSphere HA、Hyper-V クラスター、StarWind VSAN、Proxmox VE HA と比較。共有ディスク不要。"
category: "best-practises"
lang: "ja"
topics: "高可用性戦略の選択：VM HA とアプリケーション HA, VM HA ソリューションの比較, FAQ：VM HA"
hashpart: "safekit-ha-redundancy-choices, vm-ha-solutions-without-a-san, faq-vm-ha"
translation: "translate_md 2026-11-20.8 | glossaire 2026-11-20.19 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-vm-ha-vs-application-ha.jpg"
display_image: "/images/en/safekit-vm-ha-vs-application-ha.webp"
image_alt: "仮想マシン全体を複製する VM レベルの高可用性と、アプリケーションデータを複製するアプリケーションレベルの高可用性の比較"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "SafeKit は VM HA において vSphere HA、Hyper-V クラスター、StarWind Virtual SAN の代わりになりますか？", "answer": "**Hyper-V と KVM では、2 台のサーバーで共有ストレージなしに代わりになります**。SafeKit の Hyper-V モジュールと KVM モジュールは、2 台のサーバーのローカルディスク間で仮想マシンのファイルを同期レプリケートし、障害発生後にもう一方のサーバーで仮想マシンを再起動します。レプリケーション、フェイルオーバー、スプリットブレインの処理は同じ製品に統合されています。SafeKit の VM HA は VMware vSphere には対応していません。SAN、vSAN、または Storage Spaces Direct を使用するハイパーバイザークラスターがすでにある場合は、その組み込みの HA が引き続き自然な選択肢です。"}]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}]
---

# VM HA とアプリケーション HA の比較 {#vm-ha-vs-application-ha}

<div class="hero">

<div class="hero-copy">

VM HA とアプリケーション HA：SafeKit は両方を提供し、共有ディスクなしでリアルタイムレプリケーションとフェイルオーバーを実現。比較して最適な方式を選べます。

</div>

![仮想マシン全体を複製する VM レベルの高可用性と、アプリケーションデータを複製するアプリケーションレベルの高可用性の比較](/images/en/safekit-vm-ha-vs-application-ha.webp)

</div>

![SafeKitのVM高可用性とアプリケーション高可用性の比較：複製データと復旧範囲](/images/ja/vm-ha-vs-application-ha.svg "w:728")

{{%  insert-vm-vs-app-ha-ja  %}}

## VM HA ソリューションの比較 {#vm-ha-solutions-without-a-san}

障害発生後に仮想マシンを別のホストで再起動するソリューションは、ほかにもあります。その多くは、共有ストレージ、またはホストのローカルディスクを共有ストレージに変えるソフトウェア層を使用します。

ソリューション | 仮想マシンの格納先 | ホスト間のレプリケーション | フェイルオーバー
---|---|---|---
VMware vSphere HA | 共有データストア (SAN または NFS) または vSAN | vSAN による同期 | vSphere HA による VM の再起動
Hyper-V + Windows Server Failover Clustering | SAN 上の Cluster Shared Volumes、または Storage Spaces Direct | ストレッチクラスターでの Storage Replica (同期または非同期) | Windows Server Failover Clustering による VM の再起動
StarWind Virtual SAN | Hyper-V、vSphere、または Proxmox VE に iSCSI または NVMe-oF の共有ストレージとして提供されるローカルディスク | 同期ミラーリング | ハイパーバイザークラスターによる VM の再起動
Proxmox VE HA | 共有ストレージ、Ceph、またはローカル ZFS | Ceph、または 1 分以上の間隔での ZFS ストレージレプリケーション | Proxmox VE HA による VM の再起動
Nutanix AHV | ノードのローカルディスク上の分散ストレージ | 同期、データのコピー 2 つまたは 3 つ (RF2 または RF3) | AHV HA による VM の再起動
SafeKit VM HA (Hyper-V, KVM) | 2 台のサーバーのローカルディスク | 同期、ファイルレベル | SafeKit による VM の再起動

Windows Server Standard では、Storage Replica がレプリケートできるのは 2 TB までの単一ボリュームのみです。Proxmox VE のドキュメントには、HA と ZFS ストレージレプリケーションを組み合わせると、最後のレプリケーション以降に書き込まれたデータが失われる可能性があると記載されています。StarWind Virtual SAN は 2025 年から DataCore の一部となっています。標準の Nutanix クラスターには少なくとも 3 つのノードが必要です。リモートサイト向けの 2 ノード Nutanix クラスターには、クラスター外の監視 VM (Witness VM) が必要で、サポートされるハードウェアが限られ、拡張もできません。

## FAQ：VM HA {#faq-vm-ha}

### SafeKit は VM HA において vSphere HA、Hyper-V クラスター、StarWind Virtual SAN の代わりになりますか？ {#can-safekit-replace-vsphere-ha-a-hyper-v-cluster-or-starwind}

**Hyper-V と KVM では、2 台のサーバーで共有ストレージなしに代わりになります**。SafeKit の Hyper-V モジュールと KVM モジュールは、2 台のサーバーのローカルディスク間で仮想マシンのファイルを同期レプリケートし、障害発生後にもう一方のサーバーで仮想マシンを再起動します。レプリケーション、フェイルオーバー、スプリットブレインの処理は同じ製品に統合されています。SafeKit の VM HA は VMware vSphere には対応していません。SAN、vSAN、または Storage Spaces Direct を使用するハイパーバイザークラスターがすでにある場合は、その組み込みの HA が引き続き自然な選択肢です。

VMware、vSphere、vSAN は Broadcom Inc. の商標です。Microsoft、Windows Server、Hyper-V は Microsoft Corporation の商標です。StarWind および DataCore は DataCore Software Corporation の商標です。Proxmox は Proxmox Server Solutions GmbH の商標です。Nutanix および AHV は Nutanix, Inc. の商標です。その他の名称は、それぞれの所有者の商標です。

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}