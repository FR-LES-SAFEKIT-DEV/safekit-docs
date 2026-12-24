---
title: "SafeKit installieren: Lastverteilung für Linux (farm.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-network-load-balancing-and-failover/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul farm.safe unter Linux für Netzwerk-Lastverteilung und Failover Ihrer Anwendung auf einer virtuellen IP."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für Linux, Einschränkungen SafeKit Hochverfügbarkeit, Überblick über die SafeKit/Linux-Lösung, Installation der SafeKit/Linux-Lösung (farm.safe), Schritt-für-Schritt-Konfiguration der SafeKit/Linux-Lösung, Demonstration der SafeKit farm Lösung"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--linux-solution, installation-of-the-safekit--linux-solution-farmsafe, step-by-step-configuration-of-the-safekit--linux-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 40 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Linux-Hochverfügbarkeit mit SafeKit: zwei Server mit Befehlszeilenanwendungen und Echtzeitreplikation, Benutzer über eine virtuelle IP verbunden"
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

# SafeKit installieren: Lastverteilung für Linux (farm.safe) {#install-safekit-for-linux-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Schritt für Schritt: Installieren Sie das SafeKit-Modul farm.safe unter Linux für Netzwerk-Lastverteilung und Failover Ihrer Anwendung auf einer virtuellen IP.

</div>

![Linux-Hochverfügbarkeit mit SafeKit: zwei Server mit Befehlszeilenanwendungen und Echtzeitreplikation, Benutzer über eine virtuelle IP verbunden](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![SafeKit installieren: Lastverteilung für Linux (farm.safe)](/images/de/safekit-farm-linux-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-de app="Linux" mod="farm"  %}}
 

## Überblick über die SafeKit/Linux-Lösung {#overview-of-the-safekit--linux-solution}

Die Lösung wird hier beschrieben: **💡 [SafeKit: All-in-One-Software Linux Lastverteilung und Hochverfügbarkeit](</de/solutions/linux-load-balancing-failover/>)**.

## Installation der SafeKit/Linux-Lösung (farm.safe) {#installation-of-the-safekit--linux-solution-farmsafe}

### Voraussetzungen {#prerequisites}

  * Die Anwendung, die Sie in einer <span class="notranslate farm-term" translate="no">farm</span> bereitstellen möchten, muss auf mindestens zwei Knoten (virtuelle Maschinen oder physische Server) installiert sein.



{{%  insert-safekit-installation-package-linux-de app="" mod="farm"  %}}
 

Hinweis: Das generische Modul **farm.safe**, das Sie konfigurieren werden, ist im Paket enthalten.

## Schritt-für-Schritt-Konfiguration der SafeKit/Linux-Lösung {#step-by-step-configuration-of-the-safekit--linux-solution}


{{%  insert-safekit-82-farm-configuration-de app="Linux" mod="farm"  %}}
 

## Demonstration der SafeKit <span class="notranslate farm-term" translate="no">farm</span> Lösung {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-de  %}}

{{%  insert-safekit-hub-de app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-de  %}}