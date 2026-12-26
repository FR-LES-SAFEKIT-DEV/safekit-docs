---
title: "SafeKitチェッカー：障害検出と再起動"
canonical: "https://safekit.eviden.com/ja/training/safekit-checkers/"
description: "mirrorモジュールとfarmモジュールの両方に適用されるSafeKitのチェッカー（再起動チェッカーを含む）を解説します。"
category: "training"
lang: "ja"
topics: "動画を見る, 概要, 学べること, 動画のチャプター, 資料のダウンロード, 関連ページ"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/Ru-YyPmIQa0/maxresdefault.jpg"
image_alt: "SafeKitチェッカー：障害検出と再起動"
schemaType: "TechArticle"
trainingui:
  duration: "再生時間"
  language: "言語"
  subtitles: "字幕"
  video_language: "英語"
  part_of: "この動画は、SafeKit無料オンライントレーニングおよび認定プログラムの一部です"
  part_of_link: "SafeKit無料オンライントレーニングおよび認定プログラム"
videos:
  - id: "Ru-YyPmIQa0"
    name: "SafeKitチェッカー"
    description: "mirrorモジュールとfarmモジュールの両方に適用されるSafeKitのチェッカー（再起動チェッカーを含む）を解説します。"
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 1234
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "概要"
        start: 0
      - name: "プロセスとサービスの監視チェッカー (<errd>)"
        start: 248
      - name: "ネットワークインターフェースと仮想IPのチェッカー (<intf>、<ip>)"
        start: 418
      - name: "ユーザースクリプトに基づくカスタムチェッカー (<custom>)"
        start: 491
      - name: "ネットワーク分断時のsplit brainチェッカー (<splitbrain>)"
        start: 638
      - name: "<tcp>、<ping>、<module> チェッカー"
        start: 774
      - name: "チェッカーによるモジュールの状態遷移"
        start: 998
---

# SafeKitチェッカー：障害検出と再起動 {#safekit-checkers}

mirrorモジュールとfarmモジュールの両方に適用されるSafeKitのチェッカー（再起動チェッカーを含む）を解説します。

## 動画を見る {#watch-the-video}

{{< safekit-video >}}

## 概要 {#overview}

mirrorモジュールとfarmモジュールの両方に適用されるSafeKitのチェッカー（再起動チェッカーを含む）を解説します。

チェッカーは、障害を検出し、再起動またはフェイルオーバーを判断するモジュールの構成要素です。この動画では、プロセスとサービス用のerrdチェッカー、インターフェースチェッカーと仮想IPアドレスチェッカー、ユーザースクリプトに基づくカスタムチェッカー、ネットワーク分断時に使用するsplit brainチェッカー、tcp、ping、moduleの各チェッカー、そしてチェッカーによるモジュールの状態変化を紹介します。

動画は7個のチャプターで構成されています：概要、プロセスとサービスの監視チェッカー (&lt;errd&gt;)、ネットワークインターフェースと仮想IPのチェッカー (&lt;intf&gt;、&lt;ip&gt;)、ユーザースクリプトに基づくカスタムチェッカー (&lt;custom&gt;)、ネットワーク分断時のsplit brainチェッカー (&lt;splitbrain&gt;)、&lt;tcp&gt;、&lt;ping&gt;、&lt;module&gt; チェッカー、チェッカーによるモジュールの状態遷移。

動画の長さは20:34で、言語は英語です。動画で使用したPowerPointスライドは下記からダウンロードできます。さらに詳しく知りたい場合は、このページ末尾の関連ページをご覧いただくか、SafeKitトレーニングプラットフォームの無料クイズに挑戦してください。

## 学べること {#what-you-will-learn}

- errdチェッカーでプロセスとサービスを監視する方法
- ネットワークインターフェースと仮想IPアドレスを確認する方法
- カスタムチェッカーの作成方法とsplit brainチェッカーの使い方
- チェッカーによってモジュールの状態がどう変化するか

## 動画のチャプター {#chapters}

チャプターをクリックすると、YouTubeのこの位置から動画が開きます。

{{< safekit-video-chapters >}}

## 資料のダウンロード {#download}

- [PowerPointスライド (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/8-checkers-en.pptx>)
- [クイズと無料認定試験を備えたSafeKitトレーニングプラットフォーム](<https://training.my.evidian.com/>)

## 関連ページ {#related}

- [クラスターのハートビート、フェイルオーバー、クォーラム](/ja/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
- [クラスターにおける停電とネットワーク分離](/ja/best-practises/power-outage-and-network-isolation-in-a-cluster/)
- [SafeKitトレーニング動画一覧](/ja/training/)

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}
