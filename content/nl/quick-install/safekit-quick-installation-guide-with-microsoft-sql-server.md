---
title: "SQL Server: SafeKit installeren voor hoge beschikbaarheid (sqlserver.safe)"
canonical: "https://safekit.eviden.com/nl/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/"
description: "Stapsgewijze handleiding: installeer de SafeKit-module sqlserver.safe voor realtime replicatie en automatische failover van Microsoft SQL Server op twee servers."
category: "quick-install"
lang: "nl"
topics: "Snelinstallatiegids voor hoge beschikbaarheid voor Microsoft SQL Server, Beperkingen SafeKit High Availability, Overzicht van de SafeKit/Microsoft SQL Server oplossing, Installatie van de SafeKit/Microsoft SQL Server-oplossing op Windows (sqlserver.safe), Stapsgewijze configuratie van de SafeKit/Microsoft SQL Server oplossing, Demonstratie van de SafeKit mirror"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--microsoft-sql-server-solution, installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe, step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 39 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder"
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

# SQL Server: SafeKit installeren voor hoge beschikbaarheid (sqlserver.safe) {#install-safekit-for-sql-server-high-availability-sqlserversafe}

<div class="hero">

<div class="hero-copy">

Deze handleiding legt uit hoe u de SafeKit-module sqlserver.safe installeert en configureert om Microsoft SQL Server te beschermen met synchrone replicatie en automatische failover.

Volg de onderstaande stappen om een Mirror-cluster met twee servers zonder gedeelde opslag op te zetten.

</div>

![Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SQL Server: SafeKit installeren voor hoge beschikbaarheid (sqlserver.safe)](/images/nl/safekit-sql-server-6-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-nl app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Overzicht van de SafeKit/Microsoft SQL Server oplossing {#overview-of-the-safekit--microsoft-sql-server-solution}

Voor een gedetailleerd overzicht van de oplossing, zie **💡 [De eenvoudigste hoge beschikbaarheid Microsoft SQL Server: synchrone replicatie en failover met 2 knooppunten](</nl/solutions/sql-server-high-availability-synchronous-replication-failover/>)**.

## Installatie van de SafeKit/Microsoft SQL Server-oplossing op Windows (sqlserver.safe) {#installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe}

### Vereisten {#prerequisites}

  * U moet Microsoft SQL Server op 2 knooppunten (virtuele machines of fysieke servers) hebben geïnstalleerd.
  * SafeKit werkt met alle versies van SQL, inclusief SQL Express.


  * De [SQL-systeemdatabases](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/system-databases>) (zoals master.mdf en mastlog.ldf) moeten zich in dezelfde mappen op beide knooppunten bevinden. De mappen worden geconfigureerd als gerepliceerd in stap 4 van de stapsgewijze configuratie.
  * SQL moet ook op dezelfde locatie in het bestandssysteem op beide knooppunten worden geïnstalleerd, omdat de alleen-lezen [SQL-resource database](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/resource-database>) zich in het binaire bestand bevindt en vereist is voor de failover. Deze database hoeft niet te worden gerepliceerd.
  * De SQL-gebruikersdatabases (.mdf en .ldf) moeten zich in dezelfde mappen op beide knooppunten bevinden. De mappen worden geconfigureerd als gerepliceerd in stap 4 van de stapsgewijze configuratie.



{{%  insert-safekit-installation-package-windows-nl app="Microsoft SQL Server" mod="sqlserver"  %}}

{{%  insert-safekit-82-installation-module-windows-nl app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Stapsgewijze configuratie van de SafeKit/Microsoft SQL Server oplossing {#step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution}


{{%  insert-safekit-82-configuration-nl app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Demonstratie van de SafeKit mirror {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-nl  %}}

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}