---
title: "SafeKit checker:故障检测与重启"
canonical: "https://safekit.eviden.com/zh-hans/training/safekit-checkers/"
description: "SafeKit checker 同时适用于 mirror 和 farm 模块,包括重启 checker。"
category: "training"
lang: "zh-hans"
topics: "观看视频, 概述, 您将学到什么, 视频章节, 下载资料, 相关页面"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/Ru-YyPmIQa0/maxresdefault.jpg"
image_alt: "SafeKit checker:故障检测与重启"
schemaType: "TechArticle"
trainingui:
  duration: "时长"
  language: "语言"
  subtitles: "字幕"
  video_language: "英语"
  part_of: "本视频属于 SafeKit 免费在线培训与认证"
  part_of_link: "SafeKit 免费在线培训与认证"
videos:
  - id: "Ru-YyPmIQa0"
    name: "SafeKit checker"
    description: "SafeKit checker 同时适用于 mirror 和 farm 模块,包括重启 checker。"
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 1234
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "概述"
        start: 0
      - name: "进程和服务监控 checker (<errd>)"
        start: 248
      - name: "网络接口和虚拟 IP checker (<intf> 和 <ip>)"
        start: 418
      - name: "基于用户脚本的自定义 checker (<custom>)"
        start: 491
      - name: "网络隔离时的 split brain checker (<splitbrain>)"
        start: 638
      - name: "<tcp>、<ping>、<module> checker"
        start: 774
      - name: "借助 checker 实现的模块状态转换"
        start: 998
---

# SafeKit checker:故障检测与重启 {#safekit-checkers}

SafeKit checker 同时适用于 mirror 和 farm 模块,包括重启 checker。

## 观看视频 {#watch-the-video}

{{< safekit-video >}}

## 概述 {#overview}

SafeKit checker 同时适用于 mirror 和 farm 模块,包括重启 checker。

Checker 是模块中负责检测故障并决定重启或故障切换的部分。本视频介绍用于进程和服务的 errd checker、接口和虚拟 IP 地址 checker、基于用户脚本的自定义 checker、网络隔离时使用的 split brain checker、tcp、ping 和 module checker,以及模块状态如何随 checker 变化。

本视频分为 7 个章节:概述、进程和服务监控 checker (&lt;errd&gt;)、网络接口和虚拟 IP checker (&lt;intf&gt; 和 &lt;ip&gt;)、基于用户脚本的自定义 checker (&lt;custom&gt;)、网络隔离时的 split brain checker (&lt;splitbrain&gt;)、&lt;tcp&gt;、&lt;ping&gt;、&lt;module&gt; checker、借助 checker 实现的模块状态转换。

视频时长 20:34,语言为英语。视频中使用的 PowerPoint 幻灯片可在下方下载。如需深入了解,请查看本页末尾的相关页面,或在 SafeKit 培训平台上完成免费测验。

## 您将学到什么 {#what-you-will-learn}

- 如何使用 errd checker 监控进程和服务
- 如何检查网络接口和虚拟 IP 地址
- 如何编写自定义 checker 并使用 split brain checker
- 模块状态如何随 checker 变化

## 视频章节 {#chapters}

点击某个章节,即可在 YouTube 上从该时间点打开视频。

{{< safekit-video-chapters >}}

## 下载资料 {#download}

- [PowerPoint 幻灯片 (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/8-checkers-en.pptx>)
- [SafeKit 培训平台,含测验和免费认证](<https://training.my.evidian.com/>)

## 相关页面 {#related}

- [集群中的心跳、故障转移与仲裁](/zh-hans/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
- [集群中的断电与网络隔离](/zh-hans/best-practises/power-outage-and-network-isolation-in-a-cluster/)
- [所有 SafeKit 培训视频](/zh-hans/training/)

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}
