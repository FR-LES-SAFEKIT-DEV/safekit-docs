---
title: "SafeKit installieren: Hochverfügbarkeit für PostgreSQL (postgresql.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-with-postgresql/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul postgresql.safe für Echtzeit-Replikation und automatisches Failover von PostgreSQL unter Windows oder Linux."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für PostgreSQL, Einschränkungen SafeKit Hochverfügbarkeit, Überblick über die SafeKit/PostgreSQL-Lösung, Installation der SafeKit/PostgreSQL Lösung unter Windows und Linux (postgresql.safe), Schritt-für-Schritt-Konfiguration der SafeKit/PostgreSQL-Lösung, Demonstration der SafeKit mirror"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--postgresql-solution, installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe, step-by-step-configuration-of-the-safekit--postgresql-solution, demonstration-of-the-safekit-mirror-solution"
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

# SafeKit installieren: Hochverfügbarkeit für PostgreSQL (postgresql.safe) {#install-safekit-for-postgresql-high-availability-postgresqlsafe}

<div class="hero">

<div class="hero-copy">

Diese Anleitung erklärt, wie Sie das SafeKit-Modul postgresql.safe installieren und konfigurieren, um PostgreSQL durch synchrone Replikation und automatisches Failover zu schützen.

Befolgen Sie die folgenden Schritte, um einen Mirror-Cluster mit zwei Servern ohne gemeinsamen Speicher einzurichten.

</div>

![Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit installieren: Hochverfügbarkeit für PostgreSQL (postgresql.safe)](/images/de/safekit-postgresql-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-de app="PostgreSQL" mod="postgresql.safe"  %}}
 

## Überblick über die SafeKit/PostgreSQL-Lösung {#overview-of-the-safekit--postgresql-solution}

Die Lösung wird hier beschrieben: **💡 [Die einfachste Hochverfügbarkeit PostgreSQL: synchrone Replikation und Failover mit 2 Knoten](</de/solutions/postgresql-high-availability-synchronous-replication-failover/>)**.

## Installation der SafeKit/PostgreSQL Lösung unter Windows und Linux (postgresql.safe) {#installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe}

### Voraussetzungen {#prerequisites}

  * Sie benötigen PostgreSQL das auf 2 Knoten (virtuelle Maschinen oder physische Server) installiert ist.



{{%  insert-safekit-installation-package-windows-de app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-windows-de app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-installation-package-linux-de app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-linux-de app="PostgreSQL" mod="postgresql"  %}}
 

## Schritt-für-Schritt-Konfiguration der SafeKit/PostgreSQL-Lösung {#step-by-step-configuration-of-the-safekit--postgresql-solution}


{{%  insert-safekit-82-configuration-de app="PostgreSQL" mod="postgresql"  %}}
 

## Demonstration der SafeKit mirror {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-de  %}}

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}