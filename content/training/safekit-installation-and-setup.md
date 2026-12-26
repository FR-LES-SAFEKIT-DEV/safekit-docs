---
title: "SafeKit installation and setup"
canonical: "https://safekit.eviden.com/training/safekit-installation-and-setup/"
description: "The installation of SafeKit: package installation, configuration of the nodes in the cluster, and the upgrade procedure."
category: "training"
lang: "en"
topics: "Watch the video, Overview, What you will learn, Video chapters, Download the material, Related pages"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/iP8sd28GBnM/maxresdefault.jpg"
image_alt: "SafeKit installation and setup"
schemaType: "TechArticle"
videos:
  - id: "iP8sd28GBnM"
    name: "SafeKit Installation"
    description: "The installation of SafeKit: package installation, configuration of the nodes in the cluster, and the upgrade procedure."
    uploadDate: "2026-02-28T00:00:00+01:00"
    duration: 865
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Overview"
        start: 0
      - name: "Prerequisites"
        start: 47
      - name: "Install the SafeKit Package"
        start: 223
      - name: "Configure SafeKit Nodes"
        start: 363
      - name: "Upgrade"
        start: 647
---
# SafeKit installation and setup {#safekit-installation-and-setup}

The installation of SafeKit: package installation, configuration of the nodes in the cluster, and the upgrade procedure.

## Watch the video {#watch-the-video}

{{< safekit-video >}}

## Overview {#overview}

SafeKit is installed on two nodes, which can be virtual machines or physical servers running Windows or Linux. This video covers the whole procedure, from the prerequisites to the upgrade of an existing cluster.

**On Windows**, run the installer, select **Set console credentials and firewall rules now**, then set a password for the **admin** user of the SafeKit console. Set the same password on all nodes. The default installation directory is `C:/safekit/`: exclude it from antivirus scans, together with all the replicated folders.

**On Linux**, download the `safekit_xx.bin` package and execute it to extract the rpm and the `safekitinstall` script, then execute `safekitinstall`. Answer **yes** to the automatic firewall configuration and set the password for the web console and the default user **admin**, again identical on all nodes.

Installation packages are available for Windows Intel 64-bit (EXE and MSI), Linux Intel 64-bit and Linux ARM 64-bit. The free version includes all SafeKit features, and permanent license keys can be activated at the end of the trial without uninstalling the package.

- Supported operating system versions: [À compléter]
- Network ports to open between the nodes: [À compléter]
- Administrator rights required for the installation: [À compléter]

At the end of the video, the nodes are configured in the SafeKit cluster and you know how to upgrade SafeKit. For the installation of a specific application, follow the [quick installation guides](/quick-install/).

## What you will learn {#what-you-will-learn}

- The prerequisites to check before installing
- How to install the SafeKit package
- How to configure the SafeKit nodes
- How to upgrade SafeKit

## Video chapters {#chapters}

Click a chapter to open the video at this point on YouTube.

{{< safekit-video-chapters >}}

## Download the material {#download}

- [PowerPoint slides (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/3-install-setup-en.pptx>)
- [SafeKit training platform](<https://training.my.evidian.com/>), with quizzes and free certification

## Related pages {#related}

- [Quick installation guides](/quick-install/)
- [Quick installation guide for a new Windows application with real-time replication](/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
- [Quick installation guide for a new Linux application with real-time replication](/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
- [SafeKit user's guide](/resources/safekit-user-guide-82/)
- [SafeKit free trial](/resources/safekit-free-trial/)
- [All SafeKit training videos](/training/)

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}
