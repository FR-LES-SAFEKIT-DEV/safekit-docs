---
title: "Installer SafeKit pour l’équilibrage de charge Windows (farm.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-network-load-balancing-and-failover/"
description: "Guide pas à pas : installez le module SafeKit farm.safe sous Windows pour l’équilibrage de charge réseau et le basculement de votre application sur une IP virtuelle."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour Windows, Limitations de la haute disponibilité SafeKit, Présentation de la solution SafeKit/Windows, Installation de la solution SafeKit/Windows (farm.safe), Configuration pas à pas de la solution SafeKit/Windows, Démonstration de la solution farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-of-the-safekit--windows-solution-farmsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 38 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Haute disponibilité Windows avec SafeKit : deux serveurs exécutant des applications de bureau avec réplication en temps réel, utilisateurs connectés via une IP virtuelle"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Deploying High-Availability Farm Clusters"
    description: "In this demonstration, we will show how SafeKit implements a farm cluster with network load balancing and automatic failover.0:00 Deploy and manage a farm cl..."
    uploadDate: "2026-02-26"
    duration: 304
---

# Installer SafeKit pour l’équilibrage de charge Windows (farm.safe) {#install-safekit-for-windows-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Guide pas à pas : installez le module SafeKit farm.safe sous Windows pour l’équilibrage de charge réseau et le basculement de votre application sur une IP virtuelle.

</div>

![Haute disponibilité Windows avec SafeKit : deux serveurs exécutant des applications de bureau avec réplication en temps réel, utilisateurs connectés via une IP virtuelle](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![Installer SafeKit pour l’équilibrage de charge Windows (farm.safe)](/images/fr/safekit-farm-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-fr app="Windows" mod="farm"  %}}
 

## Présentation de la solution SafeKit/Windows {#overview-of-the-safekit--windows-solution}

La solution est décrite ici : **💡 [SafeKit : Logiciel tout-en-un d’équilibrage de charge et de haute disponibilité Windows](</fr/solutions/windows-load-balancing-failover/>)**.

## Installation de la solution SafeKit/Windows (farm.safe) {#installation-of-the-safekit--windows-solution-farmsafe}

### Prérequis {#prerequisites}

  * L’application que vous souhaitez installer dans une <span class="notranslate farm-term" translate="no">farm</span> doit être installée sur au moins deux nœuds (machines virtuelles ou serveurs physiques).



{{%  insert-safekit-installation-package-windows-fr app="" mod="farm"  %}}
 

Remarque : le module générique **farm.safe** que vous allez configurer est fourni dans le package.

## Configuration pas à pas de la solution SafeKit/Windows {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-farm-configuration-fr app="Windows" mod="farm"  %}}
 

## Démonstration de la solution <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-fr  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}