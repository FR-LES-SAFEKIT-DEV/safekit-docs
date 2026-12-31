---
title: "Microsoft NLB 负载均衡与 SafeKit 替代方案"
canonical: "https://safekit.eviden.com/zh-hans/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
aliases:
  - "/high-availability-software-for-application-clustering/microsoft-nlb-vmware-multicast-unicast-alternative/"
  - "/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Microsoft NLB 已弃用：SafeKit 与 SLB、HAProxy、NGINX、Keepalived 和硬件负载均衡器的比较，无需交换机设置。"
category: "best-practises"
lang: "zh-hans"
topics: "Microsoft NLB 组播模式, Microsoft NLB IGMP 组播, Microsoft NLB 单播模式, SafeKit 替代方案, 负载均衡解决方案比较, 适用于 Windows 的 SafeKit farm 集群如何工作？, FAQ：Microsoft NLB 的替代方案"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, load-balancing-solutions-compared, safekit-farm-cluster, faq-microsoft-nlb-alternatives"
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
schemaFaq: [{"question": "Microsoft NLB 已弃用：有哪些替代方案？", "answer": "**Microsoft 建议使用软件负载均衡器（SLB），但它需要软件定义网络（SDN）基础结构**。NLB 在 Windows Server 中已弃用：它仍随系统提供并受支持，但已不再开发，并可能在将来的版本中删除。其他替代方案会在服务器前面放置专用的负载均衡层：HAProxy 或 NGINX 反向代理或 Linux Virtual Server（配合 Keepalived 管理虚拟 IP 地址）、硬件负载均衡器或云负载均衡器。SafeKit 保留了 NLB 的架构：应用程序服务器上的网络过滤器分担虚拟 IP 地址的流量，无需额外的负载均衡服务器，并且在同一第 2 层网络和 IP 子网内无需对交换机或路由器进行特殊配置。SafeKit 可在 Windows 和 Linux 上运行，并且在检测到故障时还会重新启动应用程序。"}]
schemaMentions: [{"name": "Microsoft Network Load Balancing", "maker": "Microsoft"}, {"name": "Microsoft Software Load Balancer", "maker": "Microsoft"}, {"name": "HAProxy", "maker": "HAProxy Technologies"}, {"name": "Keepalived", "maker": "Keepalived project"}, {"name": "NGINX", "maker": "F5"}, {"name": "F5 BIG-IP", "maker": "F5", "type": "Product"}, {"name": "NetScaler ADC", "maker": "Cloud Software Group", "type": "Product"}, {"name": "Progress Kemp LoadMaster", "maker": "Progress Software", "type": "Product"}, {"name": "Azure Load Balancer", "maker": "Microsoft"}, {"name": "AWS Network Load Balancer", "maker": "Amazon Web Services"}]
---

# Microsoft NLB 负载均衡与 SafeKit 替代方案 {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

Microsoft NLB 负载均衡可能需要特殊配置交换机或路由器。SafeKit 在同一二层网络和 IP 子网内无需此类配置。与 Microsoft NLB 一样，使用 SafeKit 时由应用程序服务器本身分担虚拟 IP 地址的流量：无需额外的负载均衡服务器。

</div>

