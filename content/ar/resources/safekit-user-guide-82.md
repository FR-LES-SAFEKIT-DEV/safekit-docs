---
title: "دليل مستخدم SafeKit 8.2"
canonical: "https://safekit.eviden.com/ar/resources/safekit-user-guide-82/"
description: "دليل مستخدم SafeKit 8.2: البنيات، والتثبيت، والاختبارات، والإدارة، واستكشاف الأخطاء، والدعم، وسطر الأوامر لمجموعات Windows و Linux."
category: "resources"
lang: "ar"
layout: userguide
schemaType: "TechArticle"
topics: "نظرة عامة تقنية، التثبيت، وحدة تحكم الويب في SafeKit، الاختبارات، إدارة وحدة mirror، إدارة وحدة farm، استكشاف الأخطاء وإصلاحها، دعم SafeKit، واجهة سطر الأوامر، الإدارة والإعداد المتقدمان، تأمين خدمة الويب في SafeKit، ملف Cluster.xml لتكوين مجموعة SafeKit، ملف Userconfig.xml لتكوين وحدة تطبيق، البرامج النصية لتكوين وحدة تطبيق، أمثلة على تكوينات وحدات التطبيقات، مجموعة SafeKit في السحابة، برامج الجهات الخارجية"
hashpart: "Archi, Install, Webconsole, Tests, Mirroradmin, Farmadmin, Troubleshooting, Evidiansupport, Command, Advancedadmin, Https, Cluster, Userconfig, Userscripts, Examples, Cloud, Thirdparty"
image: "/images/en/safekit-user-guide.jpg"
display_image: "/images/en/safekit-user-guide.webp"
image_alt: "دليل مستخدم SafeKit: دليل تقني يشمل التثبيت والتهيئة وإدارة عنقودي mirror وfarm وسطر الأوامر"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# دليل مستخدم SafeKit 8.2 {#safekit-82-user-guide}

<div class="hero">

<div class="hero-copy">

دليل مستخدم SafeKit 8.2: البنيات، والتثبيت، والاختبارات، والإدارة، واستكشاف الأخطاء، والدعم، وسطر الأوامر لمجموعات Windows و Linux.

</div>

![دليل مستخدم SafeKit: دليل تقني يشمل التثبيت والتهيئة وإدارة عنقودي mirror وfarm وسطر الأوامر](/images/en/safekit-user-guide.webp)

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