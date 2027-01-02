---
title: "Comment créer des serveurs redondants par logiciel"
canonical: "https://safekit.eviden.com/fr/best-practises/how-to-implement-redundant-servers-with-a-simple-software-windows-linux/"
aliases:
  - "/best-practises/comment-mettre-en-oeuvre-des-serveurs-redondants-avec-un-simple-logiciel-windows-linux/"
  - "/comment-mettre-en-oeuvre-des-serveurs-redondants-avec-un-simple-logiciel-windows-linux/"
  - "/produits/haute-disponibilite-logiciel-clustering-application/comment-mettre-en-oeuvre-des-serveurs-redondants-avec-un-simple-logiciel-windows-linux/"
  - "/qu-est-ce-qu-un-cluster-informatique-simple-et-economique/"
description: "Serveurs redondants par le seul logiciel : SafeKit assure réplication en temps réel et basculement automatique sous Windows et Linux, sans disque partagé."
category: "best-practises"
lang: "fr"
topics: "Comment mettre en œuvre des serveurs redondants actifs/passifs avec réplication en temps réel et basculement ?, Comment mettre en œuvre des serveurs redondants actifs/actifs avec équilibrage de charge réseau et basculement ?"
hashpart: "how-to-implement-activepassive-redundant-servers-with-real-time-replication-and-failover, how-to-implement-activeactive-redundant-servers-with-network-load-balancing-and-failover"
translation: "translate_md 2026-11-19.2 | glossaire 2026-11-19.30 | Translation LLM | 59 expressions"
image: "/images/en/safekit-how-to-implement-redundant-servers.jpg"
display_image: "/images/en/safekit-how-to-implement-redundant-servers.webp"
image_alt: "Deux serveurs redondants protégés par le logiciel SafeKit avec réplication en temps réel et basculement"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Comment créer des serveurs redondants par logiciel {#how-to-set-up-redundant-servers-with-software-only}

<div class="hero">

<div class="hero-copy">

Serveurs redondants par le seul logiciel : SafeKit assure réplication en temps réel et basculement automatique sous Windows et Linux, sans disque partagé.

</div>

![Deux serveurs redondants protégés par le logiciel SafeKit avec réplication en temps réel et basculement](/images/en/safekit-how-to-implement-redundant-servers.webp)

</div>

![Serveurs redondants avec SafeKit sous Windows et Linux : réplication et basculement actif/passif, ou répartition des sessions TCP actif/actif](/images/fr/redundant-servers-with-software-only.svg "w:728")

## Comment mettre en œuvre des serveurs redondants actifs/passifs avec réplication en temps réel et basculement ? {#how-to-implement-activepassive-redundant-servers-with-real-time-replication-and-failover}

### Le cluster mirror SafeKit {#the-safekit-mirror-cluster}

Dans un cluster mirror, le logiciel SafeKit est installé sur deux serveurs. Les serveurs sont physiques ou virtuels. Ils fonctionnent sous Windows ou Linux, sur site ou dans le cloud. Le serveur principal est le serveur actif. Il exécute l’application critique. Le serveur secondaire est un serveur redondant passif. Il reçoit en temps réel toutes les modifications apportées par l’application dans ses fichiers. Les clients se connectent à une [adresse IP virtuelle](</fr/best-practises/how-a-virtual-ip-address-works/#virtual-ip-same-subnet-failover>). Si le serveur principal tombe en panne, SafeKit redémarre automatiquement l’application critique sur le serveur secondaire. Ce serveur devient principal et prend en charge l’adresse IP virtuelle. Lorsque le serveur en panne redémarre, SafeKit resynchronise automatiquement ses données. Ce serveur devient alors le serveur redondant passif, en état secondaire.

## Comment mettre en œuvre des serveurs redondants actifs/actifs avec équilibrage de charge réseau et basculement ? {#how-to-implement-activeactive-redundant-servers-with-network-load-balancing-and-failover}

### Le cluster <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#the-safekit-farm-cluster}

Dans un cluster <span class="notranslate farm-term" translate="no">farm</span>, le logiciel SafeKit est installé sur plusieurs serveurs redondants. Les serveurs exécutent Windows ou Linux, sur site ou dans le cloud. Tous les serveurs redondants sont actifs. Ils exécutent la même application frontale critique. Les clients se connectent à une [adresse IP virtuelle](</fr/best-practises/how-a-virtual-ip-address-works/#vip-load-balancing-same-subnet>). Les sessions TCP sont réparties entre tous les serveurs redondants. Si un serveur tombe en panne, SafeKit reconfigure automatiquement la répartition de la charge des sessions TCP entre les serveurs actifs restants. Lorsque le serveur défaillant redémarre, SafeKit le réintègre automatiquement en tant que serveur redondant actif. Ce serveur reçoit alors de nouvelles sessions TCP.


{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}