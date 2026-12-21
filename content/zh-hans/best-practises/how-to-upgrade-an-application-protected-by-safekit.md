---
title: "如何升级受 SafeKit 保护的应用"
canonical: "https://safekit.eviden.com/zh-hans/best-practises/how-to-upgrade-an-application-protected-by-safekit/"
description: "如何升级受 SafeKit 保护的应用：小版本与大版本升级、滚动升级、回滚选项及虚拟机级 HA 方法。"
category: "best-practises"
lang: "zh-hans"
topics: "升级由 SafeKit 保护的高可用性应用程序, 虚拟机级高可用性, 应用级高可用性, 选择正确的升级策略, 结论"
hashpart: "upgrading-a-high-availability-application-protected-by-safekit, vm-level-ha, app-level-ha, choosing-the-right-upgrade-strategy, conclusion"
translation: "translate_md 2026-11-20.1 | glossaire 2026-11-20.3 | Translation LLM | 54 expressions"
image: "/images/en/safekit-how-to-upgrade-an-application-protected-by-safekit.jpg"
display_image: "/images/en/safekit-how-to-upgrade-an-application-protected-by-safekit.webp"
image_alt: "在 SafeKit 集群中升级应用程序：管理员在服务器 1 上安装新软件包，同时外部用户继续连接到服务器 2"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# 如何升级受 SafeKit 保护的应用 {#how-to-upgrade-an-application-protected-by-safekit}

<div class="hero">

<div class="hero-copy">

如何升级受 SafeKit 保护的应用：小版本与大版本升级、滚动升级、回滚选项及虚拟机级 HA 方法。

</div>

![在 SafeKit 集群中升级应用程序：管理员在服务器 1 上安装新软件包，同时外部用户继续连接到服务器 2](/images/en/safekit-how-to-upgrade-an-application-protected-by-safekit.webp)

</div>

## 升级由 SafeKit 保护的高可用性应用程序 {#upgrading-a-high-availability-application-protected-by-safekit}

保持业务关键型应用程序的最新状态对于安全性、性能和访问新功能至关重要。当应用程序受到 SafeKit 保护时，升级过程取决于所使用的可用性架构。

有两种常见的部署模型：

  * **虚拟机高可用性**，应用程序在由 SafeKit 管理的受保护虚拟机中运行。
  * **应用级高可用性**，其中应用程序安装在两台服务器上。


每种模型都提供不同的升级机制和回滚策略。

## 虚拟机级高可用性 {#vm-level-ha}

使用 SafeKit VM 故障转移解决方案（如 **hyperv.safe** 和 **kvm.safe**），应用程序只需在虚拟机中安装一次。

SafeKit 保护的是整个虚拟机，而不是应用程序本身。这大大简化了维护操作。

### 简化的升级流程 {#simplified-upgrade-process}

由于您使用的是应用程序的单个虚拟机实例，因此维护是在虚拟化层处理的，而不是通过应用程序级故障转移。

升级过程很简单：

  1. 使用 Hyper-V 或 KVM 管理控制台创建虚拟机的检查点或快照。
  2. 在虚拟机中执行应用程序升级。
  3. 验证升级后的应用程序。
  4. 如果升级成功，请删除快照并继续正常操作。
  5. 如果出现问题，请从快照中恢复虚拟机，并立即返回到之前已知的正常工作状态。


服务中断仅限于应用程序自身升级程序通常所需的持续时间。

### VM 级保护的优势 {#benefits-of-vm-level-protection}

  * 只需维护一个应用程序实例。
  * 没有特定于集群的升级过程。
  * 通过虚拟机快照快速回滚。
  * 降低运营复杂性。
  * 无论保护的应用程序是什么，升级过程都保持一致。


这种方法对于应用程序集群不可用或难以实施的打包应用程序和商用现成软件尤其具有吸引力。

## 应用级高可用性 {#app-level-ha}

在传统的 SafeKit 集群中，应用程序安装在两个节点上：节点 1 和节点 2。SafeKit 在这些节点之间同步应用程序数据，并在需要时自动处理故障转移。

### 应用程序的小版本升级 {#app-level-ha-minor}

