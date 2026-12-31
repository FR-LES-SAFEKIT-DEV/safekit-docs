---
title: "SafeKit サポートと AI アシスタント"
canonical: "https://safekit.eviden.com/ja/resources/safekit-support/"
description: "AI アシスタントまたは SafeKit MCP サーバーから SafeKit ヘルプを入手してください。サポート、インシデント報告、トレーニング、認定についてご確認ください。"
category: "resources"
lang: "ja"
topics: "AIアシスタントでSafeKitを使用する, SafeKit MCPサーバーを使用する, 標準サポートおよびメンテナンス, 無料認定・研修プログラム"
hashpart: "ai-support, mcp-server, standard-support, training"
image: "/images/en/safekit-support.jpg"
display_image: "/images/en/safekit-support.webp"
image_alt: "AI を活用した SafeKit サポート：AI アシスタントがクラスターのスナップショットを分析し、標準サポートと保守を補完"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "WebPage"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
---

# SafeKit サポートと AI アシスタント {#safekit-support-and-ai-assistant}

<div class="hero">

<div class="hero-copy">

AIアシスタントまたはSafeKit MCPサーバーからSafeKitのサポートを受ける方法を紹介します。サポート、インシデント報告、無料のオンライン研修と認定について説明します。

</div>

![AI を活用した SafeKit サポート：AI アシスタントがクラスターのスナップショットを分析し、標準サポートと保守を補完](/images/en/safekit-support.webp)

</div>

## 🤖 AIアシスタントでSafeKitを使用する {#ai-support}

  1. Claude、ChatGPT、GitHub CopilotなどのAIアシスタントを開きます。
  2. [llms.txt](</llms.txt>)の内容をチャットに貼り付けます。コピー＆ペーストがうまくいかない場合は、ファイルを PC に保存してからチャットボットにアップロードしてください。
  3. AIアシスタントがSafeKitのナレッジベースを利用できるか確認するため、`What is the default value of maxloop in SafeKit?`と質問します。
  4. 回答は`3`です。
  5. 次のような質問もできます。
     * 販売および販売前の相談
     * インストール手順
     * 設定
     * トラブルシューティング
     * ログ分析

## 🔌 SafeKit MCPサーバーを使用する {#mcp-server}

SafeKit MCPサーバーは、AIアシスタントをSafeKitのドキュメントに接続します。SafeKitのスナップショットを分析することもできます。

VS Code、Claude Desktop、GitHub Copilot Desktop向けのセットアップガイドがあります。

インストール:

  1. [safekit-mcpserver.zip](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-ai/releases/download/v1.0.0/safekit-mcpserver.zip>)をダウンロードして解凍します。
  2. 同梱の`INSTALL.md`に記載された手順に従います。

使用方法:

  1. SafeKitについてAIアシスタントに質問します。MCPサーバーは、ChromaDBに保存された販売前および技術文書を検索します。
  2. クラスターを確認するには、両方のサーバーのスナップショットを渡し、クラスターの状態を説明するようAIアシスタントに依頼します。

SafeKitのスナップショットには、IPアドレスなどの個人データが含まれる場合があります。スナップショットを匿名化する方法については、[SafeKit 8.2 ユーザーガイド](<https://safekit.eviden.com/resources/safekit-user-guide-82/#_Anonymised_snapshot>)を参照してください。匿名化によって多くのファイルが削除されるため、匿名化したスナップショットの分析は詳細さが低下する場合があります。

詳細：[SafeKit MCPサーバー 1.0.0 リリース](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-ai/releases/tag/v1.0.0>)


## 標準サポートおよびメンテナンス {#standard-support}

適用されるサポートおよびメンテナンス料金を支払うことで、エンドユーザーは以下のリモートサービスを利用できます。

  * 指名された技術担当者は最大4名まで、インシデントの報告や支援の依頼に欧州サポートセンターのウェブサイトを利用できます。ウェブサイトは年中無休で24時間利用できます。
  * オンラインサポートは、欧州コールセンターの現地時間で月曜日から金曜日の午前9時から午後5時まで利用できます。
  * これらの担当者は、ナレッジデータベース、FAQ、その他のオンライン資料にもアクセスできます。
  * Evidenは、報告された各インシデントについて、サポートセンターの営業時間で4時間以内に受領を確認します。
  * ライセンス製品のサービスパック、アップデート、アップグレードは追加料金なしで提供されます。
  * ライセンス対象サーバーのホスト名が変更された場合、新しいライセンスキーを追加料金なしで取得できます。
  * ログインが必要です。


[コールデスク](<https://customercare.evidian.com/>)

## 無料認定・研修プログラム {#training}

SafeKitは無料のオンライン研修・認定プログラムを提供しています。高可用性、クラスターアーキテクチャ、インストール、設定、管理について学べます。`mirror`と`farm`の両方のモジュールを対象としています。

  * いつでも自分のペースでオンライン学習できます。
  * プログラムは無料です。
  * 修了すると修了証が発行されます。
  * 12本の動画（約3時間40分）で、概要、デモ、インストール、高度な設定、トラブルシューティングを学べます。


[無料トレーニングと認定](</ja/training/>)


{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}