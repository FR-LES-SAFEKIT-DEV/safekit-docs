---
title: "Installer SafeKit pour la haute disponibilité Firebird (firebird.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-with-firebird/"
description: "Guide pas à pas : installez le module SafeKit firebird.safe pour la réplication en temps réel et le basculement automatique de Firebird sous Windows ou Linux."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour Firebird, Limitations de la haute disponibilité SafeKit, Présentation de la solution SafeKit/Firebird, Installation de la solution SafeKit/Firebird sous Windows et Linux (firebird.safe), Configuration pas à pas de la solution SafeKit/Firebird, Démonstration de la solution mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--firebird-solution, installation-of-the-safekit--firebird-solution-on-windows-and-linux-firebirdsafe, step-by-step-configuration-of-the-safekit--firebird-solution, demonstration-of-the-safekit-mirror-solution"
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

# Installer SafeKit pour la haute disponibilité Firebird (firebird.safe) {#install-safekit-for-firebird-high-availability-firebirdsafe}

<div class="hero">

<div class="hero-copy">

Ce guide explique comment installer et configurer le module SafeKit firebird.safe pour protéger Firebird avec la réplication synchrone et le basculement automatique.

Suivez les étapes ci-dessous pour mettre en place un cluster Mirror à deux serveurs sans stockage partagé.

</div>

![Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Installer SafeKit pour la haute disponibilité Firebird (firebird.safe)](/images/fr/safekit-firebird-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-fr app="Firebird" mod="firebird"  %}}
 

## Présentation de la solution SafeKit/Firebird {#overview-of-the-safekit--firebird-solution}

La solution est décrite ici : **💡 [La haute disponibilité la plus simple Firebird : réplication synchrone et basculement à 2 nœuds](</fr/solutions/firebird-high-availability-synchronous-replication-failover/>)**.

## Installation de la solution SafeKit/Firebird sous Windows et Linux (firebird.safe) {#installation-of-the-safekit--firebird-solution-on-windows-and-linux-firebirdsafe}

### Prérequis {#prerequisites}

  * Vous devez avoir Firebird installé sur 2 nœuds (machines virtuelles ou serveurs physiques).



{{%  insert-safekit-installation-package-windows-fr app="Firebird" mod="firebird"  %}}

{{%  insert-safekit-82-installation-module-windows-fr app="Firebird" mod="firebird"  %}}

{{%  insert-safekit-installation-package-linux-fr app="Firebird" mod="firebird"  %}}

{{%  insert-safekit-82-installation-module-linux-fr app="Firebird" mod="firebird"  %}}
 

## Configuration pas à pas de la solution SafeKit/Firebird {#step-by-step-configuration-of-the-safekit--firebird-solution}


{{%  insert-safekit-82-configuration-fr app="Firebird" mod="firebird"  %}}
 

## Démonstration de la solution mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-fr  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}