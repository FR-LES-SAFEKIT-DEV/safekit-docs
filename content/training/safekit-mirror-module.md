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

The SafeKit mirror module in detail: restart scripts, internal parameters in userconfig.xml, and how the module operates, from heartbeats to state transitions.

This is a deep dive for people who configure their own modules. It walks through the userconfig.xml file of a mirror module: the heartbeats, the virtual IP address, the real-time file replication and how it works, then the start_prim and stop_prim restart scripts and the mirror state transitions. Basic knowledge of the web console is recommended.

The video is divided into 8 chapters: Overview, Overview of userconfig.xml, Heartbeats (<hearbeat>), Virtual IP address (<vip>), Real-time file replication (<rfs>), How real-time file replication works?, start_prim / stop_prim scripts and Mirror state transitions.

The video lasts 26:54 and is in English. The powerpoint slides used in the video can be downloaded below. To go further, follow the related pages at the end of this page or take the free quizzes on the SafeKit training platform.

## What you will learn {#what-you-will-learn}

- The structure of userconfig.xml for a mirror module
- How heartbeats, the virtual IP address and real-time file replication are configured
- How the start_prim and stop_prim scripts work
- The mirror state transitions

## Video chapters {#chapters}

Click a chapter to open the video at this point on YouTube.

  - 🎬 [Overview](<https://www.youtube.com/watch?v=SmWwVUYsx9Q&t=0s>) (2:59)
  - 🎬 [Overview of userconfig.xml](<https://www.youtube.com/watch?v=SmWwVUYsx9Q&t=179s>) (0:38)
  - 🎬 [Heartbeats (&lt;hearbeat&gt;)](<https://www.youtube.com/watch?v=SmWwVUYsx9Q&t=217s>) (1:15)
  - 🎬 [Virtual IP address (&lt;vip&gt;)](<https://www.youtube.com/watch?v=SmWwVUYsx9Q&t=292s>) (4:51)
  - 🎬 [Real-time file replication (&lt;rfs&gt;)](<https://www.youtube.com/watch?v=SmWwVUYsx9Q&t=583s>) (2:35)
  - 🎬 [How real-time file replication works?](<https://www.youtube.com/watch?v=SmWwVUYsx9Q&t=738s>) (3:47)
  - 🎬 [start_prim / stop_prim scripts](<https://www.youtube.com/watch?v=SmWwVUYsx9Q&t=965s>) (3:01)
  - 🎬 [Mirror state transitions](<https://www.youtube.com/watch?v=SmWwVUYsx9Q&t=1146s>) (7:46)
- <span class="notranslate farm-term" translate="no">Farm</span> module: 🎬 [video](<https://www.youtube.com/watch?v=tFYXIa_KRHc>) (16:16) 
  - 🎬 [Overview](<https://www.youtube.com/watch?v=tFYXIa_KRHc&t=0s>) (2:05)
  - 🎬 [Overview of userconfig.xml](<https://www.youtube.com/watch?v=tFYXIa_KRHc&t=125s>) (0:36)
  - 🎬 [<span class="notranslate farm-term" translate="no">Farm</span> heartbeats (&lt;farm&gt;)](<https://www.youtube.com/watch?v=tFYXIa_KRHc&t=161s>) (0:34)
  - 🎬 [Virtual IP address and load balancing rules (&lt;vip&gt;)](<https://www.youtube.com/watch?v=tFYXIa_KRHc&t=195s>) (6:03)
  - 🎬 [start_both / stop_both scripts](<https://www.youtube.com/watch?v=tFYXIa_KRHc&t=558s>) (2:37)
  - 🎬 [<span class="notranslate farm-term" translate="no">Farm</span> state transitions](<https://www.youtube.com/watch?v=tFYXIa_KRHc&t=715s>) (4:21)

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

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}
