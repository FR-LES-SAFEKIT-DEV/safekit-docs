---
title: "Microsoft NLB 负载均衡与 SafeKit 替代方案"
canonical: "https://safekit.eviden.com/zh-hans/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Microsoft NLB 负载均衡可能需要特殊配置交换机或路由器。SafeKit 在同一二层网络和 IP 子网内无需此类配置。"
category: "best-practises"
lang: "zh-hans"
topics: "Microsoft NLB 组播模式, Microsoft NLB IGMP 组播, Microsoft NLB 单播模式, SafeKit 替代方案, 适用于 Windows 的 SafeKit farm 集群如何工作？"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, safekit-farm-cluster"
image: "/images/en/safekit-microsoft-nlb-alternative.jpg"
display_image: "/images/en/safekit-microsoft-nlb-alternative.webp"
image_alt: "Microsoft NLB 需要网络管理员配置路由器，而 SafeKit 农场集群无需网络配置即可将流量分配到三台服务器"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Microsoft NLB 负载均衡与 SafeKit 替代方案 {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

Microsoft NLB 负载均衡可能需要特殊配置交换机或路由器。SafeKit 在同一二层网络和 IP 子网内无需此类配置。

</div>

![Microsoft NLB 需要网络管理员配置路由器，而 SafeKit 农场集群无需网络配置即可将流量分配到三台服务器](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Microsoft NLB 网络配置要求与同一二层网络内的 SafeKit 负载均衡对比](/images/zh-hans/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing（NLB）通过共享虚拟 IP 地址在 Windows 服务器之间分配传入流量。它支持三种工作模式：**单播**、**组播**和 **IGMP 组播**。无论使用物理服务器还是虚拟服务器，每种模式都有不同的网络要求。根据模式和网络基础设施的不同，NLB 需要对交换机或路由器进行特殊配置。相比之下，只要所有集群服务器位于同一二层网络和 IP 子网，SafeKit 就无需对交换机或路由器进行特殊配置。

## Microsoft NLB 组播模式 {#microsoft-nlb-multicast-mode}

在组播模式下，NLB 将集群的虚拟 IP 地址关联到一个组播 MAC 地址。每台服务器保留其自身网络适配器的 MAC 地址。

必须配置网络基础设施，以便将流量传送到每个集群节点：

  * **静态 ARP 条目：** 在负责将流量路由到虚拟 IP 地址的路由器或三层交换机上，将该 IP 地址映射到 NLB 组播 MAC 地址。
  * **静态 MAC 转发条目：** 在交换机上，将组播 MAC 地址映射到通向集群节点的端口。对于虚拟服务器，还应包含相关虚拟化主机的上行链路。

ARP 条目将 IP 地址关联到 MAC 地址；MAC 转发条目将 MAC 地址关联到交换机端口。两者是不同的配置。如果配置不当，交换机可能将流量泛洪到不必要的端口，或丢弃数据包。

## Microsoft NLB IGMP 组播 {#microsoft-nlb-igmp-multicast-mode}

在 IGMP 组播模式下，NLB 节点通告其组播组成员身份。支持 <strong>IGMP 侦听（IGMP snooping）</strong>的交换机可以利用这些通告识别需要接收集群流量的端口，而不必依赖手动配置的静态 MAC 转发条目。

此模式需要兼容的网络设备和正确配置的 IGMP 环境。它不会自动消除所有 ARP 或路由要求：请查阅交换机和路由器厂商的指南。

## Microsoft NLB 单播模式 {#microsoft-nlb-unicast-mode}

在单播模式下，NLB 将每个面向集群的网络适配器的 MAC 地址替换为集群共用的 MAC 地址。

此模式配置简单，但交换机无法以通常的方式为集群流量学习唯一的目标端口。因此，它们可能将流量转发到多个端口。这种**单播泛洪**可能占用集群之外的带宽。专用 VLAN 可以限制其影响。

在虚拟环境中，虚拟交换机也必须支持 NLB 所需的 MAC 地址行为。附加设置取决于虚拟机监控程序；例如，Hyper-V 在此配置中需要启用 MAC 地址欺骗。

有关三种模式的要求，请参阅 Microsoft 文档[配置网络基础设施以支持 NLB 工作模式](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-network-to-support-nlb-operation-mode>)。

## SafeKit 替代方案 {#alternative-with-safekit}

SafeKit 通过[虚拟 IP 地址](</zh-hans/best-practises/how-a-virtual-ip-address-works/>)提供基于软件的网络负载均衡和自动故障转移。应用程序在多台服务器上运行，这些服务器上的网络过滤器负责分配传入连接。

与 Microsoft NLB 组播模式不同，SafeKit 不需要为集群配置组播或静态 ARP 条目。这简化了在受支持的物理和虚拟基础设施上的部署。

SafeKit 要求所有集群服务器位于同一二层网络和 IP 子网内：可以使用 LAN，也可以使用跨远程站点扩展的 VLAN。它无需对交换机或路由器进行特殊配置。

请参阅[测试 SafeKit farm 集群的虚拟 IP 地址](</zh-hans/best-practises/test-load-balancing-vip-farm/>)，验证连接分配以及分发服务器变更时虚拟 IP 的流量重定向。

{{%  insert-safekit-farm-zh-hans app="Windows"  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}