---
title: "SafeKit installieren: Lastverteilung für NGINX (farm.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-with-nginx-with-network-load-balancing-and-failover/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul farm.safe unter Windows oder Linux für Netzwerk-Lastverteilung und Failover von NGINX-Servern."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für NGINX, Einschränkungen SafeKit Hochverfügbarkeit, Überblick über die SafeKit/NGINX Lösung, Installation der SafeKit/NGINX-Lösung unter Windows und Linux (farm.safe), Schritt-für-Schritt-Konfiguration der SafeKit/NGINX-Lösung, Demonstration der SafeKit farm Lösung"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nginx-solution, installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--nginx-solution, demonstration-of-the-safekit-farm-solution"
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

# SafeKit installieren: Lastverteilung für NGINX (farm.safe) {#install-safekit-for-nginx-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Schritt für Schritt: Installieren Sie das SafeKit-Modul farm.safe unter Windows oder Linux für Netzwerk-Lastverteilung und Failover von NGINX-Servern.

</div>

![Webserver-Farm mit SafeKit: Internetverkehr wird auf vier Webserver verteilt, die Benutzer auf allen Geräten bedienen](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![SafeKit installieren: Lastverteilung für NGINX (farm.safe)](/images/de/safekit-farm-nginx-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-de app="NGINX" mod="farm"  %}}
 

## Überblick über die SafeKit/NGINX Lösung {#overview-of-the-safekit--nginx-solution}

Die Lösung wird hier beschrieben: **💡 [SafeKit: All-in-One NGINX Load Balancing & High Availability Software](</de/solutions/nginx-the-simplest-load-balancing-cluster-with-failover/>)**.

## Installation der SafeKit/NGINX-Lösung unter Windows und Linux (farm.safe) {#installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe}

### Voraussetzungen {#prerequisites}

  * Sie benötigen NGINX auf zwei oder mehr Knoten (virtuelle Maschinen oder physische Server) installiert ist.



{{%  insert-safekit-installation-package-windows-de app="NGINX" mod="farm"  %}}

{{%  insert-safekit-installation-package-linux-de app="NGINX" mod="farm"  %}}
 

Hinweis: Das generische Modul **farm.safe**, das Sie konfigurieren werden, ist im Paket enthalten.

## Schritt-für-Schritt-Konfiguration der SafeKit/NGINX-Lösung {#step-by-step-configuration-of-the-safekit--nginx-solution}


{{%  insert-safekit-82-farm-configuration-de app="NGINX" mod="farm"  %}}
 

## Demonstration der SafeKit <span class="notranslate farm-term" translate="no">farm</span> Lösung {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-de  %}}

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}