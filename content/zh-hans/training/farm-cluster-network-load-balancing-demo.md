---
title: "SafeKit farm 集群：负载均衡演示"
canonical: "https://safekit.eviden.com/zh-hans/training/farm-cluster-network-load-balancing-demo/"
description: "了解 SafeKit 如何通过网络负载均衡和自动故障切换实现 farm 集群。"
category: "training"
lang: "zh-hans"
topics: "观看视频, 概述, 您将学到什么, 视频章节, 下载资料, 相关页面"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/XSMV_eM-jgk/maxresdefault.jpg"
image_alt: "SafeKit farm 集群：网络负载均衡演示"
schemaType: "TechArticle"
trainingui:
  duration: "时长"
  language: "语言"
  subtitles: "字幕"
  video_language: "英语"
  part_of: "本视频属于 SafeKit 免费在线培训与认证"
  part_of_link: "SafeKit 免费在线培训与认证"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit：部署高可用 farm 集群"
    description: "了解 SafeKit 如何通过网络负载均衡和自动故障切换实现 farm 集群。"
    uploadDate: "2026-02-26T00:00:00+01:00"
    duration: 304
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "2 个运行 Apache 的节点"
        start: 0
      - name: "配置集群和 farm.safe 模块"
        start: 12
      - name: "启动并测试网络负载均衡、崩溃时的故障切换"
        start: 153
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
---

# SafeKit farm 集群：网络负载均衡演示 {#farm-cluster-network-load-balancing-demo}

了解 SafeKit 如何通过网络负载均衡和自动故障切换实现 farm 集群。

## 观看视频 {#watch-the-video}

{{< safekit-video >}}

## 概述 {#overview}

该场景使用两个运行 Apache Web 服务器的节点。您需要配置集群和 farm.safe 模块，然后启动模块并检查网络流量如何在节点之间分配。最后一个章节测试节点崩溃时的故障切换：剩余节点继续处理请求。

本视频分为 3 个章节：2 个运行 Apache 的节点、配置集群和 farm.safe 模块、启动并测试网络负载均衡、崩溃时的故障切换。

视频中使用的演示视频可在下方下载。如需深入了解，请查看本页末尾的相关页面，或在 SafeKit 培训平台上完成免费测验。

## 您将学到什么 {#what-you-will-learn}

- 如何配置集群和 farm.safe 模块
- 网络负载均衡如何分配流量
- 如何测试崩溃时的故障切换

## 视频章节 {#chapters}

点击某个章节，即可在 YouTube 上从该时间点打开视频。

{{< safekit-video-chapters >}}

## 下载资料 {#download}

- [演示视频 (mp4)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/safekit-farm-demo.mp4>)
- [SafeKit 培训平台，含测验和免费认证](<https://training.my.evidian.com/>)

## 相关页面 {#related}

- [SafeKit farm 集群：网络负载均衡与故障转移](/zh-hans/architectures/network-load-balancing-cluster/)
- [面向 Apache 的内置负载均衡与故障转移](/zh-hans/solutions/apache-load-balancing-failover-2/)
- [测试 SafeKit farm 集群的虚拟 IP 地址](/zh-hans/best-practises/test-load-balancing-vip-farm/)
- [所有 SafeKit 培训视频](/zh-hans/training/)

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}
