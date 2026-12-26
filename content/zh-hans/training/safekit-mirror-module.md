---
title: "SafeKit mirror 模块:userconfig.xml 与脚本"
canonical: "https://safekit.eviden.com/zh-hans/training/safekit-mirror-module/"
description: "详解 SafeKit mirror 模块:重启脚本、userconfig.xml 中的内部参数以及运行机制。"
category: "training"
lang: "zh-hans"
topics: "观看视频, 概述, 您将学到什么, 视频章节, 下载资料, 相关页面"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/SmWwVUYsx9Q/maxresdefault.jpg"
image_alt: "SafeKit mirror 模块:userconfig.xml 与脚本"
schemaType: "TechArticle"
trainingui:
  duration: "时长"
  language: "语言"
  subtitles: "字幕"
  video_language: "英语"
  part_of: "本视频属于 SafeKit 免费在线培训与认证"
  part_of_link: "SafeKit 免费在线培训与认证"
videos:
  - id: "SmWwVUYsx9Q"
    name: "SafeKit mirror 模块"
    description: "详解 SafeKit mirror 模块:重启脚本、userconfig.xml 中的内部参数以及运行机制。"
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 1614
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "概述"
        start: 0
      - name: "userconfig.xml 概述"
        start: 179
      - name: "Heartbeat (<hearbeat>)"
        start: 217
      - name: "虚拟 IP 地址 (<vip>)"
        start: 292
      - name: "实时文件复制 (<rfs>)"
        start: 583
      - name: "实时文件复制如何工作?"
        start: 738
      - name: "start_prim / stop_prim 脚本"
        start: 965
      - name: "Mirror 状态转换"
        start: 1146
---

# SafeKit mirror 模块:userconfig.xml 与脚本 {#safekit-mirror-module}

详解 SafeKit mirror 模块:重启脚本、userconfig.xml 中的内部参数以及运行机制。

## 观看视频 {#watch-the-video}

{{< safekit-video >}}

## 概述 {#overview}

详解 SafeKit mirror 模块:重启脚本、userconfig.xml 中的内部参数以及运行机制。

本视频面向需要自行配置模块的用户,进行深入讲解。内容涵盖 mirror 模块的 userconfig.xml 文件:heartbeat、虚拟 IP 地址、实时文件复制及其工作原理,然后是 start_prim 和 stop_prim 重启脚本以及 mirror 状态转换。建议具备 Web 控制台的基础知识。

本视频分为 8 个章节:概述、userconfig.xml 概述、Heartbeat (&lt;hearbeat&gt;)、虚拟 IP 地址 (&lt;vip&gt;)、实时文件复制 (&lt;rfs&gt;)、实时文件复制如何工作?、start_prim / stop_prim 脚本、Mirror 状态转换。

视频时长 26:54,语言为英语。视频中使用的 PowerPoint 幻灯片可在下方下载。如需深入了解,请查看本页末尾的相关页面,或在 SafeKit 培训平台上完成免费测验。

## 您将学到什么 {#what-you-will-learn}

- mirror 模块 userconfig.xml 的结构
- 如何配置 heartbeat、虚拟 IP 地址和实时文件复制
- start_prim 和 stop_prim 脚本的工作方式
- mirror 状态转换

## 视频章节 {#chapters}

点击某个章节,即可在 YouTube 上从该时间点打开视频。

{{< safekit-video-chapters >}}

## 下载资料 {#download}

- [PowerPoint 幻灯片 (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/6-mirror-module-en.pptx>)
- [SafeKit 培训平台,含测验和免费认证](<https://training.my.evidian.com/>)

## 相关页面 {#related}

- [SafeKit mirror 集群：实时复制与故障转移](/zh-hans/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
- [集群中的虚拟 IP 地址如何工作？](/zh-hans/best-practises/how-a-virtual-ip-address-works/)
- [测试 SafeKit mirror 集群的虚拟 IP 地址](/zh-hans/best-practises/test-primary-backup-vip-mirror/)
- [所有 SafeKit 培训视频](/zh-hans/training/)

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}
