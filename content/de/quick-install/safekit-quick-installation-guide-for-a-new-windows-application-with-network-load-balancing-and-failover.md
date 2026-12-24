---
title: "SafeKit installieren: Lastverteilung für Windows (farm.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-network-load-balancing-and-failover/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul farm.safe unter Windows für Netzwerk-Lastverteilung und Failover Ihrer Anwendung auf einer virtuellen IP."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für Windows, Einschränkungen SafeKit Hochverfügbarkeit, Übersicht über die SafeKit/Windows-Lösung, Installation der SafeKit/Windows-Lösung (farm.safe), Schritt-für-Schritt-Konfiguration der SafeKit/Windows-Lösung, Demonstration der SafeKit farm Lösung"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-of-the-safekit--windows-solution-farmsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 40 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Windows-Hochverfügbarkeit mit SafeKit: zwei Server mit Desktop-Anwendungen und Echtzeitreplikation, Benutzer über eine virtuelle IP verbunden"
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

# SafeKit installieren: Lastverteilung für Windows (farm.safe) {#install-safekit-for-windows-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Schritt für Schritt: Installieren Sie das SafeKit-Modul farm.safe unter Windows für Netzwerk-Lastverteilung und Failover Ihrer Anwendung auf einer virtuellen IP.

</div>

![Windows-Hochverfügbarkeit mit SafeKit: zwei Server mit Desktop-Anwendungen und Echtzeitreplikation, Benutzer über eine virtuelle IP verbunden](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![SafeKit installieren: Lastverteilung für Windows (farm.safe)](/images/de/safekit-farm-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-de app="Windows" mod="farm"  %}}
 

## Übersicht über die SafeKit/Windows-Lösung {#overview-of-the-safekit--windows-solution}

Die Lösung wird hier beschrieben: **💡 [SafeKit: All-in-One-Software für Lastausgleich und Hochverfügbarkeit Windows](</de/solutions/windows-load-balancing-failover/>)**.

## Installation der SafeKit/Windows-Lösung (farm.safe) {#installation-of-the-safekit--windows-solution-farmsafe}

### Voraussetzungen {#prerequisites}

  * Die Anwendung, die Sie in einer <span class="notranslate farm-term" translate="no">farm</span> bereitstellen möchten, muss auf mindestens zwei Knoten (virtuelle Maschinen oder physische Server) installiert sein.



{{%  insert-safekit-installation-package-windows-de app="" mod="farm"  %}}
 

Hinweis: Das generische Modul **farm.safe**, das Sie konfigurieren werden, ist im Paket enthalten.

## Schritt-für-Schritt-Konfiguration der SafeKit/Windows-Lösung {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-farm-configuration-de app="Windows" mod="farm"  %}}
 

## Demonstration der SafeKit <span class="notranslate farm-term" translate="no">farm</span> Lösung {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-de  %}}

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}