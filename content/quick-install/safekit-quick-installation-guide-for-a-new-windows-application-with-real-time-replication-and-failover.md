---
title: "Install SafeKit for Windows high availability (mirror.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/"
description: "Step-by-step guide: install the SafeKit mirror.safe module on Windows for real-time replication and automatic failover of your application on two servers."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for Windows, SafeKit High Availability Limitations, Overview of the SafeKit / Windows solution, Installation on the SafeKit / Windows solutions (mirror.safe), Step by step configuration of the SafeKit / Windows solution, Demonstration of the SafeKit mirror solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-on-the-safekit--windows-solutions-mirrorsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-mirror-solution"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Windows high availability with SafeKit: two servers running desktop applications with real-time replication, users connected through a virtual IP"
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

# Install SafeKit for Windows high availability (mirror.safe) {#install-safekit-for-windows-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Step-by-step guide: install the SafeKit mirror.safe module on Windows for real-time replication and automatic failover of your application on two servers.

</div>

![Windows high availability with SafeKit: two servers running desktop applications with real-time replication, users connected through a virtual IP](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![Install SafeKit for Windows high availability (mirror.safe)](/images/en/safekit-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-en app="Windows" mod="mirror"  %}}
 

## Overview of the SafeKit / Windows solution {#overview-of-the-safekit--windows-solution}

The solution is described here: **💡[The Simplest Windows High Availability: 2-Node Synchronous Replication & Failover](</solutions/windows-high-availability-software-synchronous-replication-failover/>)**

## Installation on the SafeKit / Windows solutions (mirror.safe) {#installation-on-the-safekit--windows-solutions-mirrorsafe}

### Prerequisites {#prerequisites}

  * You need the application that you want to restart in SafeKit installed on 2 nodes (virtual machines or physical servers).



{{%  insert-safekit-installation-package-windows-en app="" mod="mirror"  %}}
 

Note: the generic **mirror.safe** module that you are going to configure is delivered inside the package.

## Step by step configuration of the SafeKit / Windows solution {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-configuration-en app="Windows" mod="mirror"  %}}
 

## Demonstration of the SafeKit mirror solution {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-en  %}}

{{%  insert-safekit-hub-en app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-en  %}}