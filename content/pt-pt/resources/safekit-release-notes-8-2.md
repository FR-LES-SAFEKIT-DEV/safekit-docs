---
title: "Notas de versão SafeKit 8.2"
canonical: "https://safekit.eviden.com/pt-pt/resources/safekit-release-notes-8-2/"
description: "Notas de versão do SafeKit 8.2: principais alterações, restrições, problemas conhecidos e instruções de migração para Windows e Linux."
category: "resources"
lang: "pt-pt"
layout: userguide
schemaType: "TechArticle"
topics: "Visão geral, Antes de começar, Principais alterações, Restrições e problemas conhecidos, Instruções de migração"
hashpart: "Overview, _Before_Starting, _Major_Changes, _Restrictions_and_Known, _Migration_Instructions"
image: "/images/en/safekit-release-notes.jpg"
display_image: "/images/en/safekit-release-notes.webp"
image_alt: "Notas de versão do SafeKit: pacote da nova versão com novas funcionalidades, correções de erros e atualização dos servidores do cluster"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# Notas de versão SafeKit 8.2 {#safekit-82-release-notes}

<div class="hero">

<div class="hero-copy">

Notas de versão do SafeKit 8.2: principais alterações, restrições, problemas conhecidos e instruções de migração para Windows e Linux.

</div>

![Notas de versão do SafeKit: pacote da nova versão com novas funcionalidades, correções de erros e atualização dos servidores do cluster](/images/en/safekit-release-notes.webp)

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