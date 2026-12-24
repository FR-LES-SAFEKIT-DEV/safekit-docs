---
title: "Installer SafeKit pour la haute disponibilité PostgreSQL (postgresql.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-with-postgresql/"
description: "Guide pas à pas : installez le module SafeKit postgresql.safe pour la réplication en temps réel et le basculement automatique de PostgreSQL sous Windows ou Linux."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour PostgreSQL, Limitations de la haute disponibilité SafeKit, Présentation de la solution SafeKit/PostgreSQL, Installation de la solution SafeKit/PostgreSQL sous Windows et Linux (postgresql.safe), Configuration pas à pas de la solution SafeKit/PostgreSQL, Démonstration de la solution mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--postgresql-solution, installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe, step-by-step-configuration-of-the-safekit--postgresql-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 38 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous"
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

# Installer SafeKit pour la haute disponibilité PostgreSQL (postgresql.safe) {#install-safekit-for-postgresql-high-availability-postgresqlsafe}

<div class="hero">

<div class="hero-copy">

Ce guide explique comment installer et configurer le module SafeKit postgresql.safe pour protéger PostgreSQL avec la réplication synchrone et le basculement automatique.

Suivez les étapes ci-dessous pour mettre en place un cluster Mirror à deux serveurs sans stockage partagé.

</div>

![Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Installer SafeKit pour la haute disponibilité PostgreSQL (postgresql.safe)](/images/fr/safekit-postgresql-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-fr app="PostgreSQL" mod="postgresql.safe"  %}}
 

## Présentation de la solution SafeKit/PostgreSQL {#overview-of-the-safekit--postgresql-solution}

La solution est décrite ici : **💡 [La haute disponibilité PostgreSQL la plus simple : réplication synchrone et basculement à 2 nœuds](</fr/solutions/postgresql-high-availability-synchronous-replication-failover/>)**.

## Installation de la solution SafeKit/PostgreSQL sous Windows et Linux (postgresql.safe) {#installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe}

### Prérequis {#prerequisites}

  * Vous devez avoir PostgreSQL installé sur 2 nœuds (machines virtuelles ou serveurs physiques).



{{%  insert-safekit-installation-package-windows-fr app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-windows-fr app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-installation-package-linux-fr app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-linux-fr app="PostgreSQL" mod="postgresql"  %}}
 

## Configuration pas à pas de la solution SafeKit/PostgreSQL {#step-by-step-configuration-of-the-safekit--postgresql-solution}


{{%  insert-safekit-82-configuration-fr app="PostgreSQL" mod="postgresql"  %}}
 

## Démonstration de la solution mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-fr  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}