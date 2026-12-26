---
title: "SafeKit farm 模块:网络负载均衡与故障切换"
canonical: "https://safekit.eviden.com/zh-hans/training/safekit-farm-module/"
description: "详解 SafeKit farm 模块:网络负载均衡、故障切换、重启脚本和内部参数。"
category: "training"
lang: "zh-hans"
topics: "观看视频, 概述, 您将学到什么, 视频章节, 下载资料, 相关页面"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/tFYXIa_KRHc/maxresdefault.jpg"
image_alt: "SafeKit farm 模块:网络负载均衡与故障切换"
schemaType: "TechArticle"
trainingui:
  duration: "时长"
  language: "语言"
  subtitles: "字幕"
  video_language: "英语"
  part_of: "本视频属于 SafeKit 免费在线培训与认证"
  part_of_link: "SafeKit 免费在线培训与认证"
videos:
  - id: "tFYXIa_KRHc"
    name: "SafeKit farm 模块:网络负载均衡与故障切换"
    description: "详解 SafeKit farm 模块:网络负载均衡、故障切换、重启脚本和内部参数。"
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 977
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "概述"
        start: 0
      - name: "userconfig.xml 概述"
        start: 125
      - name: "Farm heartbeat (<farm>)"
        start: 161
      - name: "虚拟 IP 地址和负载均衡规则 (<vip>)"
        start: 195
      - name: "start_both / stop_both 脚本"
        start: 558
      - name: "Farm 状态转换"
        start: 715
---

# SafeKit farm 模块:网络负载均衡与故障切换 {#safekit-farm-module}

详解 SafeKit farm 模块:网络负载均衡、故障切换、重启脚本和内部参数。

## 观看视频 {#watch-the-video}

{{< safekit-video >}}

## 概述 {#overview}

详解 SafeKit farm 模块:网络负载均衡、故障切换、重启脚本和内部参数。

本视频面向需要自行配置 farm 模块的用户,进行深入讲解。内容涵盖 farm 模块的 userconfig.xml 文件:farm heartbeat、虚拟 IP 地址和负载均衡规则,然后是 start_both 和 stop_both 重启脚本以及 farm 状态转换。建议具备 Web 控制台的基础知识。

本视频分为 6 个章节:概述、userconfig.xml 概述、Farm heartbeat (&lt;farm&gt;)、虚拟 IP 地址和负载均衡规则 (&lt;vip&gt;)、start_both / stop_both 脚本、Farm 状态转换。

视频时长 16:17,语言为英语。视频中使用的 PowerPoint 幻灯片可在下方下载。如需深入了解,请查看本页末尾的相关页面,或在 SafeKit 培训平台上完成免费测验。

## 您将学到什么 {#what-you-will-learn}

- farm 模块 userconfig.xml 的结构
- 如何配置 farm heartbeat
- 如何配置虚拟 IP 地址和负载均衡规则
- farm 状态转换

## 视频章节 {#chapters}

点击某个章节,即可在 YouTube 上从该时间点打开视频。

{{< safekit-video-chapters >}}

## 下载资料 {#download}

- [PowerPoint 幻灯片 (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/7-farm-module-en.pptx>)
- [SafeKit 培训平台,含测验和免费认证](<https://training.my.evidian.com/>)

## 相关页面 {#related}

- [SafeKit farm 集群：网络负载均衡与故障转移](/zh-hans/architectures/network-load-balancing-cluster/)
- [集群中的虚拟 IP 地址如何工作？](/zh-hans/best-practises/how-a-virtual-ip-address-works/)
- [测试 SafeKit farm 集群的虚拟 IP 地址](/zh-hans/best-practises/test-load-balancing-vip-farm/)
- [所有 SafeKit 培训视频](/zh-hans/training/)

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}
