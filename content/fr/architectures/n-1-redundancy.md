---
title: "Redondance N-1 : un secours pour N serveurs"
canonical: "https://safekit.eviden.com/fr/architectures/n-1-redundancy/"
aliases:
  - "/architectures/redondance-n-1/"
  - "/produits/haute-disponibilite-logiciel-clustering-application/redondance-n-1/"
  - "/redondance-n-1/"
description: "Redondance N-1 avec SafeKit : N applications sur N+1 serveurs partagent un seul serveur de secours, avec réplication en temps réel et basculement automatique, sans SAN."
category: "architectures"
lang: "fr"
topics: "Haute disponibilité avec réplication des données et basculement des applications de N serveurs vers 1"
hashpart: "high-availability-with-data-replication-and-application-failover-from-n-servers-to-1"
translation: "translate_md 2026-11-22.1 | glossaire 2026-11-22.2 | Translation LLM | 59 expressions"
image: "/images/en/safekit-n-1-redundancy.jpg"
display_image: "/images/en/safekit-n-1-redundancy.webp"
image_alt: "Redondance N-1 avec SafeKit : trois serveurs primaires répliquent leurs applications vers un seul serveur de secours"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Redondance N-1 : un secours pour N serveurs {#n-1-redundancy-one-backup-for-n-servers}

<div class="hero">

<div class="hero-copy">

Redondance N-1 avec SafeKit : N applications sur N+1 serveurs partagent un seul serveur de secours, avec réplication en temps réel et basculement automatique, sans SAN.

</div>

![Redondance N-1 avec SafeKit : trois serveurs primaires répliquent leurs applications vers un seul serveur de secours](/images/en/safekit-n-1-redundancy.webp)

</div>

## Haute disponibilité avec réplication des données et basculement des applications de N serveurs vers 1 {#high-availability-with-data-replication-and-application-failover-from-n-servers-to-1}

### Redondance N-1 {#n-1-redundancy}


![Cluster de redondance N-1 avec SafeKit](/images/en/safekit-n-1-300-3.png "w:300")


### Comment fonctionne la redondance N-1 ? {#how-the-n-1-redundancy-works}

SafeKit fournit un cluster de redondance N-1 simple : N applications s’exécutent sur N serveurs principaux, et un seul serveur de secours prend le relais en cas de défaillance. Dans un cluster de redondance N-1 SafeKit, chaque application fonctionne sur ses propres répertoires répliqués.

Contrairement à un [cluster actif-actif](</fr/architectures/active-active-cluster-real-time-replication/>), lorsqu’un serveur principal tombe en panne, le serveur de secours n’a pas à gérer une double charge de travail.

Cela suppose qu’un seul serveur principal tombe en panne à la fois dans le cluster de redondance N-1. La solution peut également gérer plusieurs pannes de serveur principal en même temps. Dans ce cas, le serveur de secours unique exécute la charge de travail combinée de tous les serveurs en panne.

### Comment mettre en œuvre la redondance N-1 ? {#how-to-implement-n-1-redundancy}

Pour configurer un cluster de redondance N-1 SafeKit, il suffit de déployer N modules mirror sur N+1 serveurs.

Remarques :

  * Toutes les applications (Appli1, Appli2, Appli3) doivent être installées sur le serveur de secours pour le basculement des applications.
  * Chaque module mirror possède sa propre adresse IP virtuelle, ses propres répertoires de fichiers répliqués et ses propres scripts de récupération.



### Pourquoi la redondance N-1 convient-elle particulièrement aux machines virtuelles et aux conteneurs ? {#why-n-1-redundancy-suits-virtual-machines-and-containers}

La redondance N-1 est particulièrement adaptée aux applications qui tournent dans des machines virtuelles Hyper-V ou KVM, ou dans des conteneurs Docker ou Podman. Après un basculement, des applications venant de serveurs primaires différents tournent sur le même serveur de secours. Isolée dans sa propre machine virtuelle ou son propre conteneur, chaque application ne peut pas gêner les autres : aucun conflit de ports, de fichiers, de bibliothèques, de versions ou de paramètres système.

Solutions SafeKit pour ces environnements :

  * [Haute disponibilité Hyper-V](</fr/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [Haute disponibilité KVM](</fr/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Haute disponibilité Docker](</fr/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Haute disponibilité Podman](</fr/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}