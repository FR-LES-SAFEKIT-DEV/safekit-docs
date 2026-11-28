---
title: "Guía del usuario de SafeKit 8.2"
canonical: "https://safekit.eviden.com/es/resources/safekit-user-guide-82/"
description: "Guía de usuario de SafeKit 8.2: arquitecturas, instalación, pruebas, administración, resolución de problemas, soporte y línea de comandos para clústeres Windows y Linux."
category: "resources"
lang: "es"
layout: userguide
schemaType: "TechArticle"
topics: "Descripción técnica, Instalación, La consola web de SafeKit, Pruebas, Administración del módulo mirror, Administración del módulo farm, Resolución de problemas, Soporte de SafeKit, Interfaz de línea de comandos, Administración y configuración avanzadas, Protección del servicio web de SafeKit, Cluster.xml para la configuración del clúster SafeKit, Userconfig.xml para la configuración de un módulo de aplicación, Scripts para la configuración de un módulo de aplicación, Ejemplos de configuraciones de módulos de aplicación, Clúster SafeKit en la nube, Software de terceros"
hashpart: "Archi, Install, Webconsole, Tests, Mirroradmin, Farmadmin, Troubleshooting, Evidiansupport, Command, Advancedadmin, Https, Cluster, Userconfig, Userscripts, Examples, Cloud, Thirdparty"
image: "/wp-content/uploads/2026/04/safekit-icon-512x512-1.png"
---

# Guía del usuario de SafeKit 8.2 {#safekit-82-user-guide}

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