次要升级仅修改应用程序二进制文件，同时保持版本之间复制数据的完全兼容性。由于复制数据格式未更改，SafeKit 支持滚动升级，停机时间最短。 

  1. 集群最初以 **✅ PRIM（节点 1）/✅ SECOND（节点 2）** 配置运行。应用程序在 PRIM 节点上运行。复制的数据会持续同步到 SECOND。
  2. 停止 SECOND 节点上的 SafeKit 模块。其状态变为 **❌ STOP（节点 2）**。升级应用程序并重新启动模块。在此操作期间，应用程序继续在节点 1 上运行，状态为 **✅ ALONE（节点 1）**。没有发生服务中断。
  3. 重启后，升级后的节点以 **✅ SECOND（节点 2）** 的身份重新加入集群。它会重新同步复制的数据。
  4. 停止 PRIM 节点。其状态变为 **❌ STOP（节点 1）**。SafeKit 自动执行故障转移。升级后的节点变为 **✅ ALONE（节点 2）**。应用程序将在此节点上重新启动。停机时间仅限于故障转移和应用程序重新启动时间。
  5. 如果升级后的应用程序在节点 2 上正常运行，请升级其余节点（节点 1）并重新启动其 SafeKit 模块。
  6. 重新同步后，集群将恢复为正常的 **✅ SECOND（节点 1）/✅ PRIM（节点 2）** 配置。原始角色可以通过 SafeKit 管理控制台手动恢复，也可以通过 SafeKit 配置自动恢复。


**回滚程序**

  * 在步骤 5 中，停止节点 2，使其处于 **✅ ALONE（节点 2）** 状态。
  * 以主节点身份重新启动原始节点（节点 1），并使用之前的应用程序版本。其状态为 **✅ ALONE（节点 1）**。
  * 在升级后的节点（节点 2）上重新安装以前的版本。
  * 恢复正常 **✅ PRIM（节点 1）/✅ SECOND（节点 2）** 配置。


完整升级的停机时间仅限于从 **✅ PRIM/✅ SECOND** 到 **❌ STOP/✅ ALONE** 过渡。

### 应用程序主版本升级 {#app-level-ha-major}

主要升级会更改复制数据的格式或结构。由于新版本生成的数据不再与旧版本兼容，因此无法执行滚动升级。

  1. 该集群最初以 **✅ PRIM（节点 1）/✅ SECOND（节点 2）** 配置运行。
  2. 停止 SECOND 节点，然后停止 PRIM 节点。集群将变为 **❌ STOP（节点 1）/❌ STOP（节点 2）**。
  3. 升级前一个 PRIM 节点并重新启动。该节点将单独启动，并使用新的应用程序版本。其状态为 **✅ ALONE（节点 1）**。
  4. 验证升级后的应用程序，并确认其正常运行。
  5. 如果验证成功，请升级剩余节点并重新启动其 SafeKit 模块。
  6. 升级后的节点变为 **✅ SECOND（节点 2）**。它重新同步应用程序数据。集群返回到正常的 **✅ PRIM（节点 1）/✅ SECOND（节点 2）** 配置。


**回滚程序**

  * 在步骤 5 中，停止升级后的节点 1，使其处于 **✅ ALONE（节点 1）** 状态。
  * 将未升级的节点（节点 2）重新启动为主节点。其状态为 **✅ ALONE（节点 2）**。
  * 在升级后的节点上重新安装之前的应用程序版本。
  * 恢复原始配置 **✅ SECOND（节点 1）/✅ PRIM（节点 2）**。


由于在迁移过程中会修改复制数据，因此停机时间对应于从 **❌ STOP/❌ STOP** 状态到第一个升级节点以 **✅ ALONE** 重新启动之间的时间。

### SafeKit 在应用程序升级方面的优势 {#why-safekit-simplifies-application-upgrades}

SafeKit 最大限度地降低了运营风险：

  * 管理员一次升级一个节点。
  * SafeKit 会在任何情况下尽可能保持服务可用性。
  * 在切换生产流量之前，会对新版本进行验证。
  * 如果检测到意外问题，管理员可以快速恢复到上一个节点。


## 选择正确的升级策略 {#choosing-the-right-upgrade-strategy}

部署模型 | 应用程序实例 | 复制数据的影响 | 升级方法  
---|---|---|---  
应用级高可用性 | 两个节点 | 取决于升级类型 | 带故障转移的滚动升级  
使用 hyperv.safe 或 kvm.safe 实现虚拟机级高可用性 | 一台虚拟机 | 在虚拟机内管理 | 快照、升级、验证，必要时回滚  
  
## 结论 {#conclusion}

SafeKit 提供灵活的高可用性架构，以适应不同应用程序的操作要求。无论您是保护跨两个节点的集群应用程序，还是保护在虚拟机中运行的单个应用程序实例，SafeKit 都能实现可控的升级，最大程度地减少停机时间，并在需要维护操作时提供可靠的恢复选项。


{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}