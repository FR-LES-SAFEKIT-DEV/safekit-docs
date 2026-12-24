---
title: "SafeKit installieren: Hochverfügbarkeit für SQL Server (sqlserver.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul sqlserver.safe für Echtzeit-Replikation und automatisches Failover von Microsoft SQL Server auf zwei Servern."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für Microsoft SQL Server, Einschränkungen SafeKit Hochverfügbarkeit, Übersicht über die SafeKit/Microsoft SQL Server-Lösung, Installation der SafeKit/Microsoft SQL Server-Lösung unter Windows (sqlserver.safe), Schritt-für-Schritt-Konfiguration der SafeKit/Microsoft SQL Server-Lösung, Demonstration der SafeKit mirror"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--microsoft-sql-server-solution, installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe, step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution, demonstration-of-the-safekit-mirror-solution"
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

# SafeKit installieren: Hochverfügbarkeit für SQL Server (sqlserver.safe) {#install-safekit-for-sql-server-high-availability-sqlserversafe}

<div class="hero">

<div class="hero-copy">

Diese Anleitung erklärt, wie Sie das SafeKit-Modul sqlserver.safe installieren und konfigurieren, um Microsoft SQL Server durch synchrone Replikation und automatisches Failover zu schützen.

Befolgen Sie die folgenden Schritte, um einen Mirror-Cluster mit zwei Servern ohne gemeinsamen Speicher einzurichten.

</div>

![Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit installieren: Hochverfügbarkeit für SQL Server (sqlserver.safe)](/images/de/safekit-sql-server-6-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-de app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Übersicht über die SafeKit/Microsoft SQL Server-Lösung {#overview-of-the-safekit--microsoft-sql-server-solution}

Eine detaillierte Übersicht über die Lösung finden Sie unter **💡 [Die einfachste Hochverfügbarkeit Microsoft SQL Server: synchrone Replikation und Failover mit 2 Knoten](</de/solutions/sql-server-high-availability-synchronous-replication-failover/>)**.

## Installation der SafeKit/Microsoft SQL Server-Lösung unter Windows (sqlserver.safe) {#installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe}

### Voraussetzungen {#prerequisites}

  * Sie benötigen Microsoft SQL Server der auf 2 Knoten (virtuelle Maschinen oder physische Server) installiert ist.
  * SafeKit funktioniert mit allen SQL-Versionen, einschließlich SQL Express.


  * Die [SQL-Systemdatenbanken](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/system-databases>) (wie master.mdf und mastlog.ldf) müssen sich auf beiden Knoten in denselben Verzeichnissen befinden. Die Verzeichnisse werden in Schritt 4 der Schritt-für-Schritt-Konfiguration als repliziert konfiguriert.
  * SQL muss auch am gleichen Ort im Dateisystem auf beiden Knoten installiert sein, da sich die schreibgeschützte [SQL-Ressourcendatenbank](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/resource-database>) in der Binärdatei befindet und für das Failover erforderlich ist. Diese Datenbank muss nicht repliziert werden.
  * Die SQL-Benutzerdatenbanken (.mdf und .ldf) müssen sich auf beiden Knoten in denselben Verzeichnissen befinden. Die Verzeichnisse werden in Schritt 4 der Schritt-für-Schritt-Konfiguration als repliziert konfiguriert.



{{%  insert-safekit-installation-package-windows-de app="Microsoft SQL Server" mod="sqlserver"  %}}

{{%  insert-safekit-82-installation-module-windows-de app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Schritt-für-Schritt-Konfiguration der SafeKit/Microsoft SQL Server-Lösung {#step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution}


{{%  insert-safekit-82-configuration-de app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Demonstration der SafeKit mirror {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-de  %}}

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}