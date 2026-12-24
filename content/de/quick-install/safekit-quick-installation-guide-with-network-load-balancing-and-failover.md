---
title: "SafeKit installieren: Lastverteilung für Apache (apachefarm.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-with-network-load-balancing-and-failover/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul apache_farm.safe unter Windows oder Linux für Netzwerk-Lastverteilung und Failover von Apache-Webservern."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für Apache, Einschränkungen SafeKit Hochverfügbarkeit, Übersicht über die SafeKit/Apache-Lösung, Installation der SafeKit/Apache-Lösung unter Windows und Linux (apachefarm.safe), Schritt-für-Schritt-Konfiguration der SafeKit/Apache-Lösung, Demonstration der SafeKit farm Lösung"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--apache-solution, installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe, step-by-step-configuration-of-the-safekit--apache-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 40 expressions"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "Webserver-Farm mit SafeKit: Internetverkehr wird auf vier Webserver verteilt, die Benutzer auf allen Geräten bedienen"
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

# SafeKit installieren: Lastverteilung für Apache (apache_farm.safe) {#install-safekit-for-apache-load-balancing-apache_farmsafe}

<div class="hero">

<div class="hero-copy">

Schritt für Schritt: Installieren Sie das SafeKit-Modul apache_farm.safe unter Windows oder Linux für Netzwerk-Lastverteilung und Failover von Apache-Webservern.

</div>

![Webserver-Farm mit SafeKit: Internetverkehr wird auf vier Webserver verteilt, die Benutzer auf allen Geräten bedienen](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![SafeKit installieren: Lastverteilung für Apache (apachefarm.safe)](/images/de/safekit-farm-apache-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-de app="Apache" mod="apache_farm"  %}}
 

## Übersicht über die SafeKit/Apache-Lösung {#overview-of-the-safekit--apache-solution}

Die Lösung wird hier beschrieben: **💡 [SafeKit: All-in-One-Software Apache Lastenausgleich und Hochverfügbarkeit](</de/solutions/apache-load-balancing-failover-2/>)**.

## Installation der SafeKit/Apache-Lösung unter Windows und Linux (apache_farm.safe) {#installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe}

### Voraussetzungen {#prerequisites}

  * Sie benötigen Apache auf zwei oder mehr Knoten (virtuelle Maschinen oder physische Server) installiert ist.



{{%  insert-safekit-installation-package-windows-de app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-de app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-installation-package-linux-de app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-linux-de app="Apache" mod="apache_farm"  %}}
 

## Schritt-für-Schritt-Konfiguration der SafeKit/Apache-Lösung {#step-by-step-configuration-of-the-safekit--apache-solution}


{{%  insert-safekit-82-farm-configuration-de app="Apache" mod="apache_farm"  %}}
 

## Demonstration der SafeKit <span class="notranslate farm-term" translate="no">farm</span> Lösung {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-de  %}}

{{%  insert-safekit-hub-de app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-de  %}}