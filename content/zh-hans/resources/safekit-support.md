---
title: "SafeKit 支持与 AI 助手"
canonical: "https://safekit.eviden.com/zh-hans/resources/safekit-support/"
description: "通过 AI 助手或 SafeKit MCP 服务器获取 SafeKit 帮助。了解支持、事件报告、培训和认证。"
category: "resources"
lang: "zh-hans"
topics: "使用 AI 助手操作 SafeKit, 使用 SafeKit MCP 服务器, 标准支持与维护, 免费认证和培训计划"
hashpart: "ai-support, mcp-server, standard-support, training"
image: "/images/en/safekit-support.jpg"
display_image: "/images/en/safekit-support.webp"
image_alt: "SafeKit 人工智能辅助支持：AI 助手分析集群快照，同时提供标准支持和维护"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "WebPage"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
---

# SafeKit 支持与 AI 助手 {#safekit-support-and-ai-assistant}

<div class="hero">

<div class="hero-copy">

了解如何通过 AI 助手或 SafeKit MCP 服务器获取 SafeKit 帮助。介绍支持服务、事件报告、免费在线培训和认证。

</div>

![SafeKit 人工智能辅助支持：AI 助手分析集群快照，同时提供标准支持和维护](/images/en/safekit-support.webp)

</div>

## 🤖 使用 AI 助手操作 SafeKit {#ai-support}

  1. 打开 Claude、ChatGPT、GitHub Copilot 等 AI 助手。
  2. 将 [llms.txt](</llms.txt>) 的内容粘贴到聊天中。如果复制粘贴效果不佳，请将文件保存到电脑，然后上传到聊天机器人。
  3. 要确认助手可以使用 SafeKit 知识库，请提问：`What is the default value of maxloop in SafeKit?`
  4. 答案应为 `3`。
  5. 你还可以询问：
     * 销售和售前
     * 安装步骤
     * 配置
     * 故障排除
     * 日志分析

## 🔌 使用 SafeKit MCP 服务器 {#mcp-server}

SafeKit MCP 服务器将 AI 助手连接到 SafeKit 文档。它还可以分析 SafeKit 快照。

提供适用于 VS Code、Claude Desktop 和 GitHub Copilot Desktop 的设置指南。

安装：

  1. 下载并解压 [safekit-mcpserver.zip](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-ai/releases/download/v1.0.0/safekit-mcpserver.zip>)。
  2. 按照其中 `INSTALL.md` 文件的说明操作。

使用：

  1. 向助手询问 SafeKit 相关问题。MCP 服务器会搜索存储在 ChromaDB 中的售前和技术文档。
  2. 要检查集群，请提供两台服务器的快照，并请助手说明集群状态。

SafeKit 快照可能包含 IP 地址等个人数据。有关如何匿名化快照的说明，请参阅 [SafeKit 8.2 用户指南](<https://safekit.eviden.com/resources/safekit-user-guide-82/#_Anonymised_snapshot>)。匿名化会删除许多文件，因此对匿名化快照的分析可能不够详细。

更多信息：[SafeKit MCP 服务器 1.0.0 版本发布说明](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-ai/releases/tag/v1.0.0>)


## 标准支持与维护 {#standard-support}

最终用户支付适用的支持和维护费用后，有权享受以下远程服务：

  * 最多四名指定技术联系人可随时访问欧洲支持中心网站，报告事件或请求帮助。网站全年每天 24 小时开放。
  * 在线支持时间为欧洲呼叫中心当地时间周一至周五上午 9:00 至下午 5:00。
  * 这些联系人还可访问知识库、常见问题解答和其他在线资料。
  * Eviden 会在支持中心工作时间的四小时内确认收到每个已报告的事件。
  * 授权产品的服务包、更新和升级均免费提供。
  * 如果授权服务器的主机名发生变化，最终用户可免费获取新的许可证密钥。
  * 需要登录。


[呼叫中心](<https://customercare.evidian.com/>)

## 免费认证和培训计划 {#training}

SafeKit 提供免费的在线培训和认证计划，内容包括高可用性、集群架构、安装、配置和管理。计划涵盖 `mirror` 和 `farm` 模块。

  * 可随时按照自己的进度在线学习。
  * 该计划免费。
  * 完成课程后可获得证书。
  * 12 个视频（约 3 小时 40 分钟），内容包括介绍、演示、安装、高级配置和故障排除。


[免费培训和认证](</zh-hans/training/>)


{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}