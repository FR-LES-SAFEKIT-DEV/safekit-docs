---
title: "SafeKit 8.2 用户指南"
canonical: "https://safekit.eviden.com/zh-hans/resources/safekit-user-guide-82/"
description: "SafeKit 8.2 用户指南：Windows 和 Linux 集群的架构、安装、测试、管理、故障排除、支持和命令行。"
category: "resources"
lang: "zh-hans"
layout: userguide
schemaType: "TechArticle"
topics: "技术概述、安装、SafeKit Web 控制台、测试、mirror 模块管理、farm 模块管理、故障排除、SafeKit 支持、命令行界面、高级管理与设置、保护 SafeKit Web 服务、用于 SafeKit 集群配置的 cluster.xml、用于应用模块配置的 userconfig.xml、用于应用模块配置的脚本、应用模块配置示例、云中的 SafeKit 集群、第三方软件"
hashpart: "Archi, Install, Webconsole, Tests, Mirroradmin, Farmadmin, Troubleshooting, Evidiansupport, Command, Advancedadmin, Https, Cluster, Userconfig, Userscripts, Examples, Cloud, Thirdparty"
image: "/images/en/safekit-user-guide.jpg"
display_image: "/images/en/safekit-user-guide.webp"
image_alt: "SafeKit 用户指南：涵盖安装、配置、镜像和农场集群管理以及命令行的技术手册"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
---

# SafeKit 8.2 用户指南 {#safekit-82-user-guide}

<div class="hero">

<div class="hero-copy">

SafeKit 8.2 用户指南：Windows 和 Linux 集群的架构、安装、测试、管理、故障排除、支持和命令行。

</div>

![SafeKit 用户指南：涵盖安装、配置、镜像和农场集群管理以及命令行的技术手册](/images/en/safekit-user-guide.webp)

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