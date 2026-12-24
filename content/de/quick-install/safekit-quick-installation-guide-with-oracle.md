---
title: "SafeKit installieren: Hochverfügbarkeit für Oracle (oracle.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-with-oracle/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul oracle.safe für Echtzeit-Replikation und automatisches Failover von Oracle-Datenbanken unter Windows oder Linux."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für Oracle, Einschränkungen SafeKit Hochverfügbarkeit, Überblick über die SafeKit/Oracle-Lösung, Installation der SafeKit/Oracle-Lösung unter Windows und Linux (oracle.safe), Schritt-für-Schritt-Konfiguration der SafeKit/Oracle-Lösung, Demonstration der SafeKit mirror"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--oracle-solution, installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe, step-by-step-configuration-of-the-safekit--oracle-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 40 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen"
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

# SafeKit installieren: Hochverfügbarkeit für Oracle (oracle.safe) {#install-safekit-for-oracle-high-availability-oraclesafe}

<div class="hero">

<div class="hero-copy">

Diese Anleitung erklärt, wie Sie das SafeKit-Modul oracle.safe installieren und konfigurieren, um Oracle durch synchrone Replikation und automatisches Failover zu schützen.

Befolgen Sie die folgenden Schritte, um einen Mirror-Cluster mit zwei Servern ohne gemeinsamen Speicher einzurichten.

</div>

![Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit installieren: Hochverfügbarkeit für Oracle (oracle.safe)](/images/de/safekit-oracle-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-de app="Oracle" mod="oracle"  %}}
 

## Überblick über die SafeKit/Oracle-Lösung {#overview-of-the-safekit--oracle-solution}

Die Lösung wird hier beschrieben: **💡 [Die einfachste Oracle Hochverfügbarkeit: synchrone Replikation und Failover mit 2 Knoten](</de/solutions/oracle-high-availability-synchronous-replication-failover/>)**.

## Installation der SafeKit/Oracle-Lösung unter Windows und Linux (oracle.safe) {#installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe}

### Voraussetzungen {#prerequisites}

  * Sie benötigen Oracle, das auf 2 Knoten (virtuelle Maschinen oder physische Server) installiert ist.



{{%  insert-safekit-installation-package-windows-de app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-windows-de app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-installation-package-linux-de app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-linux-de app="Oracle" mod="oracle"  %}}
 

## Schritt-für-Schritt-Konfiguration der SafeKit/Oracle-Lösung {#step-by-step-configuration-of-the-safekit--oracle-solution}


{{%  insert-safekit-82-configuration-de app="Oracle" mod="oracle"  %}}
 

## Demonstration der SafeKit mirror {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-de  %}}

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}