![Microsoft NLB 需要网络管理员配置路由器，而 SafeKit 农场集群无需网络配置即可将流量分配到三台服务器](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Microsoft NLB 网络配置要求与同一二层网络内的 SafeKit 负载均衡对比](/images/zh-hans/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing（NLB）通过共享虚拟 IP 地址在 Windows 服务器之间分配传入流量。它支持三种工作模式：**单播**、**组播**和 **IGMP 组播**。无论使用物理服务器还是虚拟服务器，每种模式都有不同的网络要求。根据模式和网络基础设施的不同，NLB 需要对交换机或路由器进行特殊配置。相比之下，只要所有集群服务器位于同一二层网络和 IP 子网，SafeKit 就无需对交换机或路由器进行特殊配置。

Microsoft 已不再开发 NLB：[Windows Server 中已删除或不再开发的功能](<https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server>)将 NLB 列为已弃用功能，并建议使用面向软件定义网络（SDN）的软件负载均衡器（SLB）作为替代方案。已弃用的功能仍随 Windows Server 提供并受支持，但可能会在将来的版本中删除。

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

## 负载均衡解决方案比较 {#load-balancing-solutions-compared}

Microsoft NLB 和 SafeKit 在应用程序服务器本身上分担负载。其他解决方案则在应用程序服务器前面使用专用的负载均衡层：

| 解决方案 | 架构 | 主要要求 |
|---|---|---|
| Microsoft Network Load Balancing（NLB） | 每台应用程序服务器上的网络过滤器，仅限 Windows | 根据模式需要设置交换机或路由器：静态 ARP 和 MAC 转发条目、IGMP 侦听或单播泛洪。在 Windows Server 中已弃用 |
| SafeKit farm 集群 | 每台应用程序服务器上的网络过滤器，支持 Windows 和 Linux | 服务器位于同一第 2 层网络和 IP 子网，无需对交换机或路由器进行特殊配置 |
| Microsoft Software Load Balancer（SLB） | 多路复用器（MUX）虚拟机接收虚拟 IP 地址的流量 | 带有 Network Controller 的 SDN 基础结构，以及通过 BGP 从 MUX 学习虚拟 IP 地址的路由器 |
| HAProxy 或 NGINX 配合 Keepalived | 位于应用程序服务器前面的反向代理服务器 | 通常需要两台额外的负载均衡服务器。Keepalived（VRRP）在它们之间迁移虚拟 IP 地址 |
| Linux Virtual Server（LVS/IPVS）配合 Keepalived | 在调度服务器的 Linux 内核中进行第 4 层负载均衡 | 通常需要两台调度服务器，并使用 Keepalived（VRRP）管理虚拟 IP 地址 |
| F5 BIG-IP、NetScaler ADC 或 Kemp LoadMaster 等硬件负载均衡器 | 专用设备，通常成对冗余部署 | 请参阅[软件集群与硬件集群对比](</zh-hans/best-practises/clustering-software-vs-hardware-clustering/>) |
| Azure Load Balancer 或 AWS Network Load Balancer 等云负载均衡器 | 云提供商的托管服务 | 仅在相应的云平台上可用 |


{{%  insert-safekit-farm-zh-hans app="Windows"  %}}

## FAQ：Microsoft NLB 的替代方案 {#faq-microsoft-nlb-alternatives}

### Microsoft NLB 已弃用：有哪些替代方案？ {#microsoft-nlb-is-deprecated-what-are-the-alternatives}

**Microsoft 建议使用软件负载均衡器（SLB），但它需要软件定义网络（SDN）基础结构**。NLB 在 Windows Server 中已弃用：它仍随系统提供并受支持，但已不再开发，并可能在将来的版本中删除。其他替代方案会在服务器前面放置专用的负载均衡层：HAProxy 或 NGINX 反向代理或 Linux Virtual Server（配合 Keepalived 管理虚拟 IP 地址）、硬件负载均衡器或云负载均衡器。SafeKit 保留了 NLB 的架构：应用程序服务器上的网络过滤器分担虚拟 IP 地址的流量，无需额外的负载均衡服务器，并且在同一第 2 层网络和 IP 子网内无需对交换机或路由器进行特殊配置。SafeKit 可在 Windows 和 Linux 上运行，并且在检测到故障时还会重新启动应用程序。

Microsoft、Windows Server 和 Azure 是 Microsoft Corporation 的商标。HAProxy 是 HAProxy Technologies, LLC 的商标。F5、BIG-IP 和 NGINX 是 F5, Inc. 的商标。NetScaler 是 Cloud Software Group, Inc. 的商标。Progress、Kemp 和 LoadMaster 是 Progress Software Corporation 的商标。AWS 是 Amazon.com, Inc. 或其附属公司的商标。

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}