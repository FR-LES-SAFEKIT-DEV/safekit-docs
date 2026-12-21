---
title: "如何仅用软件搭建冗余服务器"
canonical: "https://safekit.eviden.com/zh-hans/best-practises/how-to-implement-redundant-servers-with-a-simple-software-windows-linux/"
description: "如何仅用软件实现冗余服务器：SafeKit 在 Windows 和 Linux 上提供实时复制和自动故障转移，无需共享磁盘。"
category: "best-practises"
lang: "zh-hans"
topics: "如何通过实时复制和故障转移实现主动/被动冗余服务器？, 如何使用网络负载均衡和故障转移来实现双活冗余服务器？"
hashpart: "how-to-implement-activepassive-redundant-servers-with-real-time-replication-and-failover, how-to-implement-activeactive-redundant-servers-with-network-load-balancing-and-failover"
translation: "translate_md 2026-11-19.2 | glossaire 2026-11-19.30 | Translation LLM | 54 expressions"
image: "/images/en/safekit-how-to-implement-redundant-servers.jpg"
display_image: "/images/en/safekit-how-to-implement-redundant-servers.webp"
image_alt: "两台冗余服务器由 SafeKit 软件保护，提供实时复制和故障转移"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# 如何仅用软件搭建冗余服务器 {#how-to-set-up-redundant-servers-with-software-only}

<div class="hero">

<div class="hero-copy">

如何仅用软件实现冗余服务器：SafeKit 在 Windows 和 Linux 上提供实时复制和自动故障转移，无需共享磁盘。

</div>

![两台冗余服务器由 SafeKit 软件保护，提供实时复制和故障转移](/images/en/safekit-how-to-implement-redundant-servers.webp)

</div>

![Windows和Linux上的SafeKit冗余服务器：主备模式的复制与故障转移，或双活模式的TCP会话负载均衡](/images/zh-hans/redundant-servers-with-software-only.svg "w:728")

## 如何通过实时复制和故障转移实现主动/被动冗余服务器？ {#how-to-implement-activepassive-redundant-servers-with-real-time-replication-and-failover}

### SafeKit mirror 集群 {#the-safekit-mirror-cluster}

在 mirror 集群中，SafeKit 软件安装在两台服务器上。服务器可以是物理服务器或虚拟服务器。它们运行 Windows 或 Linux，可以在本地或云端。主服务器是活动服务器，运行关键应用程序。辅助服务器是被动冗余服务器，实时接收应用程序对其文件所做的所有更改。客户端连接到[虚拟 IP 地址](</zh-hans/best-practises/how-a-virtual-ip-address-works/#virtual-ip-same-subnet-failover>)。如果主服务器发生故障，SafeKit 会自动在辅助服务器上重新启动关键应用程序。该服务器成为主服务器并接管虚拟 IP 地址。当发生故障的服务器重新启动时，SafeKit 会自动重新同步其数据。然后，该服务器成为辅助状态下的被动冗余服务器。

## 如何使用网络负载均衡和故障转移来实现双活冗余服务器？ {#how-to-implement-activeactive-redundant-servers-with-network-load-balancing-and-failover}

### SafeKit <span class="notranslate farm-term" translate="no">farm</span> 集群 {#the-safekit-farm-cluster}

在 <span class="notranslate farm-term" translate="no">farm</span> 集群中，SafeKit 软件安装在多个冗余服务器上。这些服务器运行 Windows 或 Linux，无论是在本地还是在云端。所有冗余服务器都处于活动状态，运行相同的关键前端应用程序。客户端连接到[虚拟 IP 地址](</zh-hans/best-practises/how-a-virtual-ip-address-works/#vip-load-balancing-same-subnet>)。TCP 会话在所有冗余服务器之间进行负载均衡。如果一台服务器发生故障，SafeKit 会自动重新配置剩余活动服务器之间的 TCP 会话负载均衡。当发生故障的服务器重新启动时，SafeKit 自动将其重新整合为活动冗余服务器。然后，该服务器将接收新的 TCP 会话。


{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}