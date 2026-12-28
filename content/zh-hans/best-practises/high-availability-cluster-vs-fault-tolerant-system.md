---
title: "SafeKit 与 Stratus：高可用性集群还是容错服务器？"
canonical: "https://safekit.eviden.com/zh-hans/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "SafeKit 与 Stratus ftServer、everRun 和 ztC 的比较：高可用性集群还是容错？比较 RTO、软件故障、升级、站点和成本。"
category: "best-practises"
lang: "zh-hans"
topics: "快速解答：SafeKit 与 Stratus 比较、目录、高可用性和容错性之间有什么区别？、Stratus 容错产品系列、优缺点：SafeKit vs. Stratus vs. VMware FT、何时选择 Stratus，何时选择 SafeKit、常见问题：SafeKit 与 Stratus 比较和容错功能、来源"
hashpart: "quick-answer-safekit-vs-stratus, table-of-contents, what-is-the-difference-between-high-availability-and-fault-tolerance, stratus-product-line, pros-and-cons-of-high-availability-and-fault-tolerance, when-to-choose-stratus-or-safekit, faq-safekit-vs-stratus, sources"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "High availability cluster with failover between two servers versus a fault tolerant system running in lockstep"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Is SafeKit an alternative to Stratus everRun?", "answer": "**Yes, for applications that can restart.** Both run on two standard servers. everRun protects whole virtual machines on its own KVM-based host, with an HA level and a fault-tolerant (FT) level. SafeKit runs on your existing Windows or Linux servers, VMs or cloud instances and protects either the application or the VM, with real-time replication and automatic failover in about one minute."}, {"question": "Does fault tolerance protect against software failures?", "answer": "**Not against failures inside the protected system.** A fault-tolerant server or VM runs the operating system and the application as a single image. It masks hardware failures, but a crash or hang of the application or of the guest operating system occurs in that single image. SafeKit detects application failures with checkers and restarts the application, locally or on the other server, in a separate operating system."}, {"question": "What is the recovery time of SafeKit compared with Stratus?", "answer": "On a hardware failure, a fault-tolerant system has a recovery time (RTO) of zero: the application keeps running. SafeKit restarts the application on the other server in about one minute. Both lose no committed data (RPO = 0): SafeKit uses synchronous replication."}, {"question": "Can Stratus or SafeKit run across two sites?", "answer": "**Yes, both, within metro distances.** Stratus documents everRun SplitSite with a mandatory quorum service and a maximum round-trip latency of 10 ms for HA VMs and 2 ms for FT VMs. SafeKit runs its two nodes in two computer rooms or two sites on a low-latency LAN or stretched VLAN. Stratus ftServer and ztC Endurance are single systems located in one place."}, {"question": "Does SafeKit require specific hardware?", "answer": "**No.** SafeKit is software installed on standard physical servers, virtual machines or cloud instances running Windows or Linux, with no shared storage and no dedicated hypervisor."}]
translation: "translate_md 2026-12-28.8 | glossary 2026-12-28.2 | Translation LLM | 54 expressions"
---

# SafeKit 与 Stratus：高可用性集群还是容错服务器？ {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

SafeKit 与 Stratus ftServer、everRun 和 ztC 的比较：高可用性集群还是容错？比较 RTO、软件故障、升级、站点和成本。

</div>

