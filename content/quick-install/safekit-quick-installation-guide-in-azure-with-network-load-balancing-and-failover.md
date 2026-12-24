---
title: "Install SafeKit for Azure load balancing (farm.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-in-azure-with-network-load-balancing-and-failover/"
description: "Step-by-step guide: install the SafeKit farm.safe module in Azure, where it checks application health for the Azure load balancer and handles failover."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for Azure, SafeKit High Availability Limitations, Overview of the SafeKit / Azure solution, Installation of the SafeKit / Azure solution on Windows and Linux (farm.safe), Step by step configuration of the SafeKit / Azure solution, Demonstration of the SafeKit farm solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-solution, installation-of-the-safekit--azure-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--azure-solution, demonstration-of-the-safekit-farm-solution"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Cloud high availability with SafeKit: two servers in two cloud availability zones with real-time replication and failover"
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

# Install SafeKit for Azure load balancing (farm.safe) {#install-safekit-for-azure-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Step-by-step guide: install the SafeKit farm.safe module in Azure, where it checks application health for the Azure load balancer and handles failover.

Follow the steps below to configure SafeKit for your cloud environment.

</div>

![Cloud high availability with SafeKit: two servers in two cloud availability zones with real-time replication and failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![Install SafeKit for Azure load balancing (farm.safe)](/images/en/safekit-farm-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-en app="Azure" mod="farm"  %}}
 

## Overview of the SafeKit / Azure solution {#overview-of-the-safekit--azure-solution}

The solution is described here: **💡[SafeKit: Microsoft Azure Load Balancing & Application High Availability <span class="notranslate farm-term" translate="no">Farm</span> Cluster](</solutions/azure-load-balancing-cluster-failover/>)**.

## Installation of the SafeKit / Azure solution on Windows and Linux (farm.safe) {#installation-of-the-safekit--azure-solution-on-windows-and-linux-farmsafe}

### Configuration of the Microsoft Azure load balancer {#configuration-of-the-microsoft-azure-load-balancer}

The load balancer must be configured with a virtual IP address.  
And the load balancer must be configured to periodically send health packets to nodes.  
For that, SafeKit provides a health check which runs inside the nodes and which

  * returns OK when the <span class="notranslate farm-term" translate="no">farm</span> module state is UP (green)
  * returns NOT FOUND in all other states


You must configure the Microsoft Azure load balancer with:

  * HTTP protocol
  * port 9010, the SafeKit web server port
  * URL /var/modules/farm/ready.txt (if <span class="notranslate farm-term" translate="no">farm</span> is the module name that you will deploy later)


For more information, see [the configuration of the Microsoft Azure load balancer](<https://learn.microsoft.com/en-us/azure/load-balancer/>). 


⚠️ Do not configure a virtual IP address and load balancing rules at step 4 in the step by step configuration below. The virtual IP address and load balancing rules are already set in the Microsoft Azure load balancer. Setting a virtual IP and load balancing rules at step 4 is useful for on-premise configuration only.

### Configuration of the Microsoft Azure network security {#configuration-of-the-microsoft-azure-network-security}

The network security must be configured to enable communications for the following protocols and ports:

  * UDP - 4800 for the safeadmin service (between SafeKit nodes)
  * UDP - 4803 for the heartbeats inside the <span class="notranslate farm-term" translate="no">farm</span> module (between SafeKit nodes)
  * TCP – 9010 for the load-balancer health check and for the SafeKit web console running in the http mode
  * TCP – 9001 to configure the https mode for the console
  * TCP – 9453 for the SafeKit web console running in https mode



{{%  insert-safekit-installation-package-windows-en app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-en app="" mod="mirror"  %}}
 

Note: the generic **farm.safe** module that you are going to configure is delivered inside the package.

## Step by step configuration of the SafeKit / Azure solution {#step-by-step-configuration-of-the-safekit--azure-solution}


{{%  insert-safekit-82-farm-configuration-en app="" mod="farm"  %}}
 

## Demonstration of the SafeKit <span class="notranslate farm-term" translate="no">farm</span> solution {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-en  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}