---
title: "PostgreSQL: SafeKit installeren voor hoge beschikbaarheid (postgresql.safe)"
canonical: "https://safekit.eviden.com/nl/quick-install/safekit-quick-installation-guide-with-postgresql/"
description: "Stapsgewijze handleiding: installeer de SafeKit-module postgresql.safe voor realtime replicatie en automatische failover van PostgreSQL op Windows of Linux."
category: "quick-install"
lang: "nl"
topics: "Snelinstallatiegids voor hoge beschikbaarheid voor PostgreSQL, Beperkingen SafeKit High Availability, Overzicht van de SafeKit/PostgreSQL-oplossing, Installatie van de SafeKit/PostgreSQL-oplossing op Windows en Linux (postgresql.safe), Stapsgewijze configuratie van de SafeKit/PostgreSQL-oplossing, Demonstratie van de SafeKit mirror"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--postgresql-solution, installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe, step-by-step-configuration-of-the-safekit--postgresql-solution, demonstration-of-the-safekit-mirror-solution"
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

# PostgreSQL: SafeKit installeren voor hoge beschikbaarheid (postgresql.safe) {#install-safekit-for-postgresql-high-availability-postgresqlsafe}

<div class="hero">

<div class="hero-copy">

Deze handleiding legt uit hoe u de SafeKit-module postgresql.safe installeert en configureert om PostgreSQL te beschermen met synchrone replicatie en automatische failover.

Volg de onderstaande stappen om een Mirror-cluster met twee servers zonder gedeelde opslag op te zetten.

</div>

![Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![PostgreSQL: SafeKit installeren voor hoge beschikbaarheid (postgresql.safe)](/images/nl/safekit-postgresql-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-nl app="PostgreSQL" mod="postgresql.safe"  %}}
 

## Overzicht van de SafeKit/PostgreSQL-oplossing {#overview-of-the-safekit--postgresql-solution}

De oplossing wordt hier beschreven: **💡 [De eenvoudigste PostgreSQL hoge beschikbaarheid: synchrone replicatie en failover met 2 knooppunten](</nl/solutions/postgresql-high-availability-synchronous-replication-failover/>)**.

## Installatie van de SafeKit/PostgreSQL-oplossing op Windows en Linux (postgresql.safe) {#installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe}

### Vereisten {#prerequisites}

  * U moet PostgreSQL op 2 knooppunten (virtuele machines of fysieke servers) hebben geïnstalleerd.



{{%  insert-safekit-installation-package-windows-nl app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-windows-nl app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-installation-package-linux-nl app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-linux-nl app="PostgreSQL" mod="postgresql"  %}}
 

## Stapsgewijze configuratie van de SafeKit/PostgreSQL-oplossing {#step-by-step-configuration-of-the-safekit--postgresql-solution}


{{%  insert-safekit-82-configuration-nl app="PostgreSQL" mod="postgresql"  %}}
 

## Demonstratie van de SafeKit mirror {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-nl  %}}

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}