---
title: "SafeKit SQL Serverクラスターを数分で構築"
canonical: "https://safekit.eviden.com/ja/training/sql-server-cluster-in-a-few-minutes/"
description: "SafeKit mirrorクラスターがMicrosoft SQL Serverとどのように連携するかを紹介します：リアルタイムレプリケーションと自動フェイルオーバー。"
category: "training"
lang: "ja"
topics: "動画を見る, 概要, 学べること, 動画のチャプター, 資料のダウンロード, 関連ページ"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/T_6PsS4f9OQ/maxresdefault.jpg"
image_alt: "SafeKit SQL Serverクラスターを数分で構築"
schemaType: "TechArticle"
trainingui:
  duration: "再生時間"
  language: "言語"
  subtitles: "字幕"
  video_language: "英語"
  part_of: "この動画は、SafeKit無料オンライントレーニングおよび認定プログラムの一部です"
  part_of_link: "SafeKit無料オンライントレーニングおよび認定プログラム"
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA：数分でSQLクラスターを構築"
    description: "SafeKit mirrorクラスターがMicrosoft SQL Serverとどのように連携するかを紹介します：リアルタイムレプリケーションと自動フェイルオーバー。"
    uploadDate: "2026-02-26T00:00:00+01:00"
    duration: 528
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "SQL Serverを実行する2ノード"
        start: 0
      - name: "クラスターとmirror.safeモジュールの設定"
        start: 32
      - name: "SQLレプリケーションの開始とテスト、マイグレーション、クラッシュ時のフェイルオーバー"
        start: 270
---

# SafeKit SQL Serverクラスターを数分で構築 {#sql-server-cluster-in-a-few-minutes}

SafeKit mirrorクラスターがMicrosoft SQL Serverとどのように連携するかを紹介します：リアルタイムレプリケーションと自動フェイルオーバー。

## 動画を見る {#watch-the-video}

{{< safekit-video >}}

## 概要 {#overview}

SafeKit mirrorクラスターがMicrosoft SQL Serverとどのように連携するかを紹介します：リアルタイムレプリケーションと自動フェイルオーバー。

このシナリオでは、Microsoft SQL Serverを実行する2台のノードを使用します。クラスターとmirror.safeモジュールを設定し、SQL Serverデータのレプリケーションを開始してから、マイグレーションとクラッシュ後のフェイルオーバーをテストします。共有ストレージやSQL Server Always Onの構成なしで、データは2台目のサーバーでも利用可能な状態に保たれます。

動画は3個のチャプターで構成されています：SQL Serverを実行する2ノード、クラスターとmirror.safeモジュールの設定、SQLレプリケーションの開始とテスト、マイグレーション、クラッシュ時のフェイルオーバー。

動画の長さは8:48で、言語は英語です。動画で使用したデモ動画は下記からダウンロードできます。さらに詳しく知りたい場合は、このページ末尾の関連ページをご覧いただくか、SafeKitトレーニングプラットフォームの無料クイズに挑戦してください。

## 学べること {#what-you-will-learn}

- クラスターとmirror.safeモジュールの設定方法
- SQL Serverのデータをリアルタイムでレプリケートする方法
- マイグレーションとクラッシュ時のフェイルオーバーのテスト方法

## 動画のチャプター {#chapters}

チャプターをクリックすると、YouTubeのこの位置から動画が開きます。

{{< safekit-video-chapters >}}

## 資料のダウンロード {#download}

- [デモ動画 (mp4)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/safekit-mirror-demo.mp4>)
- [クイズと無料認定試験を備えたSafeKitトレーニングプラットフォーム](<https://training.my.evidian.com/>)

## 関連ページ {#related}

- [SQL Server の高可用性（データ損失ゼロ）](/ja/solutions/sql-server-high-availability-synchronous-replication-failover/)
- [SafeKit のインストール：SQL Server の高可用性（sqlserver.safe）](/ja/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
- [SQL Server Standard の Always On 代替](/ja/best-practises/alternative-always-on-sql-server-express-standard-editions/)
- [SafeKitトレーニング動画一覧](/ja/training/)

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}
