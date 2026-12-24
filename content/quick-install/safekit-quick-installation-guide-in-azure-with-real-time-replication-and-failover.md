---
title: "Install SafeKit for Azure high availability (mirror.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-in-azure-with-real-time-replication-and-failover/"
description: "Step-by-step guide: install the SafeKit mirror.safe module in Azure for real-time replication and failover between two Windows or Linux virtual machines."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for Azure, SafeKit High Availability Limitations, Overview of the SafeKit / Azure mirror solution, Installation of the SafeKit / Azure mirror solution on Windows and Linux (mirror.safe), Step by step configuration of the SafeKit / Azure mirror solution, Demonstration of the SafeKit mirror solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-mirror-solution, installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--azure-mirror-solution, demonstration-of-the-safekit-mirror-solution"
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
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# Install SafeKit for Azure high availability (mirror.safe) {#install-safekit-for-azure-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Step-by-step guide: install the SafeKit mirror.safe module in Azure for real-time replication and failover between two Windows or Linux virtual machines.

Follow the steps below to configure SafeKit for your cloud environment.

</div>

![Cloud high availability with SafeKit: two servers in two cloud availability zones with real-time replication and failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![Install SafeKit for Azure high availability (mirror.safe)](/images/en/safekit-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-en app="Azure" mod="mirror"  %}}
 

## Overview of the SafeKit / Azure mirror solution {#overview-of-the-safekit--azure-mirror-solution}

The solution is described here: **💡[Microsoft Azure High Availability: SafeKit Synchronous Replication & Failover](</solutions/azure-high-availability-cluster-synchronous-replication-failover/>)**.

## Installation of the SafeKit / Azure mirror solution on Windows and Linux (mirror.safe) {#installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe}

### Configuration of the Microsoft Azure load balancer {#configuration-of-the-microsoft-azure-load-balancer}

The load balancer must be configured if you want to implement a virtual IP address.  
And the load balancer must be configured to periodically send health packets to nodes.  
For that, SafeKit provides a health check which runs inside the nodes and which

  * returns OK when the mirror module state is PRIM (green) or ALONE (green)
  * returns NOT FOUND in all other states


You must configure the Microsoft Azure load balancer with:

  * HTTP protocol
  * port 9010, the SafeKit web server port
  * URL /var/modules/mirror/ready.txt (if mirror is the module name that you will deploy later)


For more information, see [the configuration of the Microsoft Azure load balancer](<https://learn.microsoft.com/en-us/azure/load-balancer/>). 


⚠️ Do not configure a virtual IP address at step 4 in the step by step configuration below. The virtual IP address is already set in the Microsoft Azure load balancer. Setting a virtual IP at step 4 is useful for on-premise configuration only.

### Configuration of the Microsoft Azure network security {#configuration-of-the-microsoft-azure-network-security}

The network security must be configured to enable communications for the following protocols and ports:

  * UDP - 4800 for the safeadmin service (between SafeKit nodes)
  * UDP - 8888 for the module heartbeat (between SafeKit nodes)
  * TCP – 5600 for the module real time file replication (between SafeKit nodes)
  * TCP – 9010 for the load-balancer health check and for the SafeKit web console running in the http mode
  * TCP – 9001 to configure the https mode for the console
  * TCP – 9453 for the SafeKit web console running in https mode



{{%  insert-safekit-installation-package-windows-en app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-en app="" mod="mirror"  %}}
 

Note: the generic **mirror.safe** module that you are going to configure is delivered inside the package.

## Step by step configuration of the SafeKit / Azure mirror solution {#step-by-step-configuration-of-the-safekit--azure-mirror-solution}


{{%  insert-safekit-82-configuration-en app="Windows" mod="mirror"  %}}
 

## Demonstration of the SafeKit mirror solution {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-en  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}