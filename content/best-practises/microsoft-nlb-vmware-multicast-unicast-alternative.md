---
title: "Microsoft NLB load balancing and the SafeKit alternative"
canonical: "https://safekit.eviden.com/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Microsoft NLB load balancing may require special switch or router settings. SafeKit load balancing needs none on the same Layer 2 network and IP subnet."
category: "best-practises"
lang: "en"
topics: "Microsoft NLB multicast mode, Microsoft NLB multicast with IGMP, Microsoft NLB unicast mode, Alternative with SafeKit, How does the SafeKit farm cluster work for Windows?"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, safekit-farm-cluster"
image: "/images/en/safekit-microsoft-nlb-alternative.jpg"
display_image: "/images/en/safekit-microsoft-nlb-alternative.webp"
image_alt: "Microsoft NLB requires a network administrator to configure the router, while the SafeKit farm cluster balances traffic across three servers with no network setup"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Microsoft NLB load balancing and the SafeKit alternative {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

Microsoft NLB load balancing may require special switch or router settings. SafeKit load balancing needs none on the same Layer 2 network and IP subnet.

</div>

![Microsoft NLB requires a network administrator to configure the router, while the SafeKit farm cluster balances traffic across three servers with no network setup](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Microsoft NLB network configuration requirements compared with SafeKit load balancing on the same Layer 2 network](/images/en/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing (NLB) distributes incoming traffic between Windows servers through a shared virtual IP address. It supports three operation modes: **unicast**, **multicast** and **multicast with IGMP**. Each mode has different network requirements, whether the servers are physical or virtual. Depending on the mode and network infrastructure, NLB requires special switch or router configuration. In contrast, SafeKit requires no special switch or router configuration, provided that all cluster servers share the same Layer 2 network and IP subnet.

## Microsoft NLB multicast mode {#microsoft-nlb-multicast-mode}

In multicast mode, NLB associates the cluster's virtual IP address with a multicast MAC address. Each server keeps its own network adapter MAC address.

The network infrastructure must be configured to deliver traffic to every cluster node:

  * **Static ARP entry:** on the router or Layer 3 switch that routes traffic to the virtual IP address, map that IP address to the NLB multicast MAC address.
  * **Static MAC forwarding entries:** on the switches, map the multicast MAC address to the ports leading to the cluster nodes. For virtual servers, include the relevant hypervisor uplinks.

ARP entries associate IP addresses with MAC addresses; MAC forwarding entries associate MAC addresses with switch ports. They are different settings. Without the appropriate configuration, switches may flood traffic to unnecessary ports or drop packets.

## Microsoft NLB multicast with IGMP {#microsoft-nlb-igmp-multicast-mode}

In IGMP multicast mode, NLB nodes announce their membership of a multicast group. Switches with **IGMP snooping** can use these announcements to identify the ports that need cluster traffic, instead of relying on manually configured static MAC forwarding entries.

This mode requires compatible network equipment and a correctly configured IGMP environment. It does not automatically remove every ARP or routing requirement: check the switch and router manufacturer's guidance.

## Microsoft NLB unicast mode {#microsoft-nlb-unicast-mode}

In unicast mode, NLB replaces the MAC address of each cluster-facing network adapter with a common cluster MAC address.

This mode is simple to configure, but switches cannot learn a single destination port for the cluster traffic in the usual way. They may therefore forward that traffic to multiple ports. This **unicast flooding** can consume bandwidth outside the cluster. A dedicated VLAN can limit its impact.

In virtual environments, the virtual switch must also support the MAC address behavior required by NLB. Additional settings depend on the hypervisor; for example, Hyper-V requires MAC address spoofing for this configuration.

For the requirements of all three modes, see Microsoft's [Configure network infrastructure to support the NLB operation mode](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-network-to-support-nlb-operation-mode>).

## Alternative with SafeKit {#alternative-with-safekit}

SafeKit provides software-based network load balancing and automatic failover through a [virtual IP address](</best-practises/how-a-virtual-ip-address-works/>). The application runs on several servers, and network filters on those servers distribute incoming connections.

Unlike Microsoft NLB multicast mode, SafeKit does not require multicast configuration or static ARP entries for the cluster. This simplifies deployment on supported physical and virtual infrastructures.

SafeKit requires all cluster servers to be on the same Layer 2 network and IP subnet: a LAN, or a VLAN extended between remote sites. It does not require special switch or router configuration.

See [Testing the virtual IP address of a SafeKit farm cluster](</best-practises/test-load-balancing-vip-farm/>) to verify connection distribution and virtual IP rerouting when the dispatching server changes.


{{%  insert-safekit-farm-en app="Windows"  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}