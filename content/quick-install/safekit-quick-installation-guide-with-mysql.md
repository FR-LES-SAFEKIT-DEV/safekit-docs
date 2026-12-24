---
title: "Install SafeKit for MySQL high availability (mysql.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-with-mysql/"
description: "Step-by-step guide: install the SafeKit mysql.safe module for real-time replication and automatic failover of MySQL on Windows or Linux."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for MySQL, SafeKit High Availability Limitations, Overview of the SafeKit / MySQL solution, Installation of the SafeKit / MySQL solution on Windows and Linux (mysql.safe), Step by step configuration of the SafeKit / MySQL Server solution, Demonstration of the SafeKit mirror solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--mysql-solution, installation-of-the-safekit--mysql-solution-on-windows-and-linux-mysqlsafe, step-by-step-configuration-of-the-safekit--mysql-server-solution, demonstration-of-the-safekit-mirror-solution"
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

# Install SafeKit for MySQL high availability (mysql.safe) {#install-safekit-for-mysql-high-availability-mysqlsafe}

<div class="hero">

<div class="hero-copy">

This guide explains how to install and configure the SafeKit mysql.safe module to protect MySQL with synchronous replication and automatic failover.

Follow the steps below to set up a two-server mirror cluster without shared storage.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Install SafeKit for MySQL high availability (mysql.safe)](/images/en/safekit-mysql-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-en app="MySQL" mod="mysql"  %}}
 

## Overview of the SafeKit / MySQL solution {#overview-of-the-safekit--mysql-solution}

The solution is described here: **💡[The Simplest MySQL High Availability: 2-Node Synchronous Replication & Failover](</solutions/mysql-high-availability-synchronous-replication-failover/>)**.

## Installation of the SafeKit / MySQL solution on Windows and Linux (mysql.safe) {#installation-of-the-safekit--mysql-solution-on-windows-and-linux-mysqlsafe}

### Prerequisites {#prerequisites}

  * You need MySQL installed on 2 nodes (virtual machines or physical servers).



{{%  insert-safekit-installation-package-windows-en app="MySQL" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-windows-en app="MySQL" mod="mysql"  %}}

{{%  insert-safekit-installation-package-linux-en app="MySQL" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-linux-en app="MySQL" mod="mysql"  %}}
 

## Step by step configuration of the SafeKit / MySQL Server solution {#step-by-step-configuration-of-the-safekit--mysql-server-solution}


{{%  insert-safekit-82-configuration-en app="MySQL" mod="mysql"  %}}
 

## Demonstration of the SafeKit mirror solution {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-en  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}