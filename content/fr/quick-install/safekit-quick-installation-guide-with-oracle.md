---
title: "Installer SafeKit pour la haute disponibilité Oracle (oracle.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-with-oracle/"
description: "Guide pas à pas : installez le module SafeKit oracle.safe pour la réplication en temps réel et le basculement automatique des bases Oracle sous Windows ou Linux."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour Oracle, Limitations de la haute disponibilité SafeKit, Présentation de la solution SafeKit/Oracle, Installation de la solution SafeKit/Oracle sous Windows et Linux (oracle.safe), Configuration pas à pas de la solution SafeKit/Oracle, Démonstration de la solution mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--oracle-solution, installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe, step-by-step-configuration-of-the-safekit--oracle-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 38 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous"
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

# Installer SafeKit pour la haute disponibilité Oracle (oracle.safe) {#install-safekit-for-oracle-high-availability-oraclesafe}

<div class="hero">

<div class="hero-copy">

Ce guide explique comment installer et configurer le module SafeKit oracle.safe pour protéger Oracle avec la réplication synchrone et le basculement automatique.

Suivez les étapes ci-dessous pour mettre en place un cluster Mirror à deux serveurs sans stockage partagé.

</div>

![Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Installer SafeKit pour la haute disponibilité Oracle (oracle.safe)](/images/fr/safekit-oracle-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-fr app="Oracle" mod="oracle"  %}}
 

## Présentation de la solution SafeKit/Oracle {#overview-of-the-safekit--oracle-solution}

La solution est décrite ici : **💡 [La haute disponibilité la plus simple Oracle : réplication synchrone et basculement à 2 nœuds](</fr/solutions/oracle-high-availability-synchronous-replication-failover/>)**.

## Installation de la solution SafeKit/Oracle sous Windows et Linux (oracle.safe) {#installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe}

### Prérequis {#prerequisites}

  * Vous devez avoir Oracle installé sur 2 nœuds (machines virtuelles ou serveurs physiques).



{{%  insert-safekit-installation-package-windows-fr app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-windows-fr app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-installation-package-linux-fr app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-linux-fr app="Oracle" mod="oracle"  %}}
 

## Configuration pas à pas de la solution SafeKit/Oracle {#step-by-step-configuration-of-the-safekit--oracle-solution}


{{%  insert-safekit-82-configuration-fr app="Oracle" mod="oracle"  %}}
 

## Démonstration de la solution mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-fr  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}