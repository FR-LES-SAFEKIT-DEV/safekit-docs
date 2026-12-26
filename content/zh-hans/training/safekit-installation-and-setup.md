---
title: "SafeKit 安装与设置"
canonical: "https://safekit.eviden.com/zh-hans/training/safekit-installation-and-setup/"
description: "SafeKit 的安装:软件包安装、集群中节点的配置以及升级流程。"
category: "training"
lang: "zh-hans"
topics: "观看视频, 概述, 您将学到什么, 视频章节, 下载资料, 相关页面"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/iP8sd28GBnM/maxresdefault.jpg"
image_alt: "SafeKit 安装与设置"
schemaType: "TechArticle"
trainingui:
  duration: "时长"
  language: "语言"
  subtitles: "字幕"
  video_language: "英语"
  part_of: "本视频属于 SafeKit 免费在线培训与认证"
  part_of_link: "SafeKit 免费在线培训与认证"
videos:
  - id: "iP8sd28GBnM"
    name: "SafeKit 安装"
    description: "SafeKit 的安装:软件包安装、集群中节点的配置以及升级流程。"
    uploadDate: "2026-02-28T00:00:00+01:00"
    duration: 865
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "概述"
        start: 0
      - name: "先决条件"
        start: 47
      - name: "安装 SafeKit 软件包"
        start: 223
      - name: "配置 SafeKit 节点"
        start: 363
      - name: "升级"
        start: 647
---

# SafeKit 安装与设置 {#safekit-installation-and-setup}

SafeKit 的安装:软件包安装、集群中节点的配置以及升级流程。

## 观看视频 {#watch-the-video}

{{< safekit-video >}}

## 概述 {#overview}

SafeKit 安装在两个节点上,节点可以是运行 Windows 或 Linux 的虚拟机或物理服务器。本视频涵盖整个流程,从先决条件到现有集群的升级。

**在 Windows 上**,运行安装程序,选择 **Set console credentials and firewall rules now**,然后为 SafeKit 控制台的 **admin** 用户设置密码。所有节点上的密码必须相同。默认安装目录为 `C:/safekit/`:请将该目录以及所有被复制的文件夹排除在杀毒软件扫描之外。

**在 Linux 上**,下载 `safekit_xx.bin` 软件包并执行,以解压 rpm 和 `safekitinstall` 脚本,然后执行 `safekitinstall`。对自动防火墙配置回答 **yes**,并为 Web 控制台和默认用户 **admin** 设置密码,同样要求所有节点一致。

安装包适用于 Windows Intel 64 位(EXE 和 MSI)、Linux Intel 64 位和 Linux ARM 64 位。免费版包含 SafeKit 的所有功能,试用结束时无需卸载软件包即可激活永久许可证密钥。

- 支持的操作系统版本:[待补充]
- 节点之间需要开放的网络端口:[待补充]
- 安装所需的管理员权限:[待补充]

视频结束时,节点已在 SafeKit 集群中完成配置,您也将掌握如何升级 SafeKit。若要安装特定应用,请参阅[快速安装指南](/zh-hans/quick-install/)。

## 您将学到什么 {#what-you-will-learn}

- 安装前需要检查的先决条件
- 如何安装 SafeKit 软件包
- 如何配置 SafeKit 节点
- 如何升级 SafeKit

## 视频章节 {#chapters}

点击某个章节,即可在 YouTube 上从该时间点打开视频。

{{< safekit-video-chapters >}}

## 下载资料 {#download}

- [PowerPoint 幻灯片 (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/3-install-setup-en.pptx>)
- [SafeKit 培训平台,含测验和免费认证](<https://training.my.evidian.com/>)

## 相关页面 {#related}

- [SafeKit 快速安装指南](/zh-hans/quick-install/)
- [安装 SafeKit：Windows 高可用（mirror.safe）](/zh-hans/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
- [安装 SafeKit：Linux 高可用（mirror.safe）](/zh-hans/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
- [SafeKit 8.2 用户指南](/zh-hans/resources/safekit-user-guide-82/)
- [SafeKit 免费试用](/zh-hans/resources/safekit-free-trial/)
- [所有 SafeKit 培训视频](/zh-hans/training/)

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}
