---
title: "Installer SafeKit pour la haute disponibilité Linux (mirror.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/"
description: "Guide pas à pas : installez le module SafeKit mirror.safe sous Linux pour la réplication en temps réel et le basculement automatique de votre application sur deux serveurs."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour Linux, Limitations de la haute disponibilité SafeKit, Présentation de la solution SafeKit/Linux, Installation de la solution SafeKit/Linux (mirror.safe), Configuration pas à pas de la solution SafeKit/Linux, Démonstration de la solution mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--linux-solution, installation-of-the-safekit--linux-solution-mirrorsafe, step-by-step-configuration-of-the-safekit--linux-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 38 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Haute disponibilité Linux avec SafeKit : deux serveurs exécutant des applications en ligne de commande avec réplication en temps réel, utilisateurs connectés via une IP virtuelle"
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

# Installer SafeKit pour la haute disponibilité Linux (mirror.safe) {#install-safekit-for-linux-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guide pas à pas : installez le module SafeKit mirror.safe sous Linux pour la réplication en temps réel et le basculement automatique de votre application sur deux serveurs.

</div>

![Haute disponibilité Linux avec SafeKit : deux serveurs exécutant des applications en ligne de commande avec réplication en temps réel, utilisateurs connectés via une IP virtuelle](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![Installer SafeKit pour la haute disponibilité Linux (mirror.safe)](/images/fr/safekit-linux-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-fr app="Linux" mod="mirror"  %}}
 

## Présentation de la solution SafeKit/Linux {#overview-of-the-safekit--linux-solution}

La solution est décrite ici : **💡 [La haute disponibilité Linux la plus simple : réplication synchrone et basculement à 2 nœuds](</fr/solutions/linux-high-availability-software-synchronous-replication-failover/>).  
**

## Installation de la solution SafeKit/Linux (mirror.safe) {#installation-of-the-safekit--linux-solution-mirrorsafe}

### Prérequis {#prerequisites}

  * L’application que vous souhaitez redémarrer dans SafeKit doit être installée sur 2 nœuds (machines virtuelles ou serveurs physiques).



{{%  insert-safekit-installation-package-linux-fr app="" mod="mirror"  %}}
 

Remarque : le module générique **mirror.safe** que vous allez configurer est fourni dans le package.

## Configuration pas à pas de la solution SafeKit/Linux {#step-by-step-configuration-of-the-safekit--linux-solution}


{{%  insert-safekit-82-configuration-fr app="Linux" mod="mirror"  %}}
 

## Démonstration de la solution mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-fr  %}}

{{%  insert-safekit-hub-fr app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-fr  %}}