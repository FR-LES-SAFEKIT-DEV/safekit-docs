---
title: "Microsoft NLB の負荷分散と SafeKit による代替"
canonical: "https://safekit.eviden.com/ja/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
aliases:
  - "/microsoft-nlb-vmware-multicast-unicast-alternative/"
  - "/products/high-availability-software-for-application-clustering/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Microsoft NLB は非推奨：SafeKit を SLB、HAProxy、NGINX、Keepalived、ハードウェアロードバランサーと比較。スイッチ設定は不要。"
category: "best-practises"
lang: "ja"
topics: "Microsoft NLB のマルチキャストモード, Microsoft NLB の IGMP マルチキャスト, Microsoft NLB のユニキャストモード, SafeKit による代替, 負荷分散ソリューションの比較, Windows 向け SafeKit farm クラスターはどのように動作しますか？, FAQ：Microsoft NLB の代替手段"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, load-balancing-solutions-compared, safekit-farm-cluster, faq-microsoft-nlb-alternatives"
image: "/images/en/safekit-microsoft-nlb-alternative.jpg"
display_image: "/images/en/safekit-microsoft-nlb-alternative.webp"
image_alt: "Microsoft NLB ではネットワーク管理者によるルーター設定が必要ですが、SafeKit ファームクラスターはネットワーク設定なしで 3 台のサーバーにトラフィックを分散"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Microsoft NLB は非推奨になりました。代替手段は何ですか？", "answer": "**Microsoft は Software Load Balancer（SLB）を提案していますが、これには Software Defined Networking（SDN）インフラストラクチャが必要です**。NLB は Windows Server で非推奨となっており、引き続き提供・サポートされますが、開発は終了しており、将来のリリースで削除される可能性があります。その他の代替手段は、サーバーの前段に専用の負荷分散レイヤーを配置します。仮想 IP アドレス用の Keepalived を組み合わせた HAProxy や NGINX のリバースプロキシまたは Linux Virtual Server、ハードウェアロードバランサー、クラウドロードバランサーなどです。SafeKit は NLB のアーキテクチャを維持しています。アプリケーションサーバー上のネットワークフィルターが仮想 IP アドレスのトラフィックを分担するため、追加の負荷分散サーバーは不要で、同じレイヤー 2 ネットワークと IP サブネット内であればスイッチやルーターの特別な設定も不要です。SafeKit は Windows と Linux で動作し、障害を検出するとアプリケーションも再起動します。"}]
schemaMentions: [{"name": "Microsoft Network Load Balancing", "maker": "Microsoft"}, {"name": "Microsoft Software Load Balancer", "maker": "Microsoft"}, {"name": "HAProxy", "maker": "HAProxy Technologies"}, {"name": "Keepalived", "maker": "Keepalived project"}, {"name": "NGINX", "maker": "F5"}, {"name": "F5 BIG-IP", "maker": "F5", "type": "Product"}, {"name": "NetScaler ADC", "maker": "Cloud Software Group", "type": "Product"}, {"name": "Progress Kemp LoadMaster", "maker": "Progress Software", "type": "Product"}, {"name": "Azure Load Balancer", "maker": "Microsoft"}, {"name": "AWS Network Load Balancer", "maker": "Amazon Web Services"}]
---

# Microsoft NLB の負荷分散と SafeKit による代替 {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

Microsoft NLB の負荷分散にはスイッチやルーターの特別な設定が必要な場合があります。SafeKit は同じレイヤー 2 ネットワークと IP サブネット内であれば特別な設定は不要です。SafeKit では Microsoft NLB と同様に、アプリケーションサーバー自体が仮想 IP アドレスのトラフィックを分担するため、追加の負荷分散サーバーは不要です。

</div>

