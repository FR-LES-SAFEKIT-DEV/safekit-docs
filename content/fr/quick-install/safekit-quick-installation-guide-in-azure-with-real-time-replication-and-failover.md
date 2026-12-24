---
title: "Installer SafeKit pour la haute disponibilité Azure (mirror.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-in-azure-with-real-time-replication-and-failover/"
description: "Guide pas à pas : installez le module SafeKit mirror.safe dans Azure pour la réplication en temps réel et le basculement entre deux machines virtuelles Windows ou Linux."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour Azure, Limitations de la haute disponibilité SafeKit, Présentation de la solution mirror SafeKit/Azure, Installation de la solution mirror SafeKit/Azure sous Windows et Linux (mirror.safe), Configuration pas à pas de la solution mirror SafeKit/Azure, Démonstration de la solution mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-mirror-solution, installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--azure-mirror-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 38 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Haute disponibilité cloud avec SafeKit : deux serveurs dans deux zones de disponibilité cloud avec réplication en temps réel et basculement"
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

# Installer SafeKit pour la haute disponibilité Azure (mirror.safe) {#install-safekit-for-azure-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guide pas à pas : installez le module SafeKit mirror.safe dans Azure pour la réplication en temps réel et le basculement entre deux machines virtuelles Windows ou Linux.

Suivez les étapes ci-dessous pour configurer SafeKit dans votre environnement cloud.

</div>

![Haute disponibilité cloud avec SafeKit : deux serveurs dans deux zones de disponibilité cloud avec réplication en temps réel et basculement](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![Installer SafeKit pour la haute disponibilité Azure (mirror.safe)](/images/fr/safekit-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-fr app="Azure" mod="mirror"  %}}
 

## Présentation de la solution mirror SafeKit/Azure {#overview-of-the-safekit--azure-mirror-solution}

La solution est décrite ici : **💡 [Haute disponibilité Microsoft Azure : réplication et basculement synchrones SafeKit](</fr/solutions/azure-high-availability-cluster-synchronous-replication-failover/>)**.

## Installation de la solution mirror SafeKit/Azure sous Windows et Linux (mirror.safe) {#installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe}

### Configuration de l’équilibreur de charge Microsoft Azure {#configuration-of-the-microsoft-azure-load-balancer}

L’équilibreur de charge doit être configuré si vous souhaitez mettre en œuvre une adresse IP virtuelle.  
Et l’équilibreur de charge doit être configuré pour envoyer périodiquement des paquets de maintenance aux nœuds.  
Pour cela, SafeKit fournit un contrôle d’intégrité qui s’exécute à l’intérieur des nœuds et qui

  * renvoie OK lorsque l’état du module mirror est PRIM (vert) ou ALONE (vert)
  * renvoie NON TROUVÉ dans tous les autres États


Vous devez configurer l’équilibreur de charge Microsoft Azure avec :

  * Protocole HTTP
  * port 9010, le port du serveur web SafeKit
  * URL /var/modules/mirror/ready.txt (si mirror est le nom du module que vous déployerez ultérieurement)


Pour plus d’informations, consultez [la configuration de l’équilibreur de charge Microsoft Azure](<https://learn.microsoft.com/en-us/azure/load-balancer/>). 


⚠️ Ne configurez pas d’adresse IP virtuelle à l’étape 4 de la configuration pas à pas ci-dessous. L’adresse IP virtuelle est déjà définie dans l’équilibreur de charge Microsoft Azure. La définition d’une adresse IP virtuelle à l’étape 4 est utile uniquement pour la configuration sur site.

### Configuration de la sécurité du réseau Microsoft Azure {#configuration-of-the-microsoft-azure-network-security}

La sécurité du réseau doit être configurée pour autoriser les communications pour les protocoles et les ports suivants :

  * UDP - 4800 pour le service safeadmin (entre les nœuds SafeKit)
  * UDP - 8888 pour le heartbeat du module (entre les nœuds SafeKit)
  * TCP – 5600 pour le module de réplication de fichiers en temps réel (entre les nœuds SafeKit)
  * TCP – 9010 pour la vérification de l’état de l’équilibreur de charge et pour la console Web SafeKit fonctionnant en mode http
  * TCP – 9001 pour configurer le mode https pour la console
  * TCP – 9453 pour la console web SafeKit fonctionnant en mode https



{{%  insert-safekit-installation-package-windows-fr app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-fr app="" mod="mirror"  %}}
 

Remarque : le module générique **mirror.safe** que vous allez configurer est fourni dans le package.

## Configuration pas à pas de la solution mirror SafeKit/Azure {#step-by-step-configuration-of-the-safekit--azure-mirror-solution}


{{%  insert-safekit-82-configuration-fr app="Windows" mod="mirror"  %}}
 

## Démonstration de la solution mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-fr  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}