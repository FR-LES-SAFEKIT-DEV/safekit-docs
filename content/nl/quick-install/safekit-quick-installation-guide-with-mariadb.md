---
title: "MariaDB: SafeKit installeren voor hoge beschikbaarheid (mysql.safe)"
canonical: "https://safekit.eviden.com/nl/quick-install/safekit-quick-installation-guide-with-mariadb/"
description: "Stapsgewijze handleiding: installeer de SafeKit-module mysql.safe voor realtime replicatie en automatische failover van MariaDB op Windows of Linux."
category: "quick-install"
lang: "nl"
topics: "Snelinstallatiegids voor hoge beschikbaarheid voor MariaDB, Beperkingen SafeKit High Availability, Overzicht van de SafeKit/MariaDB-oplossing, Installatie van de SafeKit/MariaDB-oplossing op Windows en Linux (mysql.safe), Stapsgewijze configuratie van de SafeKit/MariaDB-oplossing, Demonstratie van de SafeKit mirror"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--mariadb-solution, installation-of-the-safekit--mariadb-solution-on-windows-and-linux-mysqlsafe, step-by-step-configuration-of-the-safekit--mariadb-solution, demonstration-of-the-safekit-mirror-solution"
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

# MariaDB: SafeKit installeren voor hoge beschikbaarheid (mysql.safe) {#install-safekit-for-mariadb-high-availability-mysqlsafe}

<div class="hero">

<div class="hero-copy">

Deze handleiding legt uit hoe u de SafeKit-module mysql.safe installeert en configureert om MariaDB te beschermen met synchrone replicatie en automatische failover.

Volg de onderstaande stappen om een Mirror-cluster met twee servers zonder gedeelde opslag op te zetten.

</div>

![Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![MariaDB: SafeKit installeren voor hoge beschikbaarheid (mysql.safe)](/images/nl/safekit-mariadb-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-nl app="MariaDB" mod="mysql"  %}}
 

## Overzicht van de SafeKit/MariaDB-oplossing {#overview-of-the-safekit--mariadb-solution}

De oplossing wordt hier beschreven: **💡 [De eenvoudigste MariaDB High Availability: 2-Node Synchronous Replication & Failover](</nl/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/>)**.

## Installatie van de SafeKit/MariaDB-oplossing op Windows en Linux (mysql.safe) {#installation-of-the-safekit--mariadb-solution-on-windows-and-linux-mysqlsafe}

### Vereisten {#prerequisites}

  * U moet MariaDB op 2 knooppunten (virtuele machines of fysieke servers) hebben geïnstalleerd.



{{%  insert-safekit-installation-package-windows-nl app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-windows-nl app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-installation-package-linux-nl app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-linux-nl app="MariaDB" mod="mysql"  %}}
 

## Stapsgewijze configuratie van de SafeKit/MariaDB-oplossing {#step-by-step-configuration-of-the-safekit--mariadb-solution}


{{%  insert-safekit-82-configuration-nl app="MariaDB" mod="mysql"  %}}
 

## Demonstratie van de SafeKit mirror {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-nl  %}}

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}