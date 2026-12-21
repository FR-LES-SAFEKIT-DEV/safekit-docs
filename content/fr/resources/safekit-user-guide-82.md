---
title: "Guide de l’utilisateur de SafeKit 8.2"
canonical: "https://safekit.eviden.com/fr/resources/safekit-user-guide-82/"
description: "Guide utilisateur SafeKit 8.2 : architectures, installation, tests, administration, dépannage, support et ligne de commande pour clusters Windows et Linux."
category: "resources"
lang: "fr"
layout: userguide
schemaType: "TechArticle"
topics: "Aperçu technique, Installation, La console web de SafeKit, Tests, Administration d’un module miroir, Administration d’un module ferme, Résolution de problèmes, Support SafeKit, Interface ligne de commande, Administration et configuration avancées, Sécurisation du service web de SafeKit, Cluster.xml pour la configuration du cluster SafeKit, Userconfig.xml pour la configuration du module applicatif, Scripts du module pour la configuration du module applicatif, Exemples de configurations de module applicatif, Cluster SafeKit dans le cloud, Logiciels tiers"
hashpart: "Archi, Install, Webconsole, Tests, Mirroradmin, Farmadmin, Troubleshooting, Evidiansupport, Command, Advancedadmin, Https, Cluster, Userconfig, Userscripts, Examples, Cloud, Thirdparty"
image: "/images/en/safekit-user-guide.jpg"
display_image: "/images/en/safekit-user-guide.webp"
image_alt: "Guide utilisateur SafeKit : manuel technique couvrant l’installation, la configuration, l’administration des clusters mirror et farm et la ligne de commande"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# Guide de l’utilisateur de SafeKit 8.2 {#safekit-82-user-guide}

<div class="hero">

<div class="hero-copy">

Guide utilisateur SafeKit 8.2 : architectures, installation, tests, administration, dépannage, support et ligne de commande pour clusters Windows et Linux.

</div>

![Guide utilisateur SafeKit : manuel technique couvrant l’installation, la configuration, l’administration des clusters mirror et farm et la ligne de commande](/images/en/safekit-user-guide.webp)

</div>

<div class="userguide-container">
  <div class="index-container">
    <iframe id="index-frame" name="index" src="/wp-content/uploads/downloads_safekit/version-82/safekituserguidehtml-github/userguide/indexsafekituserguidefr.htm"></iframe>
  </div>
  <div class="doc-container">
    <iframe id="doc-frame" name="doc" src="/wp-content/uploads/downloads_safekit/version-82/safekituserguidehtml-github/userguide/safekituserguidefr.htm"></iframe>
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