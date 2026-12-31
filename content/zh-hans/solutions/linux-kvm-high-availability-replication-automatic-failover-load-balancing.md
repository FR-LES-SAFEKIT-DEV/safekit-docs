---
title: "无共享存储的 Linux KVM 故障转移集群"
canonical: "https://safekit.eviden.com/zh-hans/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "无需 SAN 的 KVM 高可用性：SafeKit 在两台服务器间实时复制 Linux 虚拟机，并在故障时自动重启。"
category: "solutions"
lang: "zh-hans"
topics: "SafeKit：无需 SAN 的双节点 KVM 集群, SafeKit KVM 集群如何工作？, SafeKit 高可用性限制, 比较：SafeKit 与传统集群, 视频指南：配置 SafeKit KVM 集群, SafeKit 如何在没有 SAN 的情况下为 关键应用程序 实现高可用性集群？, 市场上的虚拟机 HA 解决方案比较"
hashpart: "safekit-kvm-tco, safekit-kvm-ha-how-it-works, safekit-ha-limitations, safekit-kvm-ha-comparison, videoguide-safekit-kvm-cluster, safekit-kvm-ha-cluster, vm-ha-solutions-without-a-san"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "SafeKit 虚拟机高可用性：虚拟机在两台虚拟机管理程序主机之间复制，故障后在第二台主机上重新启动"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["KVM"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}]
---

# 无共享存储的 Linux KVM 故障转移集群 {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

无需 SAN 的 KVM 高可用性：SafeKit 在两台服务器间实时复制 Linux 虚拟机，并在故障时自动重启。

</div>

![SafeKit 虚拟机高可用性：虚拟机在两台虚拟机管理程序主机之间复制，故障后在第二台主机上重新启动](/images/en/safekit-high-availability-solutions-vm.webp)

</div>


{{%  insert-safekit-kvm-solution-mirror-zh-hans app="关键应用程序"  %}}

{{%  insert-safekit-comparison-vm-ha-zh-hans  %}}

{{%  insert-safekit-hub-zh-hans  %}}

{{%  insert-safekit-4-buttons-zh-hans  %}}