![高可用性集群在两台服务器之间进行故障转移）与以锁定模式运行的容错系统](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

## 快速解答：SafeKit 与 Stratus 比较 {#quick-answer-safekit-vs-stratus}

**Stratus** 销售容错平台（ztC Endurance、ftServer、ztC Edge）和高可用性软件（everRun）。它们通过硬件故障保持服务器或虚拟机的运行，**无需重启（RTO = 0）**。

**SafeKit** 是适用于 Windows 和 Linux 的高可用性软件。它在两台标准服务器之间同步复制数据，并**在大约一分钟内将应用程序重新启动到另一台服务器上**，且不会丢失数据（RPO = 0）。

当完全不能接受任何中断且主要风险是硬件时，请选择容错系统。如果您还需要防止**应用程序和操作系统故障**、**逐台服务器升级**、**两个机房或站点**以及**标准硬件、虚拟机或云的保护**，请选择 SafeKit。

{{%  insert-safekit-4-buttons-zh-hans  %}}

## 目录 {#table-of-contents}

  * [高可用性和容错性之间有什么区别？](#what-is-the-difference-between-high-availability-and-fault-tolerance)
  * [Stratus 容错产品系列](#stratus-product-line)
  * [优缺点：SafeKit vs. Stratus vs. VMware FT](#pros-and-cons-of-high-availability-and-fault-tolerance)
  * [何时选择 Stratus，何时选择 SafeKit](#when-to-choose-stratus-or-safekit)
  * [常见问题：SafeKit 与 Stratus 比较和容错功能](#faq-safekit-vs-stratus)
  * [来源](#sources)
  * [🔍 探索 SafeKit](#hub)

## 高可用性和容错性之间有什么区别？ {#what-is-the-difference-between-high-availability-and-fault-tolerance}

![SafeKit 高可用性集群与容错系统比较：应用程序重启与不间断硬件故障转移](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

### 什么是高可用性？ {#what-is-high-availability}

**高可用性 (HA) 集群**使用两台服务器。当发生硬件或软件故障时，关键应用程序会在另一台服务器上**重新启动**。短暂中断是指检测故障和重新启动应用程序所需的时间。

HA 集群有两种类型：

  * **硬件集群**依赖于共享磁盘，这会在服务器和共享磁盘阵列之间产生依赖关系。
  * SafeKit 等**软件集群**依赖于**实时数据复制**，并且与硬件无关：它们可以在物理服务器、虚拟机或云中运行。

### 什么是容错？ {#what-is-fault-tolerance}

**容错 (FT) 系统**会复制硬件或虚拟机，并使两个副本保持同步。当某个组件发生故障时，冗余副本将继续运行，**而无需重新启动**操作系统或应用程序。

容错机制通过以下三种方式实现：

  * **容错硬件**：以单个服务器形式呈现的冗余组件（Stratus ztC Endurance、Stratus ftServer）。
  * **两台服务器上的高可用性软件**：专用的虚拟化层使虚拟机在两台物理机之间保持同步（Stratus everRun FT 级别）。
  * **虚拟机管理程序功能**：虚拟机的辅助副本在另一台主机上跟随主虚拟机（VMware vSphere 容错）。

在这三种情况下，操作系统和应用程序都作为**单个映像**运行。容错功能可以掩盖硬件故障，但应用程序或客户操作系统崩溃或挂起时，会在该单个映像中发生，并且不会被掩盖。

## Stratus 容错产品系列 {#stratus-product-line}

Stratus 产品现由 Penguin Solutions 销售。以下是供应商描述的当前产品系列：

产品 | 类型 | 主要特点（供应商文档）  
---|---|---  
**Stratus ztC Endurance** | 容错硬件 | 四对冗余、热插拔模块（计算、存储、I/O、电源）作为一个单一系统运行。支持 Windows Server（可选配 Hyper-V）、Red Hat Enterprise Linux、Oracle Linux 和 VMware vSphere。宣传可用性为 99.99999%，但需使用授权部件、有效的支持合同和推荐的更新。  
**Stratus ftServer** | 容错硬件 | 基于硬件的容错功能，没有单点故障，可用性超过 99.999%。  
**Stratus everRun** | 软件安装在两台标准服务器上 | 保护安装在两台物理机上的基于 KVM 的主机上的虚拟机。每个虚拟机有两个级别：**HA**（某些故障需要自动重启虚拟机，适用于可容忍中断几分钟的应用程序）和 **FT**（硬件故障时无停机时间）。SplitSite 选项适用于两个站点。  
**Stratus ztC Edge** | 边缘平台 | 坚固耐用的边缘计算平台，内置虚拟化和自动化保护功能，适用于运营技术 (OT) 站点。  
  
与 SafeKit 最接近的产品是 **everRun**：两者都使用两台标准服务器。区别在于保护级别：everRun 保护其自身虚拟化主机上的**虚拟机**，而 SafeKit 保护您现有 Windows 或 Linux 服务器、虚拟机或云实例上的**应用程序或虚拟机**。

## 优缺点：SafeKit vs. Stratus vs. VMware FT {#pros-and-cons-of-high-availability-and-fault-tolerance}

**SafeKit、Stratus 容错产品和 VMware vSphere 容错功能的比较**

标准 | SafeKit（软件高可用性集群） | Stratus ztC Endurance/ftServer | Stratus everRun | VMware vSphere FT  
---|---|---|---|---  
硬件 | 任何标准物理服务器、虚拟机或云实例 | Stratus 容错硬件 | 两台标准 x86 服务器，安装了 everRun 主机 | 具有 vMotion 兼容 CPU 和 10 Gbit 日志记录网络的 ESXi 主机  
操作系统 | Windows 和 Linux | Windows Server、RHEL、Oracle Linux、VMware vSphere | everRun 基于 KVM 的主机上的客户虚拟机 | vSphere 上的客户虚拟机  
受保护的内容 | 应用程序（或带有 Hyper-V 或 KVM 的整个虚拟机） | 整个服务器 | 整个虚拟机 | 整个虚拟机  
硬件故障 | 应用程序已在另一台服务器上重新启动 | 无中断 | FT 级别：无中断。HA 级别：某些故障需要重新启动虚拟机 | 无中断  
应用程序或操作系统故障 | 由检查器检测到；应用程序在本地或另一台服务器上的独立操作系统中重新启动 | 涵盖硬件故障；应用程序或操作系统在单个系统映像中崩溃，需要重新启动 | FT 级别涵盖硬件故障；应用程序或客户操作系统崩溃发生在单个 VM 映像中，需要重新启动 | 涵盖主机故障；应用程序或客户操作系统在单个虚拟机映像中崩溃，需要重新启动  
恢复时间 (RTO) | 大约 1 分钟 | 硬件故障时为 0 | 0 (FT) 或虚拟机重启 (HA) | 主机故障时为 0  
数据丢失 (RPO) | 0（同步复制） | 0 | 0 | 0  
操作系统和应用程序的升级 | 服务器之间；N 和 N+1 版本可以共存 | 单张图片：需要重启才能完成的更新会中断应用程序 | 单个虚拟机镜像 | 单个虚拟机镜像  
两间房或两个营地 | 是的，在低延迟 LAN 或扩展 VLAN 上 | 单机箱：冗余组件位于同一系统和同一位置 | 是的，使用 SplitSite：需要仲裁，RTT ≤10 毫秒（HA 虚拟机），RTT ≤2 毫秒（FT 虚拟机） | vSphere 8 中的 Metro Cluster 容错选项（请参阅供应商文档）  
尺寸限制 | 每个 mirror 模块有几个 TB 的数据和不到 100 万个复制文件；每个集群最多有 32 个 mirror 模块 | 按平台模式 | 每个 everRun 系统 | 每个 FT 虚拟机最多 2 个 vCPU（vSphere Standard/Enterprise），最多 8 个（Enterprise Plus、VVF）  
成本模型 | 针对您已有的服务器，提供每台服务器的永久软件许可证 | 专用硬件和支持合同 | 两台服务器的软件许可和支持 | 包含在 vSphere 版本中；需要 vSphere 许可  
  
**总而言之**，容错系统**在硬件故障时不会中断**。SafeKit 可**在一分钟内重启**，还可应对**软件故障**、**滚动升级**和**双站点**，适用于**没有共享存储**的**标准服务器**。

## 何时选择 Stratus，何时选择 SafeKit {#when-to-choose-stratus-or-safekit}

### 何时容错系统是更好的选择 {#when-to-choose-fault-tolerance}

  * **任何中断都是不可接受**的，哪怕只有一分钟：例如，某个进程在重新启动时会丢失其状态或连接。
  * 应用程序**无法正常重启**，或者无法通过脚本实现自动重启。
  * 您希望在偏远地区或工业现场安装**一个机柜**，其可热插拔的部件由当地工作人员进行维护。
  * **硬件故障**是主要风险，软件是稳定的。

### 何时选择 SafeKit {#when-to-choose-safekit}

  * 应用程序**将在几秒或几分钟内重新启动**，大约一分钟的 RTO 是可以接受的。
  * 您需要防范**应用程序和操作系统故障**，因为它们是导致停机最常见的原因。
  * 您希望**逐台服务器地进行补丁和升级**，而不会导致整个系统计划停机。
  * 这两个节点必须位于**两个机房或两个站点**。
  * 您希望使用**标准服务器、虚拟机或云实例**，无论 Windows 还是 Linux，都不需要专用硬件或专用虚拟机管理程序。
  * 您是一家**软件供应商**，希望[为您的应用程序添加一个简单的“高可用性”选项](</zh-hans/use-cases/application-clustering-software/>)。

有关恢复目标的更多信息，请参阅[RPO 和 RTO](</zh-hans/best-practises/what-is-rpo-and-rto-with-examples/>)、[虚拟机级 HA 与应用级 HA](</zh-hans/best-practises/vm-ha-vs-application-ha/>)以及[边缘高可用性](</zh-hans/use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/>)。

## 常见问题：SafeKit 与 Stratus 比较和容错功能 {#faq-safekit-vs-stratus}

### SafeKit 是 Stratus everRun 的替代品吗？ {#is-safekit-an-alternative-to-stratus-everrun}

**是的，对于可以重新启动的应用程序**。两者都在两台标准服务器上运行。everRun 在其基于 KVM 的主机上保护整个虚拟机，具有 HA 级别和容错 (FT) 级别。SafeKit 可在您现有的 Windows 或 Linux 服务器、虚拟机或云实例上运行，并通过实时复制和自动故障转移（大约一分钟）来保护应用程序或虚拟机。

### 容错功能可以防止软件故障吗？ {#does-fault-tolerance-protect-against-software-failures}

**不适用于受保护系统内部的故障**。容错服务器或虚拟机以单个映像的形式运行操作系统和应用程序。它掩盖了硬件故障，但应用程序或客户操作系统在该单个映像中崩溃或挂起。SafeKit 通过检查器检测应用程序故障，并在本地或另一台服务器上的独立操作系统中重新启动应用程序。

### 与 Stratus 相比，SafeKit 的恢复时间是怎样的？ {#recovery-time-safekit-vs-stratus}

在硬件发生故障时，容错系统的恢复时间 (RTO) 为零：应用程序会继续运行。SafeKit 大约在一分钟内将应用程序重新启动到另一台服务器上。两者都不会丢失已提交的数据（RPO = 0）：SafeKit 使用同步复制。

### Stratus 或 SafeKit 能否在两个站点上运行？ {#two-sites-stratus-safekit}

**是的，两者都在地铁可达的距离内**。Stratus everRun SplitSite 记录为具有强制仲裁服务，HA 虚拟机的最大往返延迟为 10 毫秒，FT 虚拟机的最大往返延迟为 2 毫秒。SafeKit 在两个机房或两个站点上运行其两个节点，这些机房或站点通过低延迟 LAN 或扩展 VLAN 连接。Stratus ftServer 和 ztC Endurance 是位于同一位置的单一系统。

### SafeKit 是否需要特定的硬件？ {#does-safekit-require-specific-hardware}

**不**。SafeKit 是一款安装在运行 Windows 或 Linux 标准物理服务器、虚拟机或云实例上的软件，无需共享存储，也无需专用虚拟机管理程序。

## 来源 {#sources}

第三方产品信息来自其供应商的公开文档，于 2026 年 12 月 28 日核实：

  * Penguin Solutions：[容错计算平台 (Stratus)](https://www.penguinsolutions.com/en-us/solutions/fault-tolerant-computing-platforms)
  * Penguin Solutions：[Stratus ztC Endurance](https://www.penguinsolutions.com/en-us/products/stratus-ztc-endurance)
  * Stratus everRun 文档：[操作模式](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/N_ModesOfOp.htm)、[高可用性操作](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/O_HA_Ops.htm)、[创建 SplitSite 配置](https://everrundoc.stratus.com/7.9.4.1/en-us/Content/Help/P02_Support/C03_SysRef/S05_ALSRConfig/N_ALSR.htm)
  * 博通：[vSphere 容错功能的要求、限制和许可](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-availability/providing-fault-tolerance-for-virtual-machines/fault-tolerance-requirements-limits-and-licensing.html)

Stratus、ftServer、everRun、SplitSite 和 ztC 是 Penguin Solutions 的商标。VMware 和 vSphere 是博通公司的商标。所有其他商标均为其各自所有者的财产。


{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}
