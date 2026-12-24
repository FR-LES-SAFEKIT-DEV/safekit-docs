---
title: "Installer SafeKit pour la haute disponibilité Nedap AEOS (nedap.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-with-nedap/"
description: "Guide pas à pas : installez le module SafeKit nedap.safe pour la réplication en temps réel et le basculement automatique du contrôle d’accès Nedap AEOS sous Windows."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour Nedap, Limitations de la haute disponibilité SafeKit, Présentation de la solution SafeKit/Nedap, Installation de la solution SafeKit/Nedap sous Windows (nedap.safe), Configuration pas à pas de la solution SafeKit/Nedap, Démonstration de la solution mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nedap-solution, installation-of-the-safekit--nedap-solution-on-windows-nedapsafe, step-by-step-configuration-of-the-safekit--nedap-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 38 expressions"
image: "/images/en/safekit-high-availability-solutions-eacs.jpg"
display_image: "/images/en/safekit-high-availability-solutions-eacs.webp"
image_alt: "Contrôle d’accès électronique protégé par SafeKit : lecteur de badges et tourniquet connectés à deux serveurs redondants avec réplication en temps réel"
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

# Installer SafeKit pour la haute disponibilité Nedap AEOS (nedap.safe) {#install-safekit-for-nedap-aeos-high-availability-nedapsafe}

<div class="hero">

<div class="hero-copy">

Guide pas à pas : installez le module SafeKit nedap.safe pour la réplication en temps réel et le basculement automatique du contrôle d’accès Nedap AEOS sous Windows.

Consultez les informations ci-dessous pour en savoir plus.

</div>

![Contrôle d’accès électronique protégé par SafeKit : lecteur de badges et tourniquet connectés à deux serveurs redondants avec réplication en temps réel](/images/en/safekit-high-availability-solutions-eacs.webp)

</div>

![Installer SafeKit pour la haute disponibilité Nedap AEOS (nedap.safe)](/images/fr/safekit-nedap-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-fr app="Nedap" mod="nedap"  %}}
 

**📘 [Configuration de Nedap AOES avec SafeKit (PDF)](</downloads/docs/NEDAP_AEOS_CLUSTER_SAFEKIT.pdf>)** : tous les détails se trouvent dans ce document.

## Présentation de la solution SafeKit/Nedap {#overview-of-the-safekit--nedap-solution}

La solution est décrite ici : **💡 [La haute disponibilité Nedap la plus simple : réplication synchrone et basculement à 2 nœuds](</fr/solutions/nedap-high-availability-synchronous-replication-failover/>)**.

## Installation de la solution SafeKit/Nedap sous Windows (nedap.safe) {#installation-of-the-safekit--nedap-solution-on-windows-nedapsafe}

### Prérequis {#prerequisites}

  * Vous devez installer Nedap AEOS et SQL sur 2 nœuds (machines virtuelles ou serveurs physiques).
  * Avec SQL Server sur le même nœud que Nedap AEOS, configurez la connexion de Nedap AEOS à SQL avec l’adresse IP virtuelle et non avec l’adresse IP physique du serveur. Sinon, le basculement ne fonctionnera pas. SQL Server peut être externe, voir la note ci-dessous.


ℹ️ Remarque : SQL Server peut être externe. Dans ce cas, à l’étape 4 de la configuration pas à pas :

  * supprimer la réplication des dossiers de données et de journaux SQL,
  * Supprimez le vérificateur de processus sur sqlservr.exe
  * Supprimez MSSQLServer de la macro SERVICES.


Vous pouvez mettre en œuvre la redondance du SQL Server externe avec 💡 [SafeKit et le module sqlserver.safe](</fr/solutions/sql-server-high-availability-synchronous-replication-failover/>). Dans ce cas, configurez la connexion de Nedap AEOS à SQL avec l’adresse IP virtuelle du module sqlserver.safe.


{{%  insert-safekit-installation-package-windows-fr app="Nedap AEOS and SQL" mod="nedap"  %}}

{{%  insert-safekit-82-installation-module-windows-fr app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## Configuration pas à pas de la solution SafeKit/Nedap {#step-by-step-configuration-of-the-safekit--nedap-solution}


{{%  insert-safekit-82-configuration-fr app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## Démonstration de la solution mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-fr  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}