---
title: "Installer SafeKit pour la haute disponibilité AWS (mirror.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-in-aws-mirror-safe-module-for-real-time-replication-and-failover/"
description: "Guide pas à pas : installez le module SafeKit mirror.safe dans AWS pour la réplication en temps réel et le basculement entre deux instances Windows ou Linux."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour AWS, Limitations de la haute disponibilité SafeKit, Présentation de la solution mirror SafeKit/AWS, Installation de la solution mirror SafeKit/AWS sous Windows et Linux (mirror.safe), Configuration pas à pas de la solution mirror SafeKit/AWS, Démonstration de la solution mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--aws-mirror-solution, installation-of-the-safekit--aws-mirror-solution-on-windows-and-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--aws-mirror-solution, demonstration-of-the-safekit-mirror-solution"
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

# Installer SafeKit pour la haute disponibilité AWS (mirror.safe) {#install-safekit-for-aws-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guide pas à pas : installez le module SafeKit mirror.safe dans AWS pour la réplication en temps réel et le basculement entre deux instances Windows ou Linux.

Suivez les étapes ci-dessous pour configurer SafeKit dans votre environnement cloud.

</div>

![Haute disponibilité cloud avec SafeKit : deux serveurs dans deux zones de disponibilité cloud avec réplication en temps réel et basculement](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![Installer SafeKit pour la haute disponibilité AWS (mirror.safe)](/images/fr/safekit-aws-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-fr app="AWS" mod="mirror"  %}}
 

## Présentation de la solution mirror SafeKit/AWS {#overview-of-the-safekit--aws-mirror-solution}

La solution est décrite ici : **💡 [Haute disponibilité Amazon AWS : réplication et basculement synchrones SafeKit](</fr/solutions/aws-high-availability-cluster-synchronous-replication-failover/>)**.

## Installation de la solution mirror SafeKit/AWS sous Windows et Linux (mirror.safe) {#installation-of-the-safekit--aws-mirror-solution-on-windows-and-linux-mirrorsafe}

### Configuration de l’équilibreur de charge Amazon AWS {#configuration-of-the-amazon-aws-load-balancer}

L’équilibreur de charge doit être configuré si vous souhaitez une adresse IP virtuelle.  
Et l’équilibreur de charge doit être configuré pour envoyer périodiquement des paquets de maintenance aux nœuds.  
Pour cela, SafeKit fournit un contrôle d’intégrité qui s’exécute à l’intérieur des nœuds et qui

  * renvoie OK lorsque l’état du module mirror est PRIM (vert) ou ALONE (vert)
  * renvoie NON TROUVÉ dans tous les autres États


Vous devez configurer l’équilibreur de charge Amazon AWS avec :

  * Protocole HTTP
  * port 9010, le port du serveur web SafeKit
  * URL /var/modules/mirror/ready.txt (si mirror est le nom du module que vous déployerez ultérieurement)


Pour plus d’informations, consultez [la configuration de l’équilibreur de charge Amazon AWS](<https://aws.amazon.com/elasticloadbalancing/>).


⚠️ Ne configurez pas d’adresse IP virtuelle à l’étape 4 de la configuration pas à pas ci-dessous. L’adresse IP virtuelle est déjà définie dans l’équilibreur de charge Amazon AWS. La configuration d’une adresse IP virtuelle à l’étape 4 est utile uniquement pour la configuration sur site.

### Configuration de la sécurité du réseau Amazon AWS {#configuration-of-the-amazon-aws-network-security}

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

## Configuration pas à pas de la solution mirror SafeKit/AWS {#step-by-step-configuration-of-the-safekit--aws-mirror-solution}


{{%  insert-safekit-82-configuration-fr app="Windows" mod="mirror"  %}}
 

## Démonstration de la solution mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-fr  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}