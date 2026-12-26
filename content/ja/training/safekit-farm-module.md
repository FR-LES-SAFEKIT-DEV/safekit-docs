---
title: "SafeKit farmモジュール：ネットワークロードバランシングとフェイルオーバー"
canonical: "https://safekit.eviden.com/ja/training/safekit-farm-module/"
description: "SafeKit farmモジュールを詳しく解説：ネットワークロードバランシング、フェイルオーバー、再起動スクリプト、内部パラメーター。"
category: "training"
lang: "ja"
topics: "動画を見る, 概要, 学べること, 動画のチャプター, 資料のダウンロード, 関連ページ"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/tFYXIa_KRHc/maxresdefault.jpg"
image_alt: "SafeKit farmモジュール：ネットワークロードバランシングとフェイルオーバー"
schemaType: "TechArticle"
trainingui:
  duration: "再生時間"
  language: "言語"
  subtitles: "字幕"
  video_language: "英語"
  part_of: "この動画は、SafeKit無料オンライントレーニングおよび認定プログラムの一部です"
  part_of_link: "SafeKit無料オンライントレーニングおよび認定プログラム"
videos:
  - id: "tFYXIa_KRHc"
    name: "SafeKit farmモジュール：ネットワークロードバランシングとフェイルオーバー"
    description: "SafeKit farmモジュールを詳しく解説：ネットワークロードバランシング、フェイルオーバー、再起動スクリプト、内部パラメーター。"
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 977
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "概要"
        start: 0
      - name: "userconfig.xmlの概要"
        start: 125
      - name: "farm heartbeat (<farm>)"
        start: 161
      - name: "仮想IPアドレスとロードバランシングルール (<vip>)"
        start: 195
      - name: "start_both / stop_both スクリプト"
        start: 558
      - name: "farmの状態遷移"
        start: 715
---

# SafeKit farmモジュール：ネットワークロードバランシングとフェイルオーバー {#safekit-farm-module}

SafeKit farmモジュールを詳しく解説：ネットワークロードバランシング、フェイルオーバー、再起動スクリプト、内部パラメーター。

## 動画を見る {#watch-the-video}

{{< safekit-video >}}

## 概要 {#overview}

SafeKit farmモジュールを詳しく解説：ネットワークロードバランシング、フェイルオーバー、再起動スクリプト、内部パラメーター。

独自のfarmモジュールを設定する方のための詳細解説です。farmモジュールのuserconfig.xmlファイル（farm heartbeat、仮想IPアドレス、ロードバランシングルール）を順に確認し、続いてstart_bothとstop_bothの再起動スクリプト、farmの状態遷移を取り上げます。Webコンソールの基本的な知識があることが望ましいです。

動画は6個のチャプターで構成されています：概要、userconfig.xmlの概要、farm heartbeat (&lt;farm&gt;)、仮想IPアドレスとロードバランシングルール (&lt;vip&gt;)、start_both / stop_both スクリプト、farmの状態遷移。

動画の長さは16:17で、言語は英語です。動画で使用したPowerPointスライドは下記からダウンロードできます。さらに詳しく知りたい場合は、このページ末尾の関連ページをご覧いただくか、SafeKitトレーニングプラットフォームの無料クイズに挑戦してください。

## 学べること {#what-you-will-learn}

- farmモジュールのuserconfig.xmlの構造
- farm heartbeatの設定方法
- 仮想IPアドレスとロードバランシングルールの設定方法
- farmの状態遷移

## 動画のチャプター {#chapters}

チャプターをクリックすると、YouTubeのこの位置から動画が開きます。

{{< safekit-video-chapters >}}

## 資料のダウンロード {#download}

- [PowerPointスライド (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/7-farm-module-en.pptx>)
- [クイズと無料認定試験を備えたSafeKitトレーニングプラットフォーム](<https://training.my.evidian.com/>)

## 関連ページ {#related}

- [SafeKit farm クラスター：ネットワーク負荷分散とフェイルオーバー](/ja/architectures/network-load-balancing-cluster/)
- [クラスターで仮想 IP アドレスはどのように機能しますか？](/ja/best-practises/how-a-virtual-ip-address-works/)
- [SafeKit farm クラスターの仮想 IP アドレスのテスト](/ja/best-practises/test-load-balancing-vip-farm/)
- [SafeKitトレーニング動画一覧](/ja/training/)

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}
