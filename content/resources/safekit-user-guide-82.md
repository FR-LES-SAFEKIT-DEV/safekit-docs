---
title: "SafeKit 8.2 user guide"
canonical: "https://safekit.eviden.com/resources/safekit-user-guide-82/"
aliases:
  - "/products/high-availability-software-for-application-clustering/safekit-user-guide-82/"
  - "/products/high-availability-software-for-application-clustering/safekit-user-guide-82//"
  - "/safekit-user-guide-82/"
  - "/solutions/safekit-user-guide-82/"
description: "SafeKit 8.2 user guide: architectures, installation, tests, administration, troubleshooting, support and command line for Windows and Linux clusters."
category: "resources"
lang: "en"
layout: userguide
schemaType: "TechArticle"
topics: "Technical overview, Installation, The SafeKit web console, Tests, Mirror module administration, Farm module administration, Troubleshooting, SafeKit support, Command line interface, Advanced administration and setup, Securing the SafeKit web service, Cluster.xml for the SafeKit cluster configuration, Userconfig.xml for an application module configuration, Scripts for an application module configuration, Examples of application module configurations, SafeKit cluster in the cloud, Third-party software"
hashpart: "Archi, Install, Webconsole, Tests, Mirroradmin, Farmadmin, Troubleshooting, Evidiansupport, Command, Advancedadmin, Https, Cluster, Userconfig, Userscripts, Examples, Cloud, Thirdparty"
image: "/images/en/safekit-user-guide.jpg"
display_image: "/images/en/safekit-user-guide.webp"
image_alt: "SafeKit user's guide: technical manual covering installation, configuration, mirror and farm cluster administration and the command line"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# ![SafeKit user's guide: technical manual covering installation, configuration, mirror and farm cluster administration and the command line](/images/en/safekit-user-guide.webp "w:120") SafeKit 8.2 user guide {#safekit-82-user-guide}

<div class="userguide-container">
  <div class="index-container">
    <iframe id="index-frame" name="index" src="/downloads/version-82/safekituserguidehtml-github/userguide/indexsafekituserguideen.htm"></iframe>
  </div>
  <div class="doc-container">
    <iframe id="doc-frame" name="doc" src="/downloads/version-82/safekituserguidehtml-github/userguide/safekituserguideen.htm"></iframe>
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