---
title: "Install SafeKit for KVM high availability (kvm.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-with-kvm/"
aliases:
  - "/safekit-quick-installation-guide-with-kvm/"
description: "Step-by-step guide: install the SafeKit kvm.safe module for VM-level high availability, with replication and failover of KVM virtual machines on Linux."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for KVM, SafeKit High Availability Limitations, Overview of the SafeKit / KVM solution, Installation of the SafeKit / KVM solution on Linux (kvm.safe), Step by step configuration of the SafeKit / KVM solution, Demonstration of a VM-level high availability solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--kvm-solution, installation-of-the-safekit--kvm-solution-on-linux-kvmsafe, step-by-step-configuration-of-the-safekit--kvm-solution, demonstration-of-a-vm-level-high-availability-solution"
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

# Install SafeKit for KVM high availability (kvm.safe) {#install-safekit-for-kvm-high-availability-kvmsafe}

<div class="hero">

<div class="hero-copy">

Step-by-step guide: install the SafeKit kvm.safe module for VM-level high availability, with replication and failover of KVM virtual machines on Linux.

</div>

![Virtual machine high availability with SafeKit: virtual machines replicated between two hypervisor hosts and restarted on the second host after a failure](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Install SafeKit for KVM high availability (kvm.safe)](/images/en/safekit-kvm-5-1024-install.svg "w:512")

To run several virtual machines in an active-active cluster, deploy the **kvm.safe** module several times under different names, one module for each virtual machine. Apply this installation guide once for each module, with the name of the virtual machine. You can then choose the primary server of each module to share the load between the two servers.

![SafeKit KVM active-active cluster: VM 1 is primary on server 1 and VM 2 on server 2, each replicated in real time to the other server](/images/en/safekit-kvm-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-en app="KVM" mod="kvm"  %}}
 

## Overview of the SafeKit / KVM solution {#overview-of-the-safekit--kvm-solution}

The solution is described here: **💡[Simple Linux KVM High Availability without Shared Storage](</solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)**

## Installation of the SafeKit / KVM solution on Linux (kvm.safe) {#installation-of-the-safekit--kvm-solution-on-linux-kvmsafe}

### Prerequisites {#prerequisites}

  * KVM installed on 2 Linux nodes.
  * Critical applications installed inside one or more virtual machines.
  * Maximum 32 virtual machines per KVM host.
  * Total replicated data limited to a few terabytes — beyond this, resynchronization time becomes significant.
  * Minimum 1Gb/s interconnect between nodes (10Gb/s recommended for faster resynchronization).
  * IP failover requires both nodes on the same LAN or extended LAN (L2) — routed L3 networks not supported (except with 🛠️ [cloud load balancers](</resources/safekit-user-guide-82/#Cloud>)).



{{%  insert-safekit-installation-package-linux-en app="KVM" mod="kvm"  %}}

{{%  insert-safekit-82-installation-module-linux-en app="KVM" mod="kvm"  %}}
 

## Step by step configuration of the SafeKit / KVM solution {#step-by-step-configuration-of-the-safekit--kvm-solution}


{{%  insert-safekit-82-kvm-configuration-en app="KVM" mod="kvm"  %}}
 

## Demonstration of a VM-level high availability solution {#demonstration-of-a-vm-level-high-availability-solution}


{{%  insert-safekit-hyperv-video-en  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}