![Microsoft NLB ではネットワーク管理者によるルーター設定が必要ですが、SafeKit ファームクラスターはネットワーク設定なしで 3 台のサーバーにトラフィックを分散](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Microsoft NLB のネットワーク設定要件と、同じレイヤー 2 ネットワークで動作する SafeKit の負荷分散の比較](/images/ja/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing（NLB）は、共有の仮想 IP アドレスを介して、受信トラフィックを Windows サーバー間で分散します。**ユニキャスト**、**マルチキャスト**、**IGMP マルチキャスト**の 3 つの動作モードをサポートしています。物理サーバーでも仮想サーバーでも、モードごとにネットワーク要件が異なります。モードとネットワーク構成によっては、NLB にスイッチやルーターの特別な設定が必要です。一方、SafeKit は、すべてのクラスターサーバーが同じレイヤー 2 ネットワークと IP サブネットを共有していれば、スイッチやルーターの特別な設定は不要です。

Microsoft は NLB の開発を終了しています。[Windows Server で削除された機能または開発が終了した機能](<https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server>)で NLB は非推奨として記載されており、代替として Software Defined Networking（SDN）向けの Software Load Balancer（SLB）が提案されています。非推奨の機能は引き続き Windows Server に含まれ、サポートもされますが、将来のリリースで削除される可能性があります。

## Microsoft NLB のマルチキャストモード {#microsoft-nlb-multicast-mode}

マルチキャストモードでは、NLB はクラスターの仮想 IP アドレスをマルチキャスト MAC アドレスに関連付けます。各サーバーは自分のネットワークアダプターの MAC アドレスを保持します。

すべてのクラスターノードにトラフィックを届けるため、ネットワークインフラストラクチャに次の設定が必要です。

  * **静的 ARP エントリ：** 仮想 IP アドレス宛てのトラフィックをルーティングするルーターまたはレイヤー 3 スイッチで、その IP アドレスを NLB のマルチキャスト MAC アドレスに関連付けます。
  * **静的 MAC 転送エントリ：** スイッチで、マルチキャスト MAC アドレスをクラスターノードに接続するポートに関連付けます。仮想サーバーの場合は、関連するハイパーバイザーのアップリンクも含めます。

ARP エントリは IP アドレスと MAC アドレスを関連付け、MAC 転送エントリは MAC アドレスとスイッチポートを関連付けます。これらは異なる設定です。適切に設定しないと、スイッチが不要なポートにまでトラフィックをフラッディングしたり、パケットを破棄したりする場合があります。

## Microsoft NLB の IGMP マルチキャスト {#microsoft-nlb-igmp-multicast-mode}

IGMP マルチキャストモードでは、NLB ノードがマルチキャストグループへの参加を通知します。**IGMP スヌーピング**対応スイッチは、この通知を使ってクラスタートラフィックが必要なポートを特定できるため、手動で設定した静的 MAC 転送エントリに依存する必要がありません。

このモードには、対応するネットワーク機器と、正しく設定された IGMP 環境が必要です。ARP やルーティングの要件がすべて自動的になくなるわけではありません。スイッチおよびルーターのメーカーのガイドを確認してください。

## Microsoft NLB のユニキャストモード {#microsoft-nlb-unicast-mode}

ユニキャストモードでは、NLB は各ノードのクラスター側ネットワークアダプターの MAC アドレスを、クラスター共通の MAC アドレスに置き換えます。

このモードは設定が簡単ですが、スイッチは通常の方法ではクラスタートラフィックの宛先を単一ポートとして学習できません。そのため、複数のポートにトラフィックを転送する場合があります。この**ユニキャストフラッディング**は、クラスター外の帯域幅を消費する可能性があります。専用 VLAN によって影響を抑えられます。

仮想環境では、仮想スイッチも NLB が必要とする MAC アドレスの動作をサポートする必要があります。追加設定はハイパーバイザーによって異なります。例えば、Hyper-V では、この構成に MAC アドレススプーフィングが必要です。

3 つのモードの要件については、Microsoft の[ネットワークインフラストラクチャを構成して NLB の動作モードをサポートする](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-network-to-support-nlb-operation-mode>)を参照してください。

## SafeKit による代替 {#alternative-with-safekit}

SafeKit は、[仮想 IP アドレス](</ja/best-practises/how-a-virtual-ip-address-works/>)を介して、ソフトウェアによるネットワーク負荷分散と自動フェイルオーバーを提供します。アプリケーションは複数のサーバーで実行され、各サーバーのネットワークフィルターが受信接続を分散します。

Microsoft NLB のマルチキャストモードと異なり、SafeKit はクラスターのためのマルチキャスト設定や静的 ARP エントリを必要としません。これにより、サポート対象の物理および仮想インフラストラクチャへの導入が簡単になります。

SafeKit では、すべてのクラスターサーバーが同じレイヤー 2 ネットワークと IP サブネットにある必要があります。LAN、またはリモートサイト間で拡張された VLAN を使用できます。スイッチやルーターの特別な設定は不要です。

接続の分散と、ディスパッチサーバーが切り替わったときの仮想 IP の経路変更を確認するには、[SafeKit farm クラスターの仮想 IP アドレスをテストする](</ja/best-practises/test-load-balancing-vip-farm/>)を参照してください。

## 負荷分散ソリューションの比較 {#load-balancing-solutions-compared}

Microsoft NLB と SafeKit は、アプリケーションサーバー自体で負荷を分散します。その他のソリューションは、アプリケーションサーバーの前段に専用の負荷分散レイヤーを配置します。

| ソリューション | アーキテクチャ | 主な要件 |
|---|---|---|
| Microsoft Network Load Balancing（NLB） | 各アプリケーションサーバー上のネットワークフィルター、Windows のみ | モードに応じたスイッチやルーターの設定：静的 ARP エントリと MAC 転送エントリ、IGMP スヌーピング、またはユニキャストフラッディング。Windows Server では非推奨 |
| SafeKit farm クラスター | 各アプリケーションサーバー上のネットワークフィルター、Windows と Linux | 同じレイヤー 2 ネットワークと IP サブネット上のサーバー。スイッチやルーターの特別な設定は不要 |
| Microsoft Software Load Balancer（SLB） | マルチプレクサー（MUX）仮想マシンが仮想 IP アドレスのトラフィックを受信 | Network Controller を備えた SDN インフラストラクチャと、BGP で MUX から仮想 IP アドレスを学習するルーター |
| HAProxy または NGINX と Keepalived | アプリケーションサーバーの前段に配置するリバースプロキシサーバー | 通常は 2 台の追加の負荷分散サーバー。Keepalived（VRRP）がそれらの間で仮想 IP アドレスを移動 |
| Linux Virtual Server（LVS/IPVS）と Keepalived | ディレクターサーバーの Linux カーネルでのレイヤー 4 負荷分散 | 通常は 2 台のディレクターサーバーと、仮想 IP アドレス用の Keepalived（VRRP） |
| F5 BIG-IP、NetScaler ADC、Kemp LoadMaster などのハードウェアロードバランサー | 専用アプライアンス。通常は冗長ペアで導入 | [ソフトウェアクラスタリングとハードウェアクラスタリングの比較](</ja/best-practises/clustering-software-vs-hardware-clustering/>)を参照 |
| Azure Load Balancer や AWS Network Load Balancer などのクラウドロードバランサー | クラウドプロバイダーのマネージドサービス | 対応するクラウドプラットフォームでのみ利用可能 |


{{%  insert-safekit-farm-ja app="Windows"  %}}

## FAQ：Microsoft NLB の代替手段 {#faq-microsoft-nlb-alternatives}

### Microsoft NLB は非推奨になりました。代替手段は何ですか？ {#microsoft-nlb-is-deprecated-what-are-the-alternatives}

**Microsoft は Software Load Balancer（SLB）を提案していますが、これには Software Defined Networking（SDN）インフラストラクチャが必要です**。NLB は Windows Server で非推奨となっており、引き続き提供・サポートされますが、開発は終了しており、将来のリリースで削除される可能性があります。その他の代替手段は、サーバーの前段に専用の負荷分散レイヤーを配置します。仮想 IP アドレス用の Keepalived を組み合わせた HAProxy や NGINX のリバースプロキシまたは Linux Virtual Server、ハードウェアロードバランサー、クラウドロードバランサーなどです。SafeKit は NLB のアーキテクチャを維持しています。アプリケーションサーバー上のネットワークフィルターが仮想 IP アドレスのトラフィックを分担するため、追加の負荷分散サーバーは不要で、同じレイヤー 2 ネットワークと IP サブネット内であればスイッチやルーターの特別な設定も不要です。SafeKit は Windows と Linux で動作し、障害を検出するとアプリケーションも再起動します。

Microsoft、Windows Server、Azure は Microsoft Corporation の商標です。HAProxy は HAProxy Technologies, LLC の商標です。F5、BIG-IP、NGINX は F5, Inc. の商標です。NetScaler は Cloud Software Group, Inc. の商標です。Progress、Kemp、LoadMaster は Progress Software Corporation の商標です。AWS は Amazon.com, Inc. またはその関連会社の商標です。

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}