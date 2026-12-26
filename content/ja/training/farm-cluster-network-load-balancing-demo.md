---
title: "SafeKit farmクラスター：ネットワークロードバランシングのデモ"
canonical: "https://safekit.eviden.com/ja/training/farm-cluster-network-load-balancing-demo/"
description: "SafeKitがネットワークロードバランシングと自動フェイルオーバーを備えたfarmクラスターをどのように実現するかを紹介します。"
category: "training"
lang: "ja"
topics: "動画を見る, 概要, 学べること, 動画のチャプター, 資料のダウンロード, 関連ページ"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/XSMV_eM-jgk/maxresdefault.jpg"
image_alt: "SafeKit farmクラスター：ネットワークロードバランシングのデモ"
schemaType: "TechArticle"
trainingui:
  duration: "再生時間"
  language: "言語"
  subtitles: "字幕"
  video_language: "英語"
  part_of: "この動画は、SafeKit無料オンライントレーニングおよび認定プログラムの一部です"
  part_of_link: "SafeKit無料オンライントレーニングおよび認定プログラム"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit：高可用性farmクラスターの導入"
    description: "SafeKitがネットワークロードバランシングと自動フェイルオーバーを備えたfarmクラスターをどのように実現するかを紹介します。"
    uploadDate: "2026-02-26T00:00:00+01:00"
    duration: 304
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Apacheを実行する2ノード"
        start: 0
      - name: "クラスターとfarm.safeモジュールの設定"
        start: 12
      - name: "ネットワークロードバランシングの開始とテスト、クラッシュ時のフェイルオーバー"
        start: 153
---

# SafeKit farmクラスター：ネットワークロードバランシングのデモ {#farm-cluster-network-load-balancing-demo}

SafeKitがネットワークロードバランシングと自動フェイルオーバーを備えたfarmクラスターをどのように実現するかを紹介します。

## 動画を見る {#watch-the-video}

{{< safekit-video >}}

## 概要 {#overview}

SafeKitがネットワークロードバランシングと自動フェイルオーバーを備えたfarmクラスターをどのように実現するかを紹介します。

このシナリオでは、Apache Webサーバーを実行する2台のノードを使用します。クラスターとfarm.safeモジュールを設定してからモジュールを開始し、ネットワークトラフィックがノード間でどのように分散されるかを確認します。最後のチャプターでは、ノードがクラッシュした場合のフェイルオーバーをテストします。残りのノードがリクエストの処理を継続します。

動画は3個のチャプターで構成されています：Apacheを実行する2ノード、クラスターとfarm.safeモジュールの設定、ネットワークロードバランシングの開始とテスト、クラッシュ時のフェイルオーバー。

動画の長さは5:04で、言語は英語です。動画で使用したデモ動画は下記からダウンロードできます。さらに詳しく知りたい場合は、このページ末尾の関連ページをご覧いただくか、SafeKitトレーニングプラットフォームの無料クイズに挑戦してください。

## 学べること {#what-you-will-learn}

- クラスターとfarm.safeモジュールの設定方法
- ネットワークロードバランシングによるトラフィックの分散方法
- クラッシュ時のフェイルオーバーのテスト方法

## 動画のチャプター {#chapters}

チャプターをクリックすると、YouTubeのこの位置から動画が開きます。

{{< safekit-video-chapters >}}

## 資料のダウンロード {#download}

- [デモ動画 (mp4)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/safekit-farm-demo.mp4>)
- [クイズと無料認定試験を備えたSafeKitトレーニングプラットフォーム](<https://training.my.evidian.com/>)

## 関連ページ {#related}

- [SafeKit farm クラスター：ネットワーク負荷分散とフェイルオーバー](/ja/architectures/network-load-balancing-cluster/)
- [Apache 向け組み込み型の負荷分散とフェイルオーバー](/ja/solutions/apache-load-balancing-failover-2/)
- [SafeKit farm クラスターの仮想 IP アドレスのテスト](/ja/best-practises/test-load-balancing-vip-farm/)
- [SafeKitトレーニング動画一覧](/ja/training/)

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}
