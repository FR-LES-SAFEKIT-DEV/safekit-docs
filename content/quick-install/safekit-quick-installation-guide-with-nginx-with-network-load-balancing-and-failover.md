---
title: "Install SafeKit for NGINX load balancing (farm.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-with-nginx-with-network-load-balancing-and-failover/"
description: "Step-by-step guide: install the SafeKit farm.safe module on Windows or Linux for network load balancing and failover of NGINX servers."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for NGINX, SafeKit High Availability Limitations, Overview of the SafeKit / NGINX solution, Installation of the SafeKit / NGINX solution on Windows and Linux (farm.safe), Step by step configuration of the SafeKit / NGINX solution, Demonstration of the SafeKit farm solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nginx-solution, installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--nginx-solution, demonstration-of-the-safekit-farm-solution"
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

# Install SafeKit for NGINX load balancing (farm.safe) {#install-safekit-for-nginx-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Step-by-step guide: install the SafeKit farm.safe module on Windows or Linux for network load balancing and failover of NGINX servers.

</div>

![Web server farm with SafeKit: internet traffic load balanced across four web servers serving users on every device](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![Install SafeKit for NGINX load balancing (farm.safe)](/images/en/safekit-farm-nginx-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-en app="NGINX" mod="farm"  %}}
 

## Overview of the SafeKit / NGINX solution {#overview-of-the-safekit--nginx-solution}

The solution is described here: **💡[SafeKit: All-in-One NGINX Load Balancing & High Availability Software](</solutions/nginx-the-simplest-load-balancing-cluster-with-failover/>)**.

## Installation of the SafeKit / NGINX solution on Windows and Linux (farm.safe) {#installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe}

### Prerequisites {#prerequisites}

  * You need NGINX installed on 2 nodes or more (virtual machines or physical servers).



{{%  insert-safekit-installation-package-windows-en app="NGINX" mod="farm"  %}}

{{%  insert-safekit-installation-package-linux-en app="NGINX" mod="farm"  %}}
 

Note: the generic **farm.safe** module that you are going to configure is delivered inside the package.

## Step by step configuration of the SafeKit / NGINX solution {#step-by-step-configuration-of-the-safekit--nginx-solution}


{{%  insert-safekit-82-farm-configuration-en app="NGINX" mod="farm"  %}}
 

## Demonstration of the SafeKit <span class="notranslate farm-term" translate="no">farm</span> solution {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-en  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}