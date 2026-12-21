---
title: "Note di rilascio di SafeKit 8.2"
canonical: "https://safekit.eviden.com/it/resources/safekit-release-notes-8-2/"
description: "Note di rilascio di SafeKit 8.2: principali modifiche, restrizioni, problemi noti e istruzioni di migrazione per Windows e Linux."
category: "resources"
lang: "it"
layout: userguide
schemaType: "TechArticle"
topics: "Panoramica, Prima di iniziare, Modifiche principali, Restrizioni e problemi noti, Istruzioni per la migrazione"
hashpart: "Overview, _Before_Starting, _Major_Changes, _Restrictions_and_Known, _Migration_Instructions"
image: "/images/en/safekit-release-notes.jpg"
display_image: "/images/en/safekit-release-notes.webp"
image_alt: "Note di rilascio SafeKit: pacchetto della nuova versione con nuove funzionalità, correzioni di errori e aggiornamento dei server del cluster"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# Note di rilascio di SafeKit 8.2 {#safekit-82-release-notes}

<div class="hero">

<div class="hero-copy">

Note di rilascio di SafeKit 8.2: principali modifiche, restrizioni, problemi noti e istruzioni di migrazione per Windows e Linux.

</div>

![Note di rilascio SafeKit: pacchetto della nuova versione con nuove funzionalità, correzioni di errori e aggiornamento dei server del cluster](/images/en/safekit-release-notes.webp)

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