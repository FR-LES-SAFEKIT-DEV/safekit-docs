---
title: "SafeKit 8.2 릴리스 노트"
canonical: "https://safekit.eviden.com/ko/resources/safekit-release-notes-8-2/"
description: "SafeKit 8.2 릴리스 노트: Windows 및 Linux용 주요 변경 사항, 제한 사항, 알려진 문제, 마이그레이션 지침."
category: "resources"
lang: "ko"
layout: userguide
schemaType: "TechArticle"
topics: "개요, 시작하기 전에, 주요 변경 사항, 제한 사항 및 알려진 문제, 마이그레이션 지침"
hashpart: "Overview, _Before_Starting, _Major_Changes, _Restrictions_and_Known, _Migration_Instructions"
image: "/images/en/safekit-release-notes.jpg"
display_image: "/images/en/safekit-release-notes.webp"
image_alt: "SafeKit 릴리스 노트: 새로운 기능, 버그 수정 및 클러스터 서버 업그레이드가 포함된 새 버전 패키지"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# SafeKit 8.2 릴리스 노트 {#safekit-82-release-notes}

<div class="hero">

<div class="hero-copy">

SafeKit 8.2 릴리스 노트: Windows 및 Linux용 주요 변경 사항, 제한 사항, 알려진 문제, 마이그레이션 지침.

</div>

![SafeKit 릴리스 노트: 새로운 기능, 버그 수정 및 클러스터 서버 업그레이드가 포함된 새 버전 패키지](/images/en/safekit-release-notes.webp)

</div>

<div class="userguide-container">
  <div class="index-container">
    <iframe id="index-frame" name="index" src="/wp-content/uploads/downloads_safekit/version-82/safekitreleasenoteshtml-github/releasenotes/indexsafekitreleasenotes.htm"></iframe>
  </div>
  <div class="doc-container">
    <iframe id="doc-frame" name="doc" src="/wp-content/uploads/downloads_safekit/version-82/safekitreleasenoteshtml-github/releasenotes/safekitreleasenotes.htm"></iframe>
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