---
title: "Installer SafeKit pour l’équilibrage de charge Apache (apachefarm.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-with-network-load-balancing-and-failover/"
description: "Guide pas à pas : installez le module SafeKit apache_farm.safe sous Windows ou Linux pour l’équilibrage de charge réseau et le basculement des serveurs web Apache."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour Apache, Limitations de la haute disponibilité SafeKit, Présentation de la solution SafeKit/Apache, Installation de la solution SafeKit/Apache sous Windows et Linux (apachefarm.safe), Configuration pas à pas de la solution SafeKit/Apache, Démonstration de la solution farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--apache-solution, installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe, step-by-step-configuration-of-the-safekit--apache-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 38 expressions"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "Ferme de serveurs web avec SafeKit : trafic internet réparti entre quatre serveurs web desservant les utilisateurs sur tous leurs appareils"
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

# Installer SafeKit pour l’équilibrage de charge Apache (apache_farm.safe) {#install-safekit-for-apache-load-balancing-apache_farmsafe}

<div class="hero">

<div class="hero-copy">

Guide pas à pas : installez le module SafeKit apache_farm.safe sous Windows ou Linux pour l’équilibrage de charge réseau et le basculement des serveurs web Apache.

</div>

![Ferme de serveurs web avec SafeKit : trafic internet réparti entre quatre serveurs web desservant les utilisateurs sur tous leurs appareils](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![Installer SafeKit pour l’équilibrage de charge Apache (apachefarm.safe)](/images/fr/safekit-farm-apache-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-fr app="Apache" mod="apache_farm"  %}}
 

## Présentation de la solution SafeKit/Apache {#overview-of-the-safekit--apache-solution}

La solution est décrite ici : **💡 [SafeKit : Logiciel tout-en-un d’équilibrage de charge et de haute disponibilité Apache](</fr/solutions/apache-load-balancing-failover-2/>)**.

## Installation de la solution SafeKit/Apache sous Windows et Linux (apache_farm.safe) {#installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe}

### Prérequis {#prerequisites}

  * Vous devez avoir Apache installé sur au moins deux nœuds (machines virtuelles ou serveurs physiques).



{{%  insert-safekit-installation-package-windows-fr app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-fr app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-installation-package-linux-fr app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-linux-fr app="Apache" mod="apache_farm"  %}}
 

## Configuration pas à pas de la solution SafeKit/Apache {#step-by-step-configuration-of-the-safekit--apache-solution}


{{%  insert-safekit-82-farm-configuration-fr app="Apache" mod="apache_farm"  %}}
 

## Démonstration de la solution <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-fr  %}}

{{%  insert-safekit-hub-fr app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-fr  %}}