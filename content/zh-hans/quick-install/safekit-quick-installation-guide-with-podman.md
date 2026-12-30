---
title: "安装 SafeKit：Podman 高可用（mirror.safe）"
canonical: "https://safekit.eviden.com/zh-hans/quick-install/safekit-quick-installation-guide-with-podman/"
description: "分步指南：在 Linux 上为 Podman 安装 SafeKit mirror.safe 模块，实现实时容器数据复制和故障转移。"
category: "quick-install"
lang: "zh-hans"
topics: "Podman 高可用性快速安装指南, SafeKit 高可用性限制, SafeKit/Podman 解决方案概述, 在 Linux 上安装 SafeKit/Podman 解决方案 (mirror.safe), SafeKit/Podman 解决方案的分步配置, SafeKit mirror 解决方案演示"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--podman-solution, installation-of-the-safekit--podman-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--podman-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "SafeKit 容器高可用性：容器在两台服务器之间实时复制，并自动进行故障转移"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# 安装 SafeKit：Podman 高可用（mirror.safe） {#install-safekit-for-podman-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

分步指南：在 Linux 上安装用于 Podman 的 SafeKit mirror.safe 模块，实现容器数据实时复制和自动故障转移。

</div>

![SafeKit 容器高可用性：容器在两台服务器之间实时复制，并自动进行故障转移](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![安装 SafeKit：Podman 高可用（mirror.safe）](/images/zh-hans/safekit-podman-5-1024-install.svg "w:512")

![SafeKit Podman 双活集群：容器 1 在服务器 1 上为主节点，容器 2 在服务器 2 上为主节点，各自实时复制到另一台服务器](/images/zh-hans/safekit-podman-active-active-720-720.svg "w:512")

要在双活集群中运行多个容器，请以不同名称多次部署 **mirror.safe** 模块，每个容器对应一个模块。对每个模块分别应用一次本安装指南，设置容器名称、复制目录和独立的虚拟 IP 地址。然后，您可以为每个模块选择主服务器，从而在两台服务器之间分担负载。


{{%  insert-safekit-mirror-guide-zh-hans app="Podman" mod="mirror"  %}}
 

## SafeKit/Podman 解决方案概述 {#overview-of-the-safekit--podman-solution}

解决方案在此处介绍：**💡 [SafeKit：Podman 高可用性和实时数据复制软件](</zh-hans/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)**。

## 在 Linux 上安装 SafeKit/Podman 解决方案 (mirror.safe) {#installation-of-the-safekit--podman-solution-on-linux-mirrorsafe}

### 先决条件 {#prerequisites}

  * 您需要在 SafeKit 中安装您想要重新启动的 Podman 应用程序，该应用程序安装在 2 个节点（虚拟机或物理服务器）上。



{{%  insert-safekit-installation-package-linux-zh-hans app="" mod="mirror"  %}}
 

### 使用简单容器镜像的示例 {#example-with-a-simple-container-image}

在此示例中，我们将展示 SafeKit 如何管理 nginx（Web 服务器）容器，即：复制容器中访问的目录，并在发生故障时在另一个节点上重新启动容器。

#### 先决条件 {#prerequisites-1}

  * **在两个节点上**创建一个复制目录  
创建一个目录 **/replicated_dir_path**，该目录将由 SafeKit 复制，并包含由 nginx 提供的 html 页面
  * **在两个节点上**，用一个初始 HTML 文件填充此目录
        
        cp index.html /replicated_dir_path

  * **在两个节点上**创建容器  
在两个节点上创建一个 nginx 容器，将 **/replicated_dir_path** 目录绑定到 **/usr/share/nginx/html**： 
        
        podman container create --name mynginx -v /replicated_dir_path:/usr/share/nginx/html -p 9011:80 nginx


#### SafeKit 配置 {#safekit-configuration}

  * 转到**分步配置**部分
  * 创建并配置 **mirror.safe** 模块
  * 设置一个**虚拟 IP 地址**，以便在发生故障时进行切换
  * 将 **/replicated_dir_path** 设置为复制目录
  * 分别在 start_prim 和 stop_prim 脚本中放入：**podman start mynginx** 和 **podman stop mynginx**  
注意：如果启用了 SE Linux 您可能需要使用“podman start --security-opt label=disable mynginx”命令。
  * 部署并启动 SafeKit mirror 模块


#### 测试 {#tests}

  * 测试对 nginx 的访问，地址为 **http://vitual-ip:9011/index.html**
  * 测试复制：  
在 SafeKit PRIM 状态的节点上，将其他一些 HTML 文件添加到复制目录中： 
        
        cp page.html /replicated_dir_path

  * 停止处于 SafeKit PRIM 状态的节点上的 mirror 模块
  * 测试容器是否已在辅助节点上重新启动
  * 测试对 **http://vitual-ip:9011/index.html** 和 **http://vitual-ip:9011/page.html** 的访问权限


## SafeKit/Podman 解决方案的分步配置 {#step-by-step-configuration-of-the-safekit--podman-solution}


{{%  insert-safekit-82-configuration-zh-hans app="Podman" mod="mirror"  %}}
 

## SafeKit mirror 解决方案演示 {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-zh-hans  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}