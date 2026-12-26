---
title: "SafeKit mirror module: userconfig.xml and scripts"
canonical: "https://safekit.eviden.com/training/safekit-mirror-module/"
description: "The SafeKit mirror module in detail: restart scripts, internal parameters in userconfig.xml, and operation."
category: "training"
lang: "en"
topics: "Watch the video, Overview, What you will learn, Video chapters, Download the material, Related pages"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/SmWwVUYsx9Q/maxresdefault.jpg"
image_alt: "SafeKit mirror module: userconfig.xml and scripts"
schemaType: "TechArticle"
videos:
  - id: "SmWwVUYsx9Q"
    name: "SafeKit Mirror Module"
    description: "The SafeKit mirror module in detail: restart scripts, internal parameters in userconfig.xml, and operation."
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 1614
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Overview"
        start: 0
      - name: "Overview of userconfig.xml"
        start: 179
      - name: "Heartbeats (<hearbeat>)"
        start: 217
      - name: "Virtual IP address (<vip>)"
        start: 292
      - name: "Real-time file replication (<rfs>)"
        start: 583
      - name: "How real-time file replication works?"
        start: 738
      - name: "start_prim / stop_prim scripts"
        start: 965
      - name: "Mirror state transitions"
        start: 1146
---

# SafeKit mirror module: userconfig.xml and scripts {#safekit-mirror-module}

The SafeKit mirror module in detail: restart scripts, internal parameters in userconfig.xml, and operation.

## Watch the video {#watch-the-video}

{{< safekit-video >}}

## Overview {#overview}

The SafeKit mirror module in detail: restart scripts, internal parameters in userconfig.xml, and operation.

This is a deep dive for people who configure their own modules. It walks through the userconfig.xml file of a mirror module: the heartbeats, the virtual IP address, the real-time file replication and how it works, then the start_prim and stop_prim restart scripts and the mirror state transitions. Basic knowledge of the web console is recommended.

The video is divided into 8 chapters: Overview, Overview of userconfig.xml, Heartbeats (&lt;hearbeat&gt;), Virtual IP address (&lt;vip&gt;), Real-time file replication (&lt;rfs&gt;), How real-time file replication works?, start_prim / stop_prim scripts and Mirror state transitions.

The video lasts 26:54 and is in English. The powerpoint slides used in the video can be downloaded below. To go further, follow the related pages at the end of this page or take the free quizzes on the SafeKit training platform.

## What you will learn {#what-you-will-learn}

- The structure of userconfig.xml for a mirror module
- How heartbeats, the virtual IP address and real-time file replication are configured
- How the start_prim and stop_prim scripts work
- The mirror state transitions

## Video chapters {#chapters}

Click a chapter to open the video at this point on YouTube.

{{< safekit-video-chapters >}}

## Download the material {#download}

- [PowerPoint slides (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/6-mirror-module-en.pptx>)
- [SafeKit training platform](<https://training.my.evidian.com/>), with quizzes and free certification

## Related pages {#related}

- [Mirror cluster architecture](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
- [How a virtual IP address works](/best-practises/how-a-virtual-ip-address-works/)
- [Testing the primary/backup virtual IP address](/best-practises/test-primary-backup-vip-mirror/)
- [All SafeKit training videos](/training/)

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}
