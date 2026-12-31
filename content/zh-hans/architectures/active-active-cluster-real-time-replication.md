---
title: "具有实时复制的双活集群"
canonical: "https://safekit.eviden.com/zh-hans/architectures/active-active-cluster-real-time-replication/"
aliases:
  - "/active-active-cluster-real-time-replication/"
description: "主动-主动 SafeKit 集群：两台服务器通过多个 mirror 模块、同步复制和相互故障转移进行备份。"
category: "architectures"
lang: "zh-hans"
topics: "具有实时复制功能的双活集群如何工作？"
hashpart: "how-the-active-active-cluster-with-real-time-replication-works"
translation: "translate_md 2026-11-21.1 | glossaire 2026-11-21.9 | Translation LLM | 54 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-active-active-cluster-real-time-replication.jpg"
display_image: "/images/en/safekit-active-active-cluster-real-time-replication.webp"
image_alt: "SafeKit 双活集群：两台服务器各自运行一个应用程序，并通过实时复制实现相互故障转移"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# 具有实时复制的双活集群 {#active-active-cluster-with-real-time-replication}

<div class="hero">

<div class="hero-copy">

双活 SafeKit 集群：两台服务器通过多个 mirror 模块互为备份，在 Windows 和 Linux 上实现同步复制与相互故障转移。

</div>

![SafeKit 双活集群：两台服务器各自运行一个应用程序，并通过实时复制实现相互故障转移](/images/en/safekit-active-active-cluster-real-time-replication.webp)

</div>

## 具有实时复制功能的双活集群如何工作？ {#how-the-active-active-cluster-with-real-time-replication-works}

### 具有实时复制功能的双活集群 {#active--active-cluster-with-real-time-replication}

两台服务器运行应用程序并相互备份。这称为相互故障转移：每台服务器都是另一台服务器的备份。每个应用程序都使用自己的复制文件目录。


![SafeKit 双活集群，支持实时复制](/images/en/safekit-mirror-mirror-300-1.png "w:300")


如果一个双活集群中的一台服务器发生故障，所有应用程序都将在剩余的服务器上运行。当发生故障的服务器重新启动时，每个应用程序将返回其默认的主服务器。

### 它是如何运作的？ {#how-it-works}

要使用 SafeKit 配置双活集群，只需部署两个具有实时复制功能的 mirror 模块。每个 mirror 模块都有自己的配置：虚拟 IP 地址、实时复制目录和重启脚本。

备注：

  * 为了实现应用程序故障转移，必须在每台服务器上安装这两个应用程序（Appli1 和 Appli2）。
  * 此架构不限于两个应用程序。您可以在同样的两台服务器上部署多达 25 个应用程序模块。
  * 每个 mirror 模块都有自己的虚拟 IP 地址、自己的复制文件目录和自己的恢复脚本。


### 为什么双活集群特别适合虚拟机和容器？ {#why-active-active-suits-virtual-machines-and-containers}

双活集群特别适合运行在 Hyper-V 或 KVM 虚拟机中，或运行在 Docker 或 Podman 容器中的应用程序。故障转移后，所有应用程序都在同一台服务器上运行。 由于每个应用程序都隔离在自己的虚拟机或容器中，它们不会相互干扰：不会出现端口、文件、库、版本或系统设置方面的冲突。

适用于这些环境的 SafeKit 解决方案：

  * [Hyper-V 高可用性](</zh-hans/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [KVM 高可用性](</zh-hans/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Docker 高可用性](</zh-hans/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Podman 高可用性](</zh-hans/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


### 双活集群示例 {#example-of-an-active-active-cluster}

[Hyper-V](</zh-hans/solutions/hyper-v-replication-automatic-failover-load-balancing/>)或 [KVM](</zh-hans/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)解决方案是双活集群的一个示例。此解决方案提供虚拟机的复制、自动故障转移和负载均衡。在此集群中，N 个 mirror 模块在两个物理服务器之间复制 N 个虚拟机。

在此配置中，每个 mirror 模块都会复制一台完整的虚拟机，并在发生故障时重新启动它。

这种类型的模块不需要虚拟 IP 地址。当虚拟机在另一台服务器上重新启动时，其自身的 IP 地址会自动随之移动。

在此架构中，关键应用程序安装在虚拟机中。


{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}