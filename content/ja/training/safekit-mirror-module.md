---
title: "SafeKit mirrorモジュール：userconfig.xmlとスクリプト"
canonical: "https://safekit.eviden.com/ja/training/safekit-mirror-module/"
description: "SafeKit mirrorモジュールを詳しく解説：再起動スクリプト、userconfig.xmlの内部パラメーター、運用。"
category: "training"
lang: "ja"
topics: "動画を見る, 概要, 学べること, 動画のチャプター, 資料のダウンロード, 関連ページ"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/SmWwVUYsx9Q/maxresdefault.jpg"
image_alt: "SafeKit mirrorモジュール：userconfig.xmlとスクリプト"
schemaType: "TechArticle"
trainingui:
  duration: "再生時間"
  language: "言語"
  subtitles: "字幕"
  video_language: "英語"
  part_of: "この動画は、SafeKit無料オンライントレーニングおよび認定プログラムの一部です"
  part_of_link: "SafeKit無料オンライントレーニングおよび認定プログラム"
videos:
  - id: "SmWwVUYsx9Q"
    name: "SafeKit mirrorモジュール"
    description: "SafeKit mirrorモジュールを詳しく解説：再起動スクリプト、userconfig.xmlの内部パラメーター、運用。"
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 1614
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "概要"
        start: 0
      - name: "userconfig.xmlの概要"
        start: 179
      - name: "Heartbeat (<hearbeat>)"
        start: 217
      - name: "仮想IPアドレス (<vip>)"
        start: 292
      - name: "リアルタイムファイルレプリケーション (<rfs>)"
        start: 583
      - name: "リアルタイムファイルレプリケーションの仕組み"
        start: 738
      - name: "start_prim / stop_prim スクリプト"
        start: 965
      - name: "mirrorの状態遷移"
        start: 1146
---

# SafeKit mirrorモジュール：userconfig.xmlとスクリプト {#safekit-mirror-module}

SafeKit mirrorモジュールを詳しく解説：再起動スクリプト、userconfig.xmlの内部パラメーター、運用。

## 動画を見る {#watch-the-video}

{{< safekit-video >}}

## 概要 {#overview}

SafeKit mirrorモジュールを詳しく解説：再起動スクリプト、userconfig.xmlの内部パラメーター、運用。

独自のモジュールを設定する方のための詳細解説です。mirrorモジュールのuserconfig.xmlファイル（heartbeat、仮想IPアドレス、リアルタイムファイルレプリケーションとその仕組み）を順に確認し、続いてstart_primとstop_primの再起動スクリプト、mirrorの状態遷移を取り上げます。Webコンソールの基本的な知識があることが望ましいです。

動画は8個のチャプターで構成されています：概要、userconfig.xmlの概要、Heartbeat (&lt;hearbeat&gt;)、仮想IPアドレス (&lt;vip&gt;)、リアルタイムファイルレプリケーション (&lt;rfs&gt;)、リアルタイムファイルレプリケーションの仕組み、start_prim / stop_prim スクリプト、mirrorの状態遷移。

動画の長さは26:54で、言語は英語です。動画で使用したPowerPointスライドは下記からダウンロードできます。さらに詳しく知りたい場合は、このページ末尾の関連ページをご覧いただくか、SafeKitトレーニングプラットフォームの無料クイズに挑戦してください。

## 学べること {#what-you-will-learn}

- mirrorモジュールのuserconfig.xmlの構造
- heartbeat、仮想IPアドレス、リアルタイムファイルレプリケーションの設定方法
- start_primスクリプトとstop_primスクリプトの動作
- mirrorの状態遷移

## 動画のチャプター {#chapters}

チャプターをクリックすると、YouTubeのこの位置から動画が開きます。

{{< safekit-video-chapters >}}

## 資料のダウンロード {#download}

- [PowerPointスライド (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/6-mirror-module-en.pptx>)
- [クイズと無料認定試験を備えたSafeKitトレーニングプラットフォーム](<https://training.my.evidian.com/>)

## 関連ページ {#related}

- [SafeKit mirror クラスター：リアルタイムレプリケーションとフェイルオーバー](/ja/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
- [クラスターで仮想 IP アドレスはどのように機能しますか？](/ja/best-practises/how-a-virtual-ip-address-works/)
- [SafeKit mirror クラスターの仮想 IP アドレスのテスト](/ja/best-practises/test-primary-backup-vip-mirror/)
- [SafeKitトレーニング動画一覧](/ja/training/)

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}
