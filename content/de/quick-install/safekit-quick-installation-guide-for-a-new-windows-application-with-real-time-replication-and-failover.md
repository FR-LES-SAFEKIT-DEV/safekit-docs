---
title: "SafeKit installieren: Hochverfügbarkeit für Windows (mirror.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul mirror.safe unter Windows für Echtzeit-Replikation und automatisches Failover Ihrer Anwendung auf zwei Servern."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für Windows, Einschränkungen SafeKit Hochverfügbarkeit, Übersicht über die SafeKit/Windows-Lösung, Installation auf den SafeKit/Windows-Lösungen (mirror.safe), Schritt-für-Schritt-Konfiguration der SafeKit/Windows-Lösung, Demonstration der SafeKit mirror"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-on-the-safekit--windows-solutions-mirrorsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-mirror-solution"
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
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# SafeKit installieren: Hochverfügbarkeit für Windows (mirror.safe) {#install-safekit-for-windows-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Schritt für Schritt: Installieren Sie das SafeKit-Modul mirror.safe unter Windows für Echtzeit-Replikation und automatisches Failover Ihrer Anwendung auf zwei Servern.

</div>

![Windows-Hochverfügbarkeit mit SafeKit: zwei Server mit Desktop-Anwendungen und Echtzeitreplikation, Benutzer über eine virtuelle IP verbunden](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![SafeKit installieren: Hochverfügbarkeit für Windows (mirror.safe)](/images/de/safekit-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-de app="Windows" mod="mirror"  %}}
 

## Übersicht über die SafeKit/Windows-Lösung {#overview-of-the-safekit--windows-solution}

Die Lösung wird hier beschrieben: **💡 [Die einfachste Hochverfügbarkeit Windows: synchrone Replikation und Failover mit 2 Knoten](</de/solutions/windows-high-availability-software-synchronous-replication-failover/>)**

## Installation auf den SafeKit/Windows-Lösungen (mirror.safe) {#installation-on-the-safekit--windows-solutions-mirrorsafe}

### Voraussetzungen {#prerequisites}

  * Die Anwendung, die Sie in SafeKit neu starten möchten, muss auf 2 Knoten (virtuelle Maschinen oder physische Server) installiert sein.



{{%  insert-safekit-installation-package-windows-de app="" mod="mirror"  %}}
 

Hinweis: Das generische Modul **mirror.safe**, das Sie konfigurieren werden, wird im Paket mitgeliefert.

## Schritt-für-Schritt-Konfiguration der SafeKit/Windows-Lösung {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-configuration-de app="Windows" mod="mirror"  %}}
 

## Demonstration der SafeKit mirror {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-de  %}}

{{%  insert-safekit-hub-de app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-de  %}}