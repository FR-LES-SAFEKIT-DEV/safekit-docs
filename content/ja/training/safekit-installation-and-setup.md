---
title: "SafeKitのインストールとセットアップ"
canonical: "https://safekit.eviden.com/ja/training/safekit-installation-and-setup/"
description: "SafeKitのインストール：パッケージのインストール、クラスター内のノードの設定、アップグレード手順を解説します。"
category: "training"
lang: "ja"
topics: "動画を見る, 概要, 学べること, 動画のチャプター, 資料のダウンロード, 関連ページ"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/iP8sd28GBnM/maxresdefault.jpg"
image_alt: "SafeKitのインストールとセットアップ"
schemaType: "TechArticle"
trainingui:
  duration: "再生時間"
  language: "言語"
  subtitles: "字幕"
  video_language: "英語"
  part_of: "この動画は、SafeKit無料オンライントレーニングおよび認定プログラムの一部です"
  part_of_link: "SafeKit無料オンライントレーニングおよび認定プログラム"
videos:
  - id: "iP8sd28GBnM"
    name: "SafeKitのインストール"
    description: "SafeKitのインストール：パッケージのインストール、クラスター内のノードの設定、アップグレード手順を解説します。"
    uploadDate: "2026-02-28T00:00:00+01:00"
    duration: 865
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "概要"
        start: 0
      - name: "前提条件"
        start: 47
      - name: "SafeKitパッケージのインストール"
        start: 223
      - name: "SafeKitノードの設定"
        start: 363
      - name: "アップグレード"
        start: 647
---

# SafeKitのインストールとセットアップ {#safekit-installation-and-setup}

SafeKitのインストール：パッケージのインストール、クラスター内のノードの設定、アップグレード手順を解説します。

## 動画を見る {#watch-the-video}

{{< safekit-video >}}

## 概要 {#overview}

SafeKitは2台のノードにインストールします。ノードには、WindowsまたはLinuxを実行する仮想マシンまたは物理サーバーを使用できます。この動画では、前提条件の確認から既存クラスターのアップグレードまで、手順全体を解説します。

**Windowsの場合**は、インストーラーを実行し、**Set console credentials and firewall rules now**を選択して、SafeKitコンソールの**admin**ユーザーのパスワードを設定します。パスワードはすべてのノードで同じものを設定してください。既定のインストールディレクトリは`C:/safekit/`です。このディレクトリは、レプリケートするすべてのフォルダーとともに、ウイルス対策のスキャン対象から除外してください。

**Linuxの場合**は、`safekit_xx.bin`パッケージをダウンロードして実行し、rpmと`safekitinstall`スクリプトを展開してから、`safekitinstall`を実行します。ファイアウォールの自動設定には**yes**と答え、Webコンソールおよび既定ユーザー**admin**のパスワードを設定します。このパスワードもすべてのノードで同一にします。

インストールパッケージは、Windows Intel 64ビット（EXEおよびMSI）、Linux Intel 64ビット、Linux ARM 64ビット向けに提供されています。無料版にはSafeKitのすべての機能が含まれており、評価期間の終了時にパッケージをアンインストールすることなく、永続ライセンスキーを有効化できます。

- サポートされるオペレーティングシステムのバージョン：[未記入]
- ノード間で開放するネットワークポート：[未記入]
- インストールに必要な管理者権限：[未記入]

動画の最後には、ノードがSafeKitクラスターに設定され、SafeKitのアップグレード方法も身に付きます。特定のアプリケーションのインストールについては、[クイックインストールガイド](/ja/quick-install/)をご覧ください    。

## 学べること {#what-you-will-learn}

- インストール前に確認すべき前提条件
- SafeKitパッケージのインストール方法
- SafeKitノードの設定方法
- SafeKitのアップグレード方法

## 動画のチャプター {#chapters}

チャプターをクリックすると、YouTubeのこの位置から動画が開きます。

{{< safekit-video-chapters >}}

## 資料のダウンロード {#download}

- [PowerPointスライド (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/3-install-setup-en.pptx>)
- [クイズと無料認定試験を備えたSafeKitトレーニングプラットフォーム](<https://training.my.evidian.com/>)

## 関連ページ {#related}

- [SafeKit クイックインストールガイド](/ja/quick-install/)
- [SafeKit のインストール：Windows の高可用性（mirror.safe）](/ja/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
- [SafeKit のインストール：Linux の高可用性（mirror.safe）](/ja/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
- [SafeKit 8.2 ユーザーガイド](/ja/resources/safekit-user-guide-82/)
- [SafeKit 無料トライアル](/ja/resources/safekit-free-trial/)
- [SafeKitトレーニング動画一覧](/ja/training/)

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}
