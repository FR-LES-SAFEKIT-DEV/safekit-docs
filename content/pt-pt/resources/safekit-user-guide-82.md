---
title: "Guia do utilizador SafeKit 8.2"
canonical: "https://safekit.eviden.com/pt-pt/resources/safekit-user-guide-82/"
description: "Guia do utilizador do SafeKit 8.2: arquiteturas, instalação, testes, administração, resolução de problemas, suporte e linha de comandos para clusters Windows e Linux."
category: "resources"
lang: "pt-pt"
layout: userguide
schemaType: "TechArticle"
topics: "Visão geral técnica, Instalação, A consola web do SafeKit, Testes, Administração do módulo mirror, Administração do módulo farm, Resolução de problemas, Suporte do SafeKit, Interface de linha de comandos, Administração e configuração avançadas, Proteção do serviço web do SafeKit, Cluster.xml para a configuração do cluster SafeKit, Userconfig.xml para a configuração de um módulo de aplicação, Scripts para a configuração de um módulo de aplicação, Exemplos de configurações de módulos de aplicação, Cluster SafeKit na cloud, Software de terceiros"
hashpart: "Archi, Install, Webconsole, Tests, Mirroradmin, Farmadmin, Troubleshooting, Evidiansupport, Command, Advancedadmin, Https, Cluster, Userconfig, Userscripts, Examples, Cloud, Thirdparty"
image: "/images/en/safekit-user-guide.jpg"
display_image: "/images/en/safekit-user-guide.webp"
image_alt: "Guia do utilizador SafeKit: manual técnico sobre instalação, configuração, administração de clusters mirror e farm e linha de comandos"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# Guia do utilizador SafeKit 8.2 {#safekit-82-user-guide}

<div class="hero">

<div class="hero-copy">

Guia do utilizador do SafeKit 8.2: arquiteturas, instalação, testes, administração, resolução de problemas, suporte e linha de comandos para clusters Windows e Linux.

</div>

![Guia do utilizador SafeKit: manual técnico sobre instalação, configuração, administração de clusters mirror e farm e linha de comandos](/images/en/safekit-user-guide.webp)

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