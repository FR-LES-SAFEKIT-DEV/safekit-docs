---
title: "Microsoft NLB の負荷分散と SafeKit による代替"
canonical: "https://safekit.eviden.com/ja/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Microsoft NLB の負荷分散にはスイッチやルーターの特別な設定が必要な場合があります。SafeKit は同じレイヤー 2 ネットワークと IP サブネット内であれば特別な設定は不要です。"
category: "best-practises"
lang: "ja"
topics: "Microsoft NLB のマルチキャストモード, Microsoft NLB の IGMP マルチキャスト, Microsoft NLB のユニキャストモード, SafeKit による代替, Windows 向け SafeKit farm クラスターはどのように動作しますか？"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, safekit-farm-cluster"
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
---

# Microsoft NLB の負荷分散と SafeKit による代替 {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

Microsoft NLB の負荷分散にはスイッチやルーターの特別な設定が必要な場合があります。SafeKit は同じレイヤー 2 ネットワークと IP サブネット内であれば特別な設定は不要です。

</div>

![Microsoft NLB ではネットワーク管理者によるルーター設定が必要ですが、SafeKit ファームクラスターはネットワーク設定なしで 3 台のサーバーにトラフィックを分散](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Microsoft NLB のネットワーク設定要件と、同じレイヤー 2 ネットワークで動作する SafeKit の負荷分散の比較](/images/ja/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing（NLB）は、共有の仮想 IP アドレスを介して、受信トラフィックを Windows サーバー間で分散します。**ユニキャスト**、**マルチキャスト**、**IGMP マルチキャスト**の 3 つの動作モードをサポートしています。物理サーバーでも仮想サーバーでも、モードごとにネットワーク要件が異なります。モードとネットワーク構成によっては、NLB にスイッチやルーターの特別な設定が必要です。一方、SafeKit は、すべてのクラスターサーバーが同じレイヤー 2 ネットワークと IP サブネットを共有していれば、スイッチやルーターの特別な設定は不要です。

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

{{%  insert-safekit-farm-ja app="Windows"  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}