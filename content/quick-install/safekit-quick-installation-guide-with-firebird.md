---
title: "Install SafeKit for Firebird high availability (firebird.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-with-firebird/"
description: "Step-by-step guide: install the SafeKit firebird.safe module for real-time replication and automatic failover of Firebird on Windows or Linux."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for Firebird, SafeKit High Availability Limitations, Overview of the SafeKit / Firebird solution, Installation of the SafeKit / Firebird solution on Windows and Linux (firebird.safe), Step by step configuration of the SafeKit / Firebird solution, Demonstration of the SafeKit mirror solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--firebird-solution, installation-of-the-safekit--firebird-solution-on-windows-and-linux-firebirdsafe, step-by-step-configuration-of-the-safekit--firebird-solution, demonstration-of-the-safekit-mirror-solution"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below"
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

# Install SafeKit for Firebird high availability (firebird.safe) {#install-safekit-for-firebird-high-availability-firebirdsafe}

<div class="hero">

<div class="hero-copy">

This guide explains how to install and configure the SafeKit firebird.safe module to protect Firebird with synchronous replication and automatic failover.

Follow the steps below to set up a two-server mirror cluster without shared storage.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Install SafeKit for Firebird high availability (firebird.safe)](/images/en/safekit-firebird-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-en app="Firebird" mod="firebird"  %}}
 

## Overview of the SafeKit / Firebird solution {#overview-of-the-safekit--firebird-solution}

The solution is described here: **💡[The Simplest Firebird High Availability: 2-Node Synchronous Replication & Failover](</solutions/firebird-high-availability-synchronous-replication-failover/>)**.

## Installation of the SafeKit / Firebird solution on Windows and Linux (firebird.safe) {#installation-of-the-safekit--firebird-solution-on-windows-and-linux-firebirdsafe}

### Prerequisites {#prerequisites}

  * You need Firebird installed on 2 nodes (virtual machines or physical servers).



{{%  insert-safekit-installation-package-windows-en app="Firebird" mod="firebird"  %}}

{{%  insert-safekit-82-installation-module-windows-en app="Firebird" mod="firebird"  %}}

{{%  insert-safekit-installation-package-linux-en app="Firebird" mod="firebird"  %}}

{{%  insert-safekit-82-installation-module-linux-en app="Firebird" mod="firebird"  %}}
 

## Step by step configuration of the SafeKit / Firebird solution {#step-by-step-configuration-of-the-safekit--firebird-solution}


{{%  insert-safekit-82-configuration-en app="Firebird" mod="firebird"  %}}
 

## Demonstration of the SafeKit mirror solution {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-en  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}