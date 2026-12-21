---
title: "Power outages and network isolation in a cluster"
canonical: "https://safekit.eviden.com/best-practises/power-outage-and-network-isolation-in-a-cluster/"
description: "How a high availability cluster handles power outages and network isolation: SafeKit split-brain checker and automatic resynchronization protect your data."
category: "best-practises"
lang: "en"
topics: "What are the different scenarios in case of network isolation in a cluster?, What are the different scenarios in case of power outage in a cluster?"
hashpart: "isolation, what-are-the-different-scenarios-in-case-of-power-outage-in-a-cluster"
image: "/images/en/safekit-power-outage-and-network-isolation-in-a-cluster.jpg"
display_image: "/images/en/safekit-power-outage-and-network-isolation-in-a-cluster.webp"
image_alt: "Power outage on one server room and broken network link between two cluster servers, the second server keeps running"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Power outages and network isolation in a cluster {#power-outages-and-network-isolation-in-a-cluster}

<div class="hero">

<div class="hero-copy">

How a high availability cluster handles power outages and network isolation: SafeKit split-brain checker and automatic resynchronization protect your data.

</div>

![Power outage on one server room and broken network link between two cluster servers, the second server keeps running](/images/en/safekit-power-outage-and-network-isolation-in-a-cluster.webp)

</div>

![SafeKit cluster: failover after a power outage and split-brain protection during network isolation](/images/en/cluster-power-outage-network-isolation.svg "w:512")

{{%  insert-safekit-network-isolation-en  %}}
 

## What are the different scenarios in case of power outage in a cluster? {#what-are-the-different-scenarios-in-case-of-power-outage-in-a-cluster}

In the following scenarios, node 1 is initially the primary node. Node 2 is initially the secondary node.

### Primary node power outage {#primary-node-power-outage}

When a power outage stops only the primary node:

  * SafeKit automatically fails over to the secondary node. Node 2 becomes ALONE and restarts the application.
  * When node 1 reboots, it resynchronizes the replicated data. Then it becomes SECOND.
  * If needed, an administrator can swap the primary and secondary roles.


### Secondary node power outage {#secondary-node-power-outage}

When a power outage stops only the secondary node:

  * No failover occurs. Node 1 becomes ALONE. The application continues to run on node 1.
  * When node 2 reboots, it resynchronizes the replicated data. Then it becomes SECOND.


### Power outage on both nodes - case 1 {#general-power-outage---case-1}

When a power outage stops both nodes, the default behavior is as follows:

  * Both nodes go to the STOP state.
  * When node 1 reboots, it does not go to the ALONE state. It does not restart the application. It cannot know whether its data is up to date. So it goes to the WAIT state and waits for the other node to restart.
  * When node 2 reboots, both nodes return to their previous states: PRIM and SECOND.


### Power outage on both nodes - case 2 {#general-power-outage---case-2}

When a power outage stops both nodes, the behavior with the `syncdelta` parameter is as follows:

  * In this example, `syncdelta` is set to 10 minutes in the configuration. A node can then start even if its data is up to 10 minutes behind the last synchronization.
  * When node 1 reboots within 10 minutes of the power outage, it goes to the ALONE state. It restarts the application.
  * When node 2 reboots, it resynchronizes the replicated data. Then it becomes SECOND.
  * Note: if node 2 reboots first, it becomes ALONE. Node 1 then becomes SECOND when it starts.



{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}