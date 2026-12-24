---
title: "Install SafeKit for Linux load balancing (farm.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-network-load-balancing-and-failover/"
description: "Step-by-step guide: install the SafeKit farm.safe module on Linux for network load balancing and failover of your application on a virtual IP."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for Linux, SafeKit High Availability Limitations, Overview of the SafeKit / Linux solution, Installation of the SafeKit / Linux solution (farm.safe), Step by step configuration of the SafeKit / Linux solution, Demonstration of the SafeKit farm solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--linux-solution, installation-of-the-safekit--linux-solution-farmsafe, step-by-step-configuration-of-the-safekit--linux-solution, demonstration-of-the-safekit-farm-solution"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Linux high availability with SafeKit: two servers with command-line applications and real-time replication, users connected through a virtual IP"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Deploying High-Availability Farm Clusters"
    description: "In this demonstration, we will show how SafeKit implements a farm cluster with network load balancing and automatic failover.0:00 Deploy and manage a farm cl..."
    uploadDate: "2026-02-26"
    duration: 304
---

# Install SafeKit for Linux load balancing (farm.safe) {#install-safekit-for-linux-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Step-by-step guide: install the SafeKit farm.safe module on Linux for network load balancing and failover of your application on a virtual IP.

</div>

![Linux high availability with SafeKit: two servers with command-line applications and real-time replication, users connected through a virtual IP](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![Install SafeKit for Linux load balancing (farm.safe)](/images/en/safekit-farm-linux-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-en app="Linux" mod="farm"  %}}
 

## Overview of the SafeKit / Linux solution {#overview-of-the-safekit--linux-solution}

The solution is described here: **💡[SafeKit: All-in-One Linux Load Balancing & High Availability Software](</solutions/linux-load-balancing-failover/>)**.

## Installation of the SafeKit / Linux solution (farm.safe) {#installation-of-the-safekit--linux-solution-farmsafe}

### Prerequisites {#prerequisites}

  * You need the application that you want to put in a <span class="notranslate farm-term" translate="no">farm</span> installed on 2 nodes or more (virtual machines or physical servers).



{{%  insert-safekit-installation-package-linux-en app="" mod="farm"  %}}
 

Note: the generic **farm.safe** module that you are going to configure is delivered inside the package.

## Step by step configuration of the SafeKit / Linux solution {#step-by-step-configuration-of-the-safekit--linux-solution}


{{%  insert-safekit-82-farm-configuration-en app="Linux" mod="farm"  %}}
 

## Demonstration of the SafeKit <span class="notranslate farm-term" translate="no">farm</span> solution {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-en  %}}

{{%  insert-safekit-hub-en app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-en  %}}