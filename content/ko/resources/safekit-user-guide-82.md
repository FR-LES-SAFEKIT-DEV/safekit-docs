---
title: "SafeKit 8.2 사용자 가이드"
canonical: "https://safekit.eviden.com/ko/resources/safekit-user-guide-82/"
description: "SafeKit 8.2 사용자 가이드: Windows 및 Linux 클러스터의 아키텍처, 설치, 테스트, 관리, 문제 해결, 지원, 명령줄."
category: "resources"
lang: "ko"
layout: userguide
schemaType: "TechArticle"
topics: "기술 개요, 설치, SafeKit 웹 콘솔, 테스트, mirror 모듈 관리, farm 모듈 관리, 문제 해결, SafeKit 지원, 명령줄 인터페이스, 고급 관리 및 설정, SafeKit 웹 서비스 보안, SafeKit 클러스터 구성을 위한 cluster.xml, 애플리케이션 모듈 구성을 위한 userconfig.xml, 애플리케이션 모듈 구성을 위한 스크립트, 애플리케이션 모듈 구성 예제, 클라우드의 SafeKit 클러스터, 타사 소프트웨어"
hashpart: "Archi, Install, Webconsole, Tests, Mirroradmin, Farmadmin, Troubleshooting, Evidiansupport, Command, Advancedadmin, Https, Cluster, Userconfig, Userscripts, Examples, Cloud, Thirdparty"
image: "/images/en/safekit-user-guide.jpg"
display_image: "/images/en/safekit-user-guide.webp"
image_alt: "SafeKit 사용자 가이드: 설치, 구성, 미러 및 팜 클러스터 관리와 명령줄을 다루는 기술 설명서"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# SafeKit 8.2 사용자 가이드 {#safekit-82-user-guide}

<div class="hero">

<div class="hero-copy">

SafeKit 8.2 사용자 가이드: Windows 및 Linux 클러스터의 아키텍처, 설치, 테스트, 관리, 문제 해결, 지원, 명령줄.

</div>

![SafeKit 사용자 가이드: 설치, 구성, 미러 및 팜 클러스터 관리와 명령줄을 다루는 기술 설명서](/images/en/safekit-user-guide.webp)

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