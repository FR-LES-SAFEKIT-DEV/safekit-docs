---
title: "Install SafeKit for Hyper-V high availability (hyperv.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-with-hyper-v/"
description: "Step-by-step guide: install the SafeKit hyperv.safe module for VM-level high availability, with Hyper-V VM replication and failover."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for Hyper-V, SafeKit High Availability Limitations, Overview of the SafeKit / Hyper-V solution, Installation of the SafeKit / Hyper-V solution on Windows (hyperv.safe), Step by step configuration of the SafeKit / Hyper-V solution, Demonstration of the SafeKit / Hyper-V solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--hyper-v-solution, installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe, step-by-step-configuration-of-the-safekit--hyper-v-solution, demonstration-of-the-safekit--hyper-v-solution"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Virtual machine high availability with SafeKit: virtual machines replicated between two hypervisor hosts and restarted on the second host after a failure"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Install SafeKit for Hyper-V high availability (hyperv.safe) {#install-safekit-for-hyper-v-high-availability-hypervsafe}

<div class="hero">

<div class="hero-copy">

Step-by-step guide: install the SafeKit hyperv.safe module for VM-level high availability, with replication and failover of Hyper-V VMs between two servers.

</div>

![Virtual machine high availability with SafeKit: virtual machines replicated between two hypervisor hosts and restarted on the second host after a failure](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Install SafeKit for Hyper-V high availability (hyperv.safe)](/images/en/safekit-vm-repli-720-720-install.svg "w:512")

To run several virtual machines in an active-active cluster, deploy the **hyperv.safe** module several times under different names, one module for each virtual machine. Apply this installation guide once for each module, with the name of the virtual machine. You can then choose the primary server of each module to share the load between the two servers.

![SafeKit Hyper-V active-active cluster: VM 1 is primary on server 1 and VM 2 on server 2, each replicated in real time to the other server](/images/en/safekit-hyperv-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-en app="Hyper-V" mod="hyperv"  %}}
 

## Overview of the SafeKit / Hyper-V solution {#overview-of-the-safekit--hyper-v-solution}

The solution is described here: **💡[Simple Hyper-V High Availability Without Shared Storage (SAN)](</solutions/hyper-v-replication-automatic-failover-load-balancing/>)**

## Installation of the SafeKit / Hyper-V solution on Windows (hyperv.safe) {#installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe}

### Prerequisites {#prerequisites}

  * Hyper-V role installed on 2 Windows nodes (embedded for free in all Windows versions including Windows for PC).
  * Critical applications installed inside one or more virtual machines.
  * Maximum 32 virtual machines per Hyper-V host.
  * Total replicated data limited to a few terabytes — beyond this, resynchronization time becomes significant.
  * Minimum 1Gb/s interconnect between nodes (10Gb/s recommended for faster resynchronization).
  * IP failover requires both nodes on the same LAN or extended LAN (L2) — routed L3 networks not supported (except with 🛠️ [cloud load balancers](</resources/safekit-user-guide-82/#Cloud>)).



{{%  insert-safekit-siemens-license-en  %}}

{{%  insert-safekit-installation-package-windows-en app="Hyper-V" mod="hyperv"  %}}

{{%  insert-safekit-82-installation-module-windows-en app="Hyper-V" mod="hyperv"  %}}
 

## Step by step configuration of the SafeKit / Hyper-V solution {#step-by-step-configuration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-82-hyper-v-configuration-en app="Hyper-V" mod="hyperv"  %}}
 

## Demonstration of the SafeKit / Hyper-V solution {#demonstration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-hyperv-video-en  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}