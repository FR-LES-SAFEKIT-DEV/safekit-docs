---
title: "SafeKit 8.2 ユーザーガイド"
canonical: "https://safekit.eviden.com/ja/resources/safekit-user-guide-82/"
description: "SafeKit 8.2 ユーザーガイド：Windows と Linux クラスターのアーキテクチャ、インストール、テスト、管理、トラブルシューティング、サポート、コマンドライン。"
category: "resources"
lang: "ja"
layout: userguide
schemaType: "TechArticle"
topics: "技術概要、インストール、SafeKit Web コンソール、テスト、mirror モジュールの管理、farm モジュールの管理、トラブルシューティング、SafeKit サポート、コマンドラインインターフェース、高度な管理と設定、SafeKit Web サービスのセキュリティ保護、SafeKit クラスター構成用の cluster.xml、アプリケーションモジュール構成用の userconfig.xml、アプリケーションモジュール構成用のスクリプト、アプリケーションモジュールの構成例、クラウドの SafeKit クラスター、サードパーティソフトウェア"
hashpart: "Archi, Install, Webconsole, Tests, Mirroradmin, Farmadmin, Troubleshooting, Evidiansupport, Command, Advancedadmin, Https, Cluster, Userconfig, Userscripts, Examples, Cloud, Thirdparty"
image: "/images/en/safekit-user-guide.jpg"
display_image: "/images/en/safekit-user-guide.webp"
image_alt: "SafeKit ユーザーガイド：インストール、設定、ミラー・ファームクラスターの管理、コマンドラインを網羅した技術マニュアル"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# SafeKit 8.2 ユーザーガイド {#safekit-82-user-guide}

<div class="hero">

<div class="hero-copy">

SafeKit 8.2 ユーザーガイド：Windows と Linux クラスターのアーキテクチャ、インストール、テスト、管理、トラブルシューティング、サポート、コマンドライン。

</div>

![SafeKit ユーザーガイド：インストール、設定、ミラー・ファームクラスターの管理、コマンドラインを網羅した技術マニュアル](/images/en/safekit-user-guide.webp)

</div>

<div class="userguide-container">
  <div class="index-container">
    <iframe id="index-frame" name="index" src="/wp-content/uploads/downloads_safekit/version-82/safekituserguidehtml-github/userguide/indexsafekituserguideen.htm"></iframe>
  </div>
  <div class="doc-container">
    <iframe id="doc-frame" name="doc" src="/wp-content/uploads/downloads_safekit/version-82/safekituserguidehtml-github/userguide/safekituserguideen.htm"></iframe>
  </div>
</div>

<script>
  const docFrame = document.getElementById('doc-frame');
  const docBaseSrc = docFrame.getAttribute('src');

  function loadDocumentWithHash() {
    const hash = window.location.hash;
    docFrame.src = docBaseSrc + hash;
  }

  function enhanceFrame(frameName) {
    const frame = document.getElementById(frameName);
    if (!frame) return;
    frame.addEventListener('load', () => {
      const doc = frame.contentDocument || frame.contentWindow.document;
      const meta = doc.createElement('meta');
      meta.name = 'viewport';
      meta.content = 'width=device-width, initial-scale=1, user-scalable=yes';
      doc.head.appendChild(meta);
    });
  }

  function handleClickMessage(event) {
    if (event.data.type === "hashClicked") {
      if (history.pushState) {
        window.history.pushState("", "Title", window.location.href.split('#')[0] + event.data.toc);
      }
    }
  }

  document.addEventListener('DOMContentLoaded', () => {
    loadDocumentWithHash();
    enhanceFrame('index-frame');
    enhanceFrame('doc-frame');
    window.addEventListener("message", handleClickMessage);
  });

  window.addEventListener('hashchange', loadDocumentWithHash);
</script>