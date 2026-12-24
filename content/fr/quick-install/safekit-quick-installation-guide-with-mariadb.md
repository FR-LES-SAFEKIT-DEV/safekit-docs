---
title: "Installer SafeKit pour la haute disponibilité MariaDB (mysql.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-with-mariadb/"
description: "Guide pas à pas : installez le module SafeKit mysql.safe pour la réplication en temps réel et le basculement automatique de MariaDB sous Windows ou Linux."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour MariaDB, Limitations de la haute disponibilité SafeKit, Présentation de la solution SafeKit/MariaDB, Installation de la solution SafeKit/MariaDB sous Windows et Linux (mysql.safe), Configuration pas à pas de la solution SafeKit/MariaDB, Démonstration de la solution mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--mariadb-solution, installation-of-the-safekit--mariadb-solution-on-windows-and-linux-mysqlsafe, step-by-step-configuration-of-the-safekit--mariadb-solution, demonstration-of-the-safekit-mirror-solution"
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

# Installer SafeKit pour la haute disponibilité MariaDB (mysql.safe) {#install-safekit-for-mariadb-high-availability-mysqlsafe}

<div class="hero">

<div class="hero-copy">

Ce guide explique comment installer et configurer le module SafeKit mysql.safe pour protéger MariaDB avec la réplication synchrone et le basculement automatique.

Suivez les étapes ci-dessous pour mettre en place un cluster Mirror à deux serveurs sans stockage partagé.

</div>

![Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Installer SafeKit pour la haute disponibilité MariaDB (mysql.safe)](/images/fr/safekit-mariadb-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-fr app="MariaDB" mod="mysql"  %}}
 

## Présentation de la solution SafeKit/MariaDB {#overview-of-the-safekit--mariadb-solution}

La solution est décrite ici : **💡 [La haute disponibilité MariaDB la plus simple : réplication synchrone et basculement à 2 nœuds](</fr/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/>)**.

## Installation de la solution SafeKit/MariaDB sous Windows et Linux (mysql.safe) {#installation-of-the-safekit--mariadb-solution-on-windows-and-linux-mysqlsafe}

### Prérequis {#prerequisites}

  * Vous devez installer MariaDB sur 2 nœuds (machines virtuelles ou serveurs physiques).



{{%  insert-safekit-installation-package-windows-fr app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-windows-fr app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-installation-package-linux-fr app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-linux-fr app="MariaDB" mod="mysql"  %}}
 

## Configuration pas à pas de la solution SafeKit/MariaDB {#step-by-step-configuration-of-the-safekit--mariadb-solution}


{{%  insert-safekit-82-configuration-fr app="MariaDB" mod="mysql"  %}}
 

## Démonstration de la solution mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-fr  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}