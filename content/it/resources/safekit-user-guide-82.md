---
title: "Guida utente di SafeKit 8.2"
canonical: "https://safekit.eviden.com/it/resources/safekit-user-guide-82/"
description: "Guida utente di SafeKit 8.2: architetture, installazione, test, amministrazione, troubleshooting, supporto e riga di comando per cluster Windows e Linux."
category: "resources"
lang: "it"
layout: userguide
schemaType: "TechArticle"
topics: "Panoramica tecnica, Installazione, La console web di SafeKit, Test, Amministrazione del modulo mirror, Amministrazione del modulo farm, Risoluzione dei problemi, Supporto SafeKit, Interfaccia a riga di comando, Amministrazione e configurazione avanzate, Protezione del servizio web di SafeKit, Cluster.xml per la configurazione del cluster SafeKit, Userconfig.xml per la configurazione di un modulo applicativo, Script per la configurazione di un modulo applicativo, Esempi di configurazioni di moduli applicativi, Cluster SafeKit nel cloud, Software di terze parti"
hashpart: "Archi, Install, Webconsole, Tests, Mirroradmin, Farmadmin, Troubleshooting, Evidiansupport, Command, Advancedadmin, Https, Cluster, Userconfig, Userscripts, Examples, Cloud, Thirdparty"
image: "/images/en/safekit-user-guide.jpg"
display_image: "/images/en/safekit-user-guide.webp"
image_alt: "Guida utente SafeKit: manuale tecnico su installazione, configurazione, amministrazione dei cluster mirror e farm e riga di comando"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# Guida utente di SafeKit 8.2 {#safekit-82-user-guide}

<div class="hero">

<div class="hero-copy">

Guida utente di SafeKit 8.2: architetture, installazione, test, amministrazione, troubleshooting, supporto e riga di comando per cluster Windows e Linux.

</div>

![Guida utente SafeKit: manuale tecnico su installazione, configurazione, amministrazione dei cluster mirror e farm e riga di comando](/images/en/safekit-user-guide.webp)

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