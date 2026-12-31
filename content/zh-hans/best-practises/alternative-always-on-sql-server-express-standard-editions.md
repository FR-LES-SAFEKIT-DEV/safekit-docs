---
title: "SQL Server Standard 的 Always On 替代方案"
canonical: "https://safekit.eviden.com/zh-hans/best-practises/alternative-always-on-sql-server-express-standard-editions/"
description: "适用于 Express 和 Standard 的 SQL Server Always On 替代方案：SafeKit 与基本可用性组和 FCI 的比较，无需故障转移群集。"
category: "best-practises"
lang: "zh-hans"
topics: "Express 和 Standard 版本 SQL Server Always On 的替代方案, SafeKit 与 SQL Server Always On 的比较, 适用于 Microsoft SQL Server 的 SafeKit mirror 集群如何工作？, 视频指南：为 SQL Server 配置 SafeKit HA mirror 集群, FAQ：SafeKit 还是 SQL Server Always On"
hashpart: "alternative-to-always-on-sql-server-for-express-and-standard-editions, safekit-vs-sql-server-always-on, safekit-mirror-cluster, videoguide-safekit-mirror-cluster, faq-safekit-or-sql-server-always-on"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.3 | Translation LLM | 51 expressions"
image: "/images/en/safekit-alternative-always-on-sql-server-express-standard.jpg"
display_image: "/images/en/safekit-alternative-always-on-sql-server-express-standard.webp"
image_alt: "使用 SafeKit 简单替代 SQL Server Always On：两台数据库服务器通过实时复制和自动故障转移提供保护"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "什么情况下 SQL Server Always On 比 SafeKit 更合适？", "answer": "**当您需要可读辅助副本、两个以上的数据库副本或最快的数据库故障转移时**。Enterprise 版的 Always On 可用性组支持可读辅助副本和多个辅助副本，故障转移只是切换一个已同步的辅助数据库的角色，而 SafeKit 会在辅助服务器上重启 SQL Server。对于 Express 和 Standard 版，需要保护整个实例及其他应用程序文件夹时，或者希望避免 Windows 故障转移群集、域依赖和仲裁见证时，SafeKit 更为合适。"}]
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
---

# SQL Server Standard 的 Always On 替代方案 {#always-on-alternative-for-sql-server-standard}

<div class="hero">

<div class="hero-copy">

SQL Server Express 和 Standard 版的 Always On 替代方案：SafeKit 同步复制和故障转移，无需 SAN 或 AD。

</div>

![使用 SafeKit 简单替代 SQL Server Always On：两台数据库服务器通过实时复制和自动故障转移提供保护](/images/en/safekit-alternative-always-on-sql-server-express-standard.webp)

</div>

![SafeKit通过同步复制、虚拟IP和自动故障转移为SQL Server Express和Standard提供高可用性](/images/zh-hans/sql-server-always-on-safekit-alternative.svg "w:728")

## Express 和 Standard 版本 SQL Server Always On 的替代方案 {#alternative-to-always-on-sql-server-for-express-and-standard-editions}

### Microsoft SQL Server 解决方案 {#the-solution-for-microsoft-sql-server}

SafeKit 为 Microsoft SQL Server 提供了两个冗余节点之间的高可用性。它提供同步实时数据复制和自动故障转移。

此解决方案不依赖于 Microsoft SQL Server 版本。它适用于 Express 和 Standard 版本。

### 通用产品 {#a-generic-product}

SafeKit 是一款通用产品。您可以复制 SQL Server 数据和日志以外的内容。您的 SQL Server 应用程序可能具有用于其配置或其他文件的特定文件夹。您可以以相同的方式复制它们。除了 SQL Server 服务之外，您还可以重新启动自己的服务。

[Microsoft SQL Server Express 和 Standard 版本的 SafeKit 安装指南](</zh-hans/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/>)

### 复制整个 SQL Server 实例 {#replication-of-the-whole-sql-server-instance}

Always On 可用性组复制用户数据库。存储在 master 和 msdb 系统数据库中的服务器级对象，例如登录名、权限和 SQL Server 代理作业，必须在每个副本上手动保持一致，SQL Server 2022 引入的包含的可用性组（contained availability groups）除外。SafeKit 可以复制整个 SQL Server 实例的文件夹，包括系统数据库，因此故障转移后登录名和作业仍然可用。

### 没有 Microsoft 故障转移群集 {#without-microsoft-failover-cluster}

与 Always On SQL Server 不同，SafeKit 不需要 Microsoft 故障转移群集。SafeKit 是一体化解决方案。它提供虚拟 IP 地址、文件夹的同步实时复制以及自动故障转移和故障回复。与 SQL Server 故障转移群集实例（FCI）不同，SafeKit 不需要共享磁盘，并且使用 Express 或 Standard 版即可保护整个实例。在 Standard 版中，Always On 仅限于基本可用性组：2 个副本，每组 1 个数据库，且辅助副本不可读。

### 没有域控制器或 Active Directory {#without-domain-controller-and-active-directory}

SafeKit 不需要域控制器或 Active Directory。Always On 可用性组通常运行在加入域的 Windows Server Failover Clustering 群集上。自 Windows Server 2016 起，工作组群集可以承载独立于域的可用性组，但需要为端点配置证书、在所有节点上设置相同的 DNS 后缀，并让应用程序使用 SQL Server 身份验证，因为侦听器不支持 Kerberos。SafeKit 易于部署，不需要任何特殊技能。

### 无需仲裁见证 {#without-3-nodes-for-quorum}

Always On 使用的 Windows Server Failover Clustering 群集除了两个节点之外，还需要一个仲裁见证：磁盘、文件共享或云见证。在工作组群集中，文件共享见证需要 Windows Server 2019 或更高版本，并在共享上使用本地帐户。SafeKit 只需要 2 个节点。发生网络隔离时，SafeKit 使用裂脑检查器 ping 一台充当见证的路由器。多个心跳也很容易配置。

### 其他冗余和高可用性解决方案 {#other-redundancy-and-high-availability-solutions}

使用 SafeKit，您可以在 Windows 和 Linux 上实现实时复制和故障转移。这适用于任何文件夹和服务、数据库、完整的 Hyper-V 或 KVM 虚拟机、Docker、Kubernetes 和云应用程序。

### 完整的解决方案 {#a-complete-solution}

SafeKit 可解决三类问题：

  * **硬件故障**，甚至包括机房的完全故障。
  * **软件故障**，自动重启关键进程。
  * **人为错误**，通过其易用性和 Web 控制台得以减少。

## SafeKit 与 SQL Server Always On 的比较 {#safekit-vs-sql-server-always-on}

下表将 SafeKit 与 SQL Server 的两种 Always On 功能（可用性组和故障转移群集实例）进行比较。

| 标准 | SafeKit | Always On 基本可用性组（Standard） | Always On 可用性组（Enterprise） | Always On 故障转移群集实例（FCI） |
|---|---|---|---|---|
| SQL Server 版本 | Express、Standard 和 Enterprise | Standard | Enterprise | Standard（2 个节点）和 Enterprise |
| 受保护的数据 | 整个实例及其他应用程序文件夹 | 每组 1 个用户数据库 | 用户数据库组 | 整个实例 |
| 存储 | 本地磁盘，同步文件复制 | 本地磁盘，数据库复制 | 本地磁盘，数据库复制 | 共享存储（SAN、Storage Spaces Direct 或 SMB 文件共享） |
| 群集基础结构 | 仅 SafeKit | Windows Server Failover Clustering（Linux 上为 Pacemaker） | Windows Server Failover Clustering（Linux 上为 Pacemaker） | Windows Server Failover Clustering（Linux 上为 Pacemaker） |
| 可读辅助副本 | 否 | 否 | 是 | 否 |
| 故障转移 | 在辅助服务器上重启 SQL Server | 已同步的辅助数据库成为主数据库 | 已同步的辅助数据库成为主数据库 | 在另一个节点上重启 SQL Server |


{{%  insert-safekit-mirror-zh-hans app="Microsoft SQL Server"  %}}
 

## 视频指南：为 SQL Server 配置 SafeKit HA mirror 集群 {#videoguide-safekit-mirror-cluster}


{{%  insert-safekit-mirror-video-zh-hans  %}}

## FAQ：SafeKit 还是 SQL Server Always On {#faq-safekit-or-sql-server-always-on}

### 什么情况下 SQL Server Always On 比 SafeKit 更合适？ {#when-is-sql-server-always-on-a-better-choice-than-safekit}

**当您需要可读辅助副本、两个以上的数据库副本或最快的数据库故障转移时**。Enterprise 版的 Always On 可用性组支持可读辅助副本和多个辅助副本，故障转移只是切换一个已同步的辅助数据库的角色，而 SafeKit 会在辅助服务器上重启 SQL Server。对于 Express 和 Standard 版，需要保护整个实例及其他应用程序文件夹时，或者希望避免 Windows 故障转移群集、域依赖和仲裁见证时，SafeKit 更为合适。

Microsoft、SQL Server 和 Windows Server 是 Microsoft Corporation 的商标。

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}