---
title: "Install SafeKit for Nedap AEOS high availability (nedap.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-with-nedap/"
description: "Step-by-step guide: install the SafeKit nedap.safe module for real-time replication and automatic failover of Nedap AEOS access control on Windows."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for Nedap, SafeKit High Availability Limitations, Overview of the SafeKit / Nedap solution, Installation of the SafeKit / Nedap solution on Windows (nedap.safe), Step by step configuration of the SafeKit / Nedap solution, Demonstration of the SafeKit mirror solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nedap-solution, installation-of-the-safekit--nedap-solution-on-windows-nedapsafe, step-by-step-configuration-of-the-safekit--nedap-solution, demonstration-of-the-safekit-mirror-solution"
image: "/images/en/safekit-high-availability-solutions-eacs.jpg"
display_image: "/images/en/safekit-high-availability-solutions-eacs.webp"
image_alt: "Electronic access control protected by SafeKit: badge reader and turnstile connected to two redundant servers with real-time replication"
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

# Install SafeKit for Nedap AEOS high availability (nedap.safe) {#install-safekit-for-nedap-aeos-high-availability-nedapsafe}

<div class="hero">

<div class="hero-copy">

Step-by-step guide: install the SafeKit nedap.safe module for real-time replication and automatic failover of Nedap AEOS access control on Windows.

See the information below for further details.

</div>

![Electronic access control protected by SafeKit: badge reader and turnstile connected to two redundant servers with real-time replication](/images/en/safekit-high-availability-solutions-eacs.webp)

</div>

![Install SafeKit for Nedap AEOS high availability (nedap.safe)](/images/en/safekit-nedap-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-en app="Nedap" mod="nedap"  %}}
 

**📘[Configuration of Nedap AOES with SafeKit (PDF)](</downloads/docs/NEDAP_AEOS_CLUSTER_SAFEKIT.pdf>)**: all details are in this document.

## Overview of the SafeKit / Nedap solution {#overview-of-the-safekit--nedap-solution}

The solution is described here: **💡[The Simplest Nedap High Availability: 2-Node Synchronous Replication & Failover](</solutions/nedap-high-availability-synchronous-replication-failover/>)**.

## Installation of the SafeKit / Nedap solution on Windows (nedap.safe) {#installation-of-the-safekit--nedap-solution-on-windows-nedapsafe}

### Prerequisites {#prerequisites}

  * You need Nedap AEOS and SQL installed on 2 nodes (virtual machines or physical servers).
  * With SQL Server on the same node as Nedap AEOS, configure the connection of Nedap AEOS to SQL with the virtual IP address and not with the physical IP address of the server. Else the failover will not work. SQL Server can be external, see the note below.


ℹ️ Note: SQL Server can be external. In this case, at step 4 during the step by step configuration:

  * remove the replication of SQL Data and Log folders,
  * remove the process checker on sqlservr.exe,
  * remove MSSQLServer from the SERVICES macro.


You can implement redundancy of the external SQL Server with 💡 [SafeKit and the sqlserver.safe module](</solutions/sql-server-high-availability-synchronous-replication-failover/>). In this case, configure the connection of Nedap AEOS to SQL with the virtual IP address of the sqlserver.safe module.


{{%  insert-safekit-installation-package-windows-en app="Nedap AEOS and SQL" mod="nedap"  %}}

{{%  insert-safekit-82-installation-module-windows-en app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## Step by step configuration of the SafeKit / Nedap solution {#step-by-step-configuration-of-the-safekit--nedap-solution}


{{%  insert-safekit-82-configuration-en app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## Demonstration of the SafeKit mirror solution {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-en  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}