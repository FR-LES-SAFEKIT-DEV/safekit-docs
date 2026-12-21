---
title: "Gebruikershandleiding SafeKit 8.2"
canonical: "https://safekit.eviden.com/nl/resources/safekit-user-guide-82/"
description: "Gebruikershandleiding van SafeKit 8.2: architecturen, installatie, tests, beheer, probleemoplossing, support en opdrachtregel voor Windows- en Linux-clusters."
category: "resources"
lang: "nl"
layout: userguide
schemaType: "TechArticle"
topics: "Technisch overzicht, Installatie, De SafeKit-webconsole, Tests, Beheer van de mirror-module, Beheer van de farm-module, Probleemoplossing, SafeKit-support, Opdrachtregelinterface, Geavanceerd beheer en geavanceerde installatie, Beveiliging van de SafeKit-webservice, Cluster.xml voor de configuratie van het SafeKit-cluster, Userconfig.xml voor de configuratie van een applicatiemodule, Scripts voor de configuratie van een applicatiemodule, Voorbeelden van configuraties van applicatiemodules, SafeKit-cluster in de cloud, Software van derden"
hashpart: "Archi, Install, Webconsole, Tests, Mirroradmin, Farmadmin, Troubleshooting, Evidiansupport, Command, Advancedadmin, Https, Cluster, Userconfig, Userscripts, Examples, Cloud, Thirdparty"
image: "/images/en/safekit-user-guide.jpg"
display_image: "/images/en/safekit-user-guide.webp"
image_alt: "SafeKit-gebruikershandleiding: technisch handboek over installatie, configuratie, beheer van mirror- en farmclusters en de opdrachtregel"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# Gebruikershandleiding SafeKit 8.2 {#safekit-82-user-guide}

<div class="hero">

<div class="hero-copy">

Gebruikershandleiding van SafeKit 8.2: architecturen, installatie, tests, beheer, probleemoplossing, support en opdrachtregel voor Windows- en Linux-clusters.

</div>

![SafeKit-gebruikershandleiding: technisch handboek over installatie, configuratie, beheer van mirror- en farmclusters en de opdrachtregel](/images/en/safekit-user-guide.webp)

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