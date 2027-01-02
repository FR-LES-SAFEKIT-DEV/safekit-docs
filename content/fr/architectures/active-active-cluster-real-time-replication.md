---
title: "Cluster actif-actif avec réplication en temps réel"
canonical: "https://safekit.eviden.com/fr/architectures/active-active-cluster-real-time-replication/"
aliases:
  - "/cluster-actif-actif-replication-de-donnees/"
  - "/produits/haute-disponibilite-logiciel-clustering-application/cluster-actif-actif-replication-de-donnees/"
  - "/videos/video-active-active-cluster-with-real-time-replication/"
description: "Cluster SafeKit actif-actif : deux serveurs se sauvegardent mutuellement avec plusieurs modules mirror, une réplication synchrone et un basculement mutuel."
category: "architectures"
lang: "fr"
topics: "Comment fonctionne un cluster actif-actif avec réplication en temps réel ?"
hashpart: "how-the-active-active-cluster-with-real-time-replication-works"
translation: "translate_md 2026-11-21.1 | glossaire 2026-11-21.9 | Translation LLM | 59 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-active-active-cluster-real-time-replication.jpg"
display_image: "/images/en/safekit-active-active-cluster-real-time-replication.webp"
image_alt: "Cluster actif-actif avec SafeKit : deux serveurs exécutant chacun leur propre application, avec réplication en temps réel et basculement mutuel"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Cluster actif-actif avec réplication en temps réel {#active-active-cluster-with-real-time-replication}

<div class="hero">

<div class="hero-copy">

Cluster SafeKit actif-actif : deux serveurs se secourent mutuellement avec plusieurs modules mirror, réplication synchrone et basculement croisé sous Windows et Linux.

</div>

![Cluster actif-actif avec SafeKit : deux serveurs exécutant chacun leur propre application, avec réplication en temps réel et basculement mutuel](/images/en/safekit-active-active-cluster-real-time-replication.webp)

</div>

## Comment fonctionne un cluster actif-actif avec réplication en temps réel ? {#how-the-active-active-cluster-with-real-time-replication-works}

### Cluster actif-actif avec réplication en temps réel {#active--active-cluster-with-real-time-replication}

Deux serveurs exécutent des applications et se sauvegardent mutuellement. C’est ce qu’on appelle le basculement mutuel : chaque serveur est la sauvegarde de l’autre serveur. Chaque application utilise ses propres répertoires de fichiers répliqués.


![Cluster actif-actif SafeKit avec réplication en temps réel](/images/en/safekit-mirror-mirror-300-1.png "w:300")


Si un serveur tombe en panne dans un cluster actif-actif, toutes les applications s’exécutent sur le serveur restant. Lorsque le serveur défaillant redémarre, chaque application retourne à son serveur principal par défaut.

### Comment ça marche ? {#how-it-works}

Pour configurer un cluster actif-actif avec SafeKit, il suffit de déployer deux modules mirror avec réplication en temps réel. Chaque module mirror a sa propre configuration : une adresse IP virtuelle, des répertoires répliqués en temps réel et des scripts de redémarrage.

Remarques :

  * Les deux applications (Appli1 et Appli2) doivent être installées sur chaque serveur pour le basculement d’application.
  * Cette architecture ne se limite pas à deux applications. Vous pouvez déployer jusqu’à 25 modules d’application sur les deux mêmes serveurs.
  * Chaque module mirror possède sa propre adresse IP virtuelle, ses propres répertoires de fichiers répliqués et ses propres scripts de récupération.


### Pourquoi un cluster actif-actif convient-il particulièrement aux machines virtuelles et aux conteneurs ? {#why-active-active-suits-virtual-machines-and-containers}

Un cluster actif-actif est particulièrement adapté aux applications qui tournent dans des machines virtuelles Hyper-V ou KVM, ou dans des conteneurs Docker ou Podman. Après un basculement, toutes les applications tournent sur le même serveur. Isolée dans sa propre machine virtuelle ou son propre conteneur, chaque application ne peut pas gêner les autres : aucun conflit de ports, de fichiers, de bibliothèques, de versions ou de paramètres système.

Solutions SafeKit pour ces environnements :

  * [Haute disponibilité Hyper-V](</fr/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [Haute disponibilité KVM](</fr/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Haute disponibilité Docker](</fr/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Haute disponibilité Podman](</fr/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


### Exemple de cluster actif-actif {#example-of-an-active-active-cluster}

La solution [Hyper-V](</fr/solutions/hyper-v-replication-automatic-failover-load-balancing/>) ou [KVM](</fr/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>) est un exemple de cluster actif-actif. Cette solution fournit la réplication, le basculement automatique et l’équilibrage de charge des machines virtuelles. Dans ce cluster, N modules mirror répliquent N machines virtuelles entre deux serveurs physiques.

Dans cette configuration, chaque module mirror réplique une machine virtuelle complète et la redémarre en cas de défaillance.

Ce type de module n’a pas besoin d’une adresse IP virtuelle. Lorsque la machine virtuelle redémarre sur l’autre serveur, sa propre adresse IP se déplace automatiquement avec elle.

Dans cette architecture, l’application critique est installée à l’intérieur d’une machine virtuelle.


{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}