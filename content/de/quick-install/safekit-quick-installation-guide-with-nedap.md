---
title: "SafeKit installieren: Hochverfügbarkeit für Nedap AEOS (nedap.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-with-nedap/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul nedap.safe für Echtzeit-Replikation und automatisches Failover der Zutrittskontrolle Nedap AEOS unter Windows."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für Nedap, Einschränkungen SafeKit Hochverfügbarkeit, Überblick über die SafeKit/Nedap-Lösung, Installation der SafeKit/Nedap-Lösung unter Windows (nedap.safe), Schritt-für-Schritt-Konfiguration der SafeKit/Nedap-Lösung, Demonstration der SafeKit mirror"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nedap-solution, installation-of-the-safekit--nedap-solution-on-windows-nedapsafe, step-by-step-configuration-of-the-safekit--nedap-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 40 expressions"
image: "/images/en/safekit-high-availability-solutions-eacs.jpg"
display_image: "/images/en/safekit-high-availability-solutions-eacs.webp"
image_alt: "Mit SafeKit geschützte elektronische Zugangskontrolle: Kartenleser und Drehkreuz an zwei redundante Server mit Echtzeitreplikation angeschlossen"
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

# SafeKit installieren: Hochverfügbarkeit für Nedap AEOS (nedap.safe) {#install-safekit-for-nedap-aeos-high-availability-nedapsafe}

<div class="hero">

<div class="hero-copy">

Schritt für Schritt: Installieren Sie das SafeKit-Modul nedap.safe für Echtzeit-Replikation und automatisches Failover der Zutrittskontrolle Nedap AEOS unter Windows.

Weitere Einzelheiten finden Sie in den folgenden Informationen.

</div>

![Mit SafeKit geschützte elektronische Zugangskontrolle: Kartenleser und Drehkreuz an zwei redundante Server mit Echtzeitreplikation angeschlossen](/images/en/safekit-high-availability-solutions-eacs.webp)

</div>

![SafeKit installieren: Hochverfügbarkeit für Nedap AEOS (nedap.safe)](/images/de/safekit-nedap-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-de app="Nedap" mod="nedap"  %}}
 

**📘 [Konfiguration von Nedap AOES mit SafeKit (PDF)](</downloads/docs/NEDAP_AEOS_CLUSTER_SAFEKIT.pdf>)**: Alle Details finden Sie in diesem Dokument.

## Überblick über die SafeKit/Nedap-Lösung {#overview-of-the-safekit--nedap-solution}

Die Lösung wird hier beschrieben: **💡 [Die einfachste Nedap Hochverfügbarkeit: synchrone Replikation und Failover mit 2 Knoten](</de/solutions/nedap-high-availability-synchronous-replication-failover/>)**.

## Installation der SafeKit/Nedap-Lösung unter Windows (nedap.safe) {#installation-of-the-safekit--nedap-solution-on-windows-nedapsafe}

### Voraussetzungen {#prerequisites}

  * Sie benötigen Nedap AEOS und SQL, die auf 2 Knoten (virtuelle Maschinen oder physische Server) installiert sind.
  * Wenn SQL Server auf demselben Knoten wie Nedap AEOS wird, konfigurieren Sie die Verbindung von Nedap AEOS zu SQL mit der virtuellen IP-Adresse und nicht mit der physischen IP-Adresse des Servers. Andernfalls funktioniert das Failover nicht. SQL Server kann extern sein, siehe den Hinweis unten.


ℹ️ Hinweis: SQL Server kann extern sein. In diesem Fall gehen Sie bei Schritt 4 der schrittweisen Konfiguration wie folgt vor:

  * die Replikation der SQL-Daten- und Protokollordner entfernen,
  * Entfernen Sie die Prozessprüfung für sqlservr.exe
  * Entfernen Sie MSSQLServer aus dem Makro SERVICES.


Sie können die Redundanz des externen SQL Server mit 💡 [SafeKit und dem sqlserver.safe-Modul](</de/solutions/sql-server-high-availability-synchronous-replication-failover/>) implementieren. Konfigurieren Sie in diesem Fall die Verbindung von Nedap AEOS zu SQL mit der virtuellen IP-Adresse des sqlserver.safe-Moduls.


{{%  insert-safekit-installation-package-windows-de app="Nedap AEOS and SQL" mod="nedap"  %}}

{{%  insert-safekit-82-installation-module-windows-de app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## Schritt-für-Schritt-Konfiguration der SafeKit/Nedap-Lösung {#step-by-step-configuration-of-the-safekit--nedap-solution}


{{%  insert-safekit-82-configuration-de app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## Demonstration der SafeKit mirror {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-de  %}}

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}