---
title: "SafeKit 8.2 Benutzerhandbuch"
canonical: "https://safekit.eviden.com/de/resources/safekit-user-guide-82/"
description: "SafeKit 8.2 Benutzerhandbuch: Architekturen, Installation, Tests, Administration, Fehlerbehebung, Support und Befehlszeile für Windows- und Linux-Cluster."
category: "resources"
lang: "de"
layout: userguide
schemaType: "TechArticle"
topics: "Technischer Überblick, Installation, Die SafeKit-Webkonsole, Tests, Administration des Mirror-Moduls, Administration des Farm-Moduls, Fehlerbehebung, SafeKit-Support, Befehlszeilenschnittstelle, Erweiterte Administration und Einrichtung, Absicherung des SafeKit-Webdienstes, Cluster.xml für die Konfiguration des SafeKit-Clusters, Userconfig.xml für die Konfiguration eines Anwendungsmoduls, Skripte für die Konfiguration eines Anwendungsmoduls, Beispiele für Konfigurationen von Anwendungsmodulen, SafeKit-Cluster in der Cloud, Software von Drittanbietern"
hashpart: "Archi, Install, Webconsole, Tests, Mirroradmin, Farmadmin, Troubleshooting, Evidiansupport, Command, Advancedadmin, Https, Cluster, Userconfig, Userscripts, Examples, Cloud, Thirdparty"
image: "/images/en/safekit-user-guide.jpg"
display_image: "/images/en/safekit-user-guide.webp"
image_alt: "SafeKit-Benutzerhandbuch: technische Anleitung zu Installation, Konfiguration, Verwaltung von Mirror- und Farm-Clustern sowie Befehlszeile"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# SafeKit 8.2 Benutzerhandbuch {#safekit-82-user-guide}

<div class="hero">

<div class="hero-copy">

SafeKit 8.2 Benutzerhandbuch: Architekturen, Installation, Tests, Administration, Fehlerbehebung, Support und Befehlszeile für Windows- und Linux-Cluster.

</div>

![SafeKit-Benutzerhandbuch: technische Anleitung zu Installation, Konfiguration, Verwaltung von Mirror- und Farm-Clustern sowie Befehlszeile](/images/en/safekit-user-guide.webp)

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