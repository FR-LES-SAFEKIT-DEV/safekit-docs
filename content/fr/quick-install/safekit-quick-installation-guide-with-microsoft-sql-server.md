---
title: "Installer SafeKit pour la haute disponibilité SQL Server (sqlserver.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/"
description: "Guide pas à pas : installez le module SafeKit sqlserver.safe pour la réplication en temps réel et le basculement automatique de Microsoft SQL Server sur deux serveurs."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour Microsoft SQL Server, Limitations de la haute disponibilité SafeKit, Présentation de la solution SafeKit/Microsoft SQL Server, Installation de la solution SafeKit/Microsoft SQL Server sous Windows (sqlserver.safe), Configuration pas à pas de la solution SafeKit/Microsoft SQL Server, Démonstration de la solution mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--microsoft-sql-server-solution, installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe, step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution, demonstration-of-the-safekit-mirror-solution"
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

# Installer SafeKit pour la haute disponibilité SQL Server (sqlserver.safe) {#install-safekit-for-sql-server-high-availability-sqlserversafe}

<div class="hero">

<div class="hero-copy">

Ce guide explique comment installer et configurer le module SafeKit sqlserver.safe pour protéger Microsoft SQL Server avec la réplication synchrone et le basculement automatique.

Suivez les étapes ci-dessous pour mettre en place un cluster Mirror à deux serveurs sans stockage partagé.

</div>

![Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Installer SafeKit pour la haute disponibilité SQL Server (sqlserver.safe)](/images/fr/safekit-sql-server-6-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-fr app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Présentation de la solution SafeKit/Microsoft SQL Server {#overview-of-the-safekit--microsoft-sql-server-solution}

Pour une présentation détaillée de la solution, consultez **💡 [La haute disponibilité la plus simple Microsoft SQL Server : réplication synchrone et basculement à 2 nœuds](</fr/solutions/sql-server-high-availability-synchronous-replication-failover/>)**.

## Installation de la solution SafeKit/Microsoft SQL Server sous Windows (sqlserver.safe) {#installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe}

### Prérequis {#prerequisites}

  * Vous devez avoir Microsoft SQL Server installé sur 2 nœuds (machines virtuelles ou serveurs physiques).
  * SafeKit fonctionne avec toutes les versions de SQL, y compris SQL Express.


  * Les [bases de données système SQL](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/system-databases>) (comme master.mdf et mastlog.ldf) doivent se trouver dans les mêmes répertoires sur les deux nœuds. Les répertoires seront configurés comme répliqués à l’étape 4 de la configuration étape par étape.
  * SQL doit également être installé au même emplacement dans le système de fichiers sur les deux nœuds, car la [base de données de ressources SQL](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/resource-database>) en lecture seule est située dans le fichier binaire et est nécessaire pour le basculement. Cette base de données n’a pas besoin d’être répliquée.
  * Les bases de données utilisateur SQL (.mdf et .ldf) doivent se trouver dans les mêmes répertoires sur les deux nœuds. Les répertoires seront configurés comme répliqués à l’étape 4 de la configuration étape par étape.



{{%  insert-safekit-installation-package-windows-fr app="Microsoft SQL Server" mod="sqlserver"  %}}

{{%  insert-safekit-82-installation-module-windows-fr app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Configuration pas à pas de la solution SafeKit/Microsoft SQL Server {#step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution}


{{%  insert-safekit-82-configuration-fr app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Démonstration de la solution mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-fr  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}