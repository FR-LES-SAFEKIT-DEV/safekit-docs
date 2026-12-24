---
title: "MySQL: SafeKit installeren voor hoge beschikbaarheid (mysql.safe)"
canonical: "https://safekit.eviden.com/nl/quick-install/safekit-quick-installation-guide-with-mysql/"
description: "Stapsgewijze handleiding: installeer de SafeKit-module mysql.safe voor realtime replicatie en automatische failover van MySQL op Windows of Linux."
category: "quick-install"
lang: "nl"
topics: "Snelinstallatiegids voor hoge beschikbaarheid voor MySQL, Beperkingen SafeKit High Availability, Overzicht van de SafeKit/MySQL-oplossing, Installatie van de SafeKit/MySQL-oplossing op Windows en Linux (mysql.safe), Stapsgewijze configuratie van de SafeKit/MySQL Server-oplossing, Demonstratie van de SafeKit mirror"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--mysql-solution, installation-of-the-safekit--mysql-solution-on-windows-and-linux-mysqlsafe, step-by-step-configuration-of-the-safekit--mysql-server-solution, demonstration-of-the-safekit-mirror-solution"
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

# MySQL: SafeKit installeren voor hoge beschikbaarheid (mysql.safe) {#install-safekit-for-mysql-high-availability-mysqlsafe}

<div class="hero">

<div class="hero-copy">

Deze handleiding legt uit hoe u de SafeKit-module mysql.safe installeert en configureert om MySQL te beschermen met synchrone replicatie en automatische failover.

Volg de onderstaande stappen om een Mirror-cluster met twee servers zonder gedeelde opslag op te zetten.

</div>

![Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![MySQL: SafeKit installeren voor hoge beschikbaarheid (mysql.safe)](/images/nl/safekit-mysql-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-nl app="MySQL" mod="mysql"  %}}
 

## Overzicht van de SafeKit/MySQL-oplossing {#overview-of-the-safekit--mysql-solution}

De oplossing wordt hier beschreven: **💡 [De eenvoudigste MySQL High Availability: 2-node synchrone replicatie en failover](</nl/solutions/mysql-high-availability-synchronous-replication-failover/>)**.

## Installatie van de SafeKit/MySQL-oplossing op Windows en Linux (mysql.safe) {#installation-of-the-safekit--mysql-solution-on-windows-and-linux-mysqlsafe}

### Vereisten {#prerequisites}

  * U moet MySQL op 2 knooppunten (virtuele machines of fysieke servers) hebben geïnstalleerd.



{{%  insert-safekit-installation-package-windows-nl app="MySQL" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-windows-nl app="MySQL" mod="mysql"  %}}

{{%  insert-safekit-installation-package-linux-nl app="MySQL" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-linux-nl app="MySQL" mod="mysql"  %}}
 

## Stapsgewijze configuratie van de SafeKit/MySQL Server-oplossing {#step-by-step-configuration-of-the-safekit--mysql-server-solution}


{{%  insert-safekit-82-configuration-nl app="MySQL" mod="mysql"  %}}
 

## Demonstratie van de SafeKit mirror {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-nl  %}}

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}