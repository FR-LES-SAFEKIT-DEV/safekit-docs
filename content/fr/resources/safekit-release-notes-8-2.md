---
title: "Notes de version de SafeKit 8.2"
canonical: "https://safekit.eviden.com/fr/resources/safekit-release-notes-8-2/"
description: "Notes de version SafeKit 8.2 : principaux changements, restrictions, problèmes connus et instructions de migration pour Windows et Linux."
category: "resources"
lang: "fr"
layout: userguide
schemaType: "TechArticle"
topics: "Aperçu, Avant de commencer, Changements majeurs, Restrictions et problèmes connus, Instructions de migration"
hashpart: "Overview, _Before_Starting, _Major_Changes, _Restrictions_and_Known, _Migration_Instructions"
image: "/images/en/safekit-release-notes.jpg"
display_image: "/images/en/safekit-release-notes.webp"
image_alt: "Notes de version SafeKit : paquet d’une nouvelle version avec nouvelles fonctionnalités, corrections de bugs et mise à niveau des serveurs du cluster"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# Notes de version de SafeKit 8.2 {#safekit-82-release-notes}

<div class="hero">

<div class="hero-copy">

Notes de version SafeKit 8.2 : principaux changements, restrictions, problèmes connus et instructions de migration pour Windows et Linux.

</div>

![Notes de version SafeKit : paquet d’une nouvelle version avec nouvelles fonctionnalités, corrections de bugs et mise à niveau des serveurs du cluster](/images/en/safekit-release-notes.webp)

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