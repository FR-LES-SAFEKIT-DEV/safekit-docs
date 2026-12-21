---
title: "SafeKit 8.2 Versionshinweise"
canonical: "https://safekit.eviden.com/de/resources/safekit-release-notes-8-2/"
description: "SafeKit 8.2 Versionshinweise: wichtigste Änderungen, Einschränkungen, bekannte Probleme und Migrationsanweisungen für Windows und Linux."
category: "resources"
lang: "de"
layout: userguide
schemaType: "TechArticle"
topics: "Überblick, Vor dem Start, Wichtige Änderungen, Einschränkungen und bekannte Probleme, Migrationsanleitung"
hashpart: "Overview, _Before_Starting, _Major_Changes, _Restrictions_and_Known, _Migration_Instructions"
image: "/images/en/safekit-release-notes.jpg"
display_image: "/images/en/safekit-release-notes.webp"
image_alt: "SafeKit-Versionshinweise: Paket einer neuen Version mit neuen Funktionen, Fehlerkorrekturen und Upgrade der Clusterserver"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# SafeKit 8.2 Versionshinweise {#safekit-82-release-notes}

<div class="hero">

<div class="hero-copy">

SafeKit 8.2 Versionshinweise: wichtigste Änderungen, Einschränkungen, bekannte Probleme und Migrationsanweisungen für Windows und Linux.

</div>

![SafeKit-Versionshinweise: Paket einer neuen Version mit neuen Funktionen, Fehlerkorrekturen und Upgrade der Clusterserver](/images/en/safekit-release-notes.webp)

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