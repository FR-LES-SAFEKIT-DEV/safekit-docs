---
title: "Install SafeKit for IIS load balancing (iisfarm.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-with-iis-with-network-load-balancing-and-failover/"
description: "Step-by-step guide: install the SafeKit iis_farm.safe module on Windows for network load balancing and failover of IIS web servers on a virtual IP."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for IIS, SafeKit High Availability Limitations, Overview of the SafeKit / IIS solution, Installation of the SafeKit / IIS solution on Windows (iisfarm.safe), Step by step configuration of the SafeKit / IIS solution, Demonstration of the SafeKit farm solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--iis-solution, installation-of-the-safekit--iis-solution-on-windows-iis_farmsafe, step-by-step-configuration-of-the-safekit--iis-solution, demonstration-of-the-safekit-farm-solution"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "Web server farm with SafeKit: internet traffic load balanced across four web servers serving users on every device"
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

# Install SafeKit for IIS load balancing (iis_farm.safe) {#install-safekit-for-iis-load-balancing-iis_farmsafe}

<div class="hero">

<div class="hero-copy">

Step-by-step guide: install the SafeKit iis_farm.safe module on Windows for network load balancing and failover of IIS web servers on a virtual IP.

</div>

![Web server farm with SafeKit: internet traffic load balanced across four web servers serving users on every device](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![Install SafeKit for IIS load balancing (iisfarm.safe)](/images/en/safekit-farm-iis-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-en app="IIS" mod="iis_farm"  %}}
 

## Overview of the SafeKit / IIS solution {#overview-of-the-safekit--iis-solution}

The solution is described here: **💡[SafeKit: All-in-One IIS Load Balancing & High Availability Software](</solutions/iis-load-balancing-failover/>)**.

## Installation of the SafeKit / IIS solution on Windows (iis_farm.safe) {#installation-of-the-safekit--iis-solution-on-windows-iis_farmsafe}

### Prerequisites {#prerequisites}

  * You need IIS installed on 2 nodes or more (virtual machines or physical servers).



{{%  insert-safekit-installation-package-windows-en app="IIS" mod="iis_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-en app="IIS" mod="iis_farm"  %}}
 

## Step by step configuration of the SafeKit / IIS solution {#step-by-step-configuration-of-the-safekit--iis-solution}


{{%  insert-safekit-82-farm-configuration-en app="IIS" mod="iis_farm"  %}}
 

## Demonstration of the SafeKit <span class="notranslate farm-term" translate="no">farm</span> solution {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-en  %}}

{{%  insert-safekit-hub-en app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-en  %}}