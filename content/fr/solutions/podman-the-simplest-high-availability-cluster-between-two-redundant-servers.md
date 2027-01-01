---
title: "Haute disponibilité Podman sans perte de données"
canonical: "https://safekit.eviden.com/fr/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "Haute disponibilité Podman avec SafeKit : une alternative simple à Kubernetes, avec réplication synchrone, failover et actif-actif sur 2 serveurs."
category: "solutions"
lang: "fr"
topics: "Comment le cluster mirror SafeKit sans SAN fonctionne avec Podman, Ce que SafeKit protège dans un déploiement Podman, Comment configurer le module mirror.safe pour Podman, Comment fonctionne le cluster mirror SafeKit pour Podman ?, Comparaison : SafeKit et les orchestrateurs de conteneurs (Kubernetes/Docker Swarm/Nomad), Comparaison : cluster SafeKit sans SAN et HA Podman traditionnelle, Comparaison : SafeKit et la HA Linux open source (Pacemaker/Corosync/DRBD), Quand SafeKit n’est pas le bon choix pour Podman, FAQ : comment SafeKit met-il en œuvre la haute disponibilité pour Podman ?, Pages associées"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-podman, what-safekit-protects-podman, podman-mirror-safe-configuration, safekit-mirror-cluster, safekit-vs-container-orchestrators, safekit-podman-comparison, safekit-vs-linux-ha-stack, safekit-ha-limitations, how-safekit-implements-podman-ha, related-pages"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "Haute disponibilité des conteneurs avec SafeKit : conteneurs répliqués en temps réel entre deux serveurs avec basculement automatique"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Podman"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Haute disponibilité Podman sans perte de données {#podman-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Haute disponibilité Podman avec SafeKit : une alternative simple à Kubernetes, avec réplication synchrone, failover et actif-actif sur 2 serveurs.

</div>

![Haute disponibilité des conteneurs avec SafeKit : conteneurs répliqués en temps réel entre deux serveurs avec basculement automatique](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Cluster Podman actif-actif SafeKit : le conteneur 1 est principal sur le serveur 1 et le conteneur 2 sur le serveur 2, chacun répliqué en temps réel sur l’autre serveur](/images/fr/safekit-podman-active-active-720-720.svg "w:512")

**Haute disponibilité des conteneurs Podman avec l’architecture sans SAN de SafeKit.**

Vous pouvez exécuter plusieurs conteneurs dans le même cluster à 2 nœuds. Déployez le module **mirror.safe** plusieurs fois sous des noms différents, un module pour chaque conteneur ou groupe de conteneurs. Chaque module a sa propre adresse IP virtuelle, ses propres répertoires répliqués et ses propres scripts de redémarrage.

Chaque module réplique les données de son conteneur en temps réel et bascule indépendamment. Le conteneur 1 peut s’exécuter sur le serveur 1 pendant que le conteneur 2 s’exécute sur le serveur 2 : les deux serveurs sont actifs et se partagent la charge. C’est un **cluster actif-actif**. Si un serveur tombe en panne, l’autre serveur exécute tous les conteneurs.

Avec la console web SafeKit, vous pouvez déplacer chaque module d’un serveur à l’autre pour équilibrer la charge. Dimensionnez chaque serveur pour qu’il puisse exécuter seul tous les conteneurs après un failover. Un cluster peut exécuter jusqu’à 32 modules mirror.

C’est une alternative simple à **Kubernetes** pour les sites à deux serveurs. Elle a des limites claires : le partage de charge est statique (vous décidez quel serveur exécute chaque conteneur), le cluster n’a que 2 nœuds, et il n’y a ni ordonnancement ni mise à l’échelle automatique des conteneurs. En contrepartie, elle est beaucoup plus simple à déployer et à exploiter : pas de plan de contrôle, pas de quorum etcd à 3 nœuds, ni d’Ingress ou de couche de stockage distribué à gérer. Si vous avez besoin de Kubernetes sur deux serveurs, consultez [la haute disponibilité de Kubernetes K3s avec seulement deux nœuds](</fr/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>).

## Comment le cluster mirror SafeKit sans SAN fonctionne avec Podman {#how-the-sanless-safekit-mirror-cluster-works-with-podman}

SafeKit est une solution de haute disponibilité simple pour les conteneurs. Elle est conçue pour les organisations qui trouvent **Kubernetes** trop lourd ou trop complexe pour des charges de travail locales ou en périphérie (edge).

**SafeKit** fournit un **cluster de haute disponibilité à 2 nœuds pour Podman** sous Linux, dans un seul logiciel. Il remplace la pile HA Linux complexe que vous devez construire vous-même : **Corosync** pour l’appartenance des nœuds, **Pacemaker** pour la gestion des ressources et **DRBD** pour la réplication au niveau bloc.

SafeKit utilise la réplication synchrone en temps réel et une **adresse IP virtuelle basculée automatiquement**. Le résultat est un **cluster sans SAN** : aucun stockage partagé coûteux n’est nécessaire. Les clients se reconnectent de manière transparente, le basculement est rapide et automatique, et il n’y a **aucune perte de données (RPO=0)**.

  * ✅ **Alternative à Kubernetes :** haute disponibilité pour les conteneurs sans le réseau (Ingress, répartiteurs de charge) ni l’orchestration de Kubernetes.
  * ✅ **Architecture simple :** un seul logiciel remplace Corosync, Pacemaker et DRBD.
  * ✅ **Pas de stockage partagé :** architecture sans SAN avec disques locaux et réplication au niveau octet.
  * ✅ **Basculement automatique de l’IP virtuelle (VIP) :** les clients se reconnectent de manière transparente après un basculement.
  * ✅ **Réplication synchrone :** aucune perte de données (RPO=0) entre les deux nœuds.
  * ✅ **Basculement et failback automatiques :** l’application redémarre rapidement sur l’autre nœud, sans script manuel.



<a class="btn-quick-install" href="/fr/quick-install/safekit-quick-installation-guide-with-podman/">⚡ Guide d’installation rapide de la HA pour Podman ></a>

## Ce que SafeKit protège dans un déploiement Podman {#what-safekit-protects-podman}

Podman est installé sur les deux serveurs. Podman n’a pas de démon : chaque conteneur s’exécute comme un processus normal. Il n’y a donc pas de service moteur à basculer. SafeKit réplique uniquement les **données persistantes** de vos conteneurs :

  * les **volumes Podman**, dans `/var/lib/containers/storage/volumes/<volume>/_data` pour les conteneurs exécutés par root,
  * les **répertoires de l’hôte** montés dans les conteneurs (bind mounts),
  * en option, vos **fichiers Quadlet**, votre fichier Compose ou vos fichiers de configuration, si vous les placez dans un répertoire répliqué.

Ne répliquez pas tout le stockage des conteneurs (`/var/lib/containers/storage`) : il contient les images et l’état de chaque serveur.

Les **images** des conteneurs ne sont pas répliquées. Téléchargez-les (pull) sur les deux serveurs, depuis le même registre et avec les mêmes tags. Créez les conteneurs sur les deux serveurs sans les démarrer, par exemple avec `podman create`.

Les clients se connectent à l’application par une **adresse IP virtuelle**. Après un basculement, ils se reconnectent à la même adresse sur l’autre serveur.

## Comment configurer le module mirror.safe pour Podman {#podman-mirror-safe-configuration}

Podman utilise le module générique **mirror.safe**, livré avec SafeKit. Vous renseignez quelques valeurs dans la console web SafeKit :

| Paramètre | Valeur pour Podman |
|---|---|
| Adresse IP virtuelle | L’adresse utilisée par les clients. Publiez les ports des conteneurs sur toutes les adresses de l’hôte (comportement par défaut de `-p 8080:80`), pour que le conteneur réponde sur l’adresse IP virtuelle. |
| Répertoires répliqués | Les répertoires `_data` des volumes Podman (`podman volume inspect <volume>` donne le chemin) et les répertoires de l’hôte montés par bind mount. |
| Script `start_prim` | Démarre les conteneurs, par exemple `podman start <container>`, `podman pod start <pod>`, ou `systemctl start <container>.service` pour un conteneur défini avec Quadlet. |
| Script `stop_prim` | Les arrête, par exemple `podman stop <container>`, `podman pod stop <pod>` ou `systemctl stop <container>.service`. |
| Démarrage au boot | Les conteneurs ne doivent pas démarrer au boot : c’est SafeKit qui les démarre, uniquement sur le serveur principal. Avec Quadlet, n’ajoutez pas le conteneur à une cible de démarrage (target). |
| SELinux | Si SELinux bloque l’accès à un répertoire monté par bind mount, démarrez le conteneur avec `--security-opt label=disable`, ou réétiquetez le répertoire avec l’option `:Z` sur les deux serveurs. |

SafeKit exécute `start_prim` sur le serveur principal, et `stop_prim` avant un basculement automatique ou manuel. Vous pouvez mettre n’importe quelle commande dans ces scripts, par exemple pour démarrer plusieurs conteneurs ou pods dans un ordre donné.

**Conteneurs rootless :** les volumes d’un utilisateur se trouvent dans `~/.local/share/containers/storage/volumes/`. Répliquez ces répertoires et démarrez les conteneurs sous cet utilisateur dans `start_prim`, par exemple avec `runuser -l <user> -c "podman start <container>"`.

### Protéger l’application qui s’exécute dans les conteneurs {#podman-application-checkers}

  * **Un module par application :** placez les conteneurs ou le pod d’une même application (par exemple un serveur web et sa base de données) dans le même module, avec leurs volumes. SafeKit les démarre, les arrête et les bascule ensemble.
  * **Checkers applicatifs :** ajoutez un checker TCP sur l’adresse IP virtuelle et le port de l’application, ou un checker personnalisé : un script qui teste l’application, par exemple avec une requête HTTP ou une requête SQL, ou qui vérifie avec `podman ps` que le conteneur est en cours d’exécution. Quand un checker détecte une panne, SafeKit redémarre les conteneurs sur le même serveur ou les bascule sur l’autre serveur.

## Comment fonctionne le cluster mirror SafeKit pour Podman ? {#safekit-mirror-cluster}

  1. **Fonctionnement normal :** les conteneurs s’exécutent sur le serveur principal. SafeKit réplique en temps réel et de façon synchrone chaque écriture dans leurs volumes et répertoires vers le serveur secondaire (RPO = 0).
  2. **Panne :** si le serveur principal s’arrête, le serveur secondaire le détecte (30 secondes par défaut). Si un checker détecte une panne applicative, SafeKit redémarre d’abord les conteneurs sur le même serveur.
  3. **Basculement :** le serveur secondaire prend l’adresse IP virtuelle et exécute `start_prim`. Les conteneurs démarrent à partir de leurs volumes à jour.
  4. **Reprise :** les applications des conteneurs démarrent comme après une coupure de courant. Comme chaque écriture a été répliquée de façon synchrone, aucune donnée validée n’est perdue.
  5. **Failback :** quand le premier serveur revient, SafeKit resynchronise en arrière-plan uniquement les données modifiées. Les conteneurs continuent de fonctionner pendant ce temps.

Le temps de basculement est égal au temps de détection plus le temps de démarrage des conteneurs.

Pour en savoir plus sur la réplication, les heartbeats et la protection contre le split brain, consultez l’[architecture du cluster mirror](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Comparaison : SafeKit et les orchestrateurs de conteneurs (Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

Critère | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
Nombre minimal de nœuds pour la HA | 2 | 3 nœuds de plan de contrôle (quorum etcd) | 3 managers (quorum Raft) | 3 serveurs (quorum Raft)  
Réplication des données persistantes | Intégrée : réplication synchrone | Couche de stockage séparée : SAN/NAS ou stockage distribué (CSI) | Stockage externe (plugins de volume ou CSI) | Stockage externe (plugins CSI)  
Partage de charge | Statique : vous choisissez le serveur de chaque conteneur | Ordonnancement et mise à l’échelle automatiques | Ordonnancement automatique des services répliqués | Ordonnancement automatique  
Déploiement et exploitation | Simple : un seul produit et une console web | Complexe : plan de contrôle, réseau et stockage à gérer | Plus simple que Kubernetes | Plus simple que Kubernetes  

Kubernetes est une marque déposée de The Linux Foundation. Docker et Docker Swarm sont des marques de Docker, Inc. HashiCorp et Nomad sont des marques de HashiCorp, Inc. DRBD est une marque déposée de LINBIT.

## Comparaison : cluster SafeKit sans SAN et HA Podman traditionnelle {#safekit-podman-comparison}

Fonction | HA traditionnelle (Kubernetes / stockage partagé) | SafeKit (mirror sans SAN)  
---|---|---  
Architecture de stockage | Nécessite un **SAN ou NAS** coûteux (disque partagé) | Sans partage : disques locaux uniquement  
Type de réplication | Souvent au niveau bloc (complexe à configurer) | Réplication de fichiers au niveau octet (transparente)  
Cohérence des données | Dépend de la fiabilité du stockage externe | Réplication synchrone (RPO=0)  
Configuration réseau | Complexe (répartiteurs de charge, Ingress, etc.) | Basculement automatique de l’IP virtuelle (VIP)  
Compétences requises | Expert (spécialistes Kubernetes et clustering) | Simple : aucune compétence particulière  
Failback | Resynchronisation manuelle ou complexe | Resynchronisation automatique des données modifiées  
  
## Comparaison : SafeKit et la HA Linux open source (Pacemaker/Corosync/DRBD) {#safekit-vs-linux-ha-stack}

Fonction | Pile HA Linux (Pacemaker + Corosync + DRBD) | SafeKit (mirror sans SAN)  
---|---|---  
Architecture | Modulaire : 3 outils distincts ou plus et des modules noyau à gérer. | Tout-en-un : un seul logiciel pour la réplication et le basculement.  
Niveau de réplication | Niveau bloc (DRBD) : réplique toute la partition ou tout le volume disque. | Niveau octet (SafeKit) : réplique uniquement les données modifiées dans les fichiers.  
Configuration | Complexe : expertise en ligne de commande nécessaire pour programmer les contraintes d’ordre (IP virtuelle, montages), les scripts de reprise et les règles de quorum/fencing. | Simple : console web et modules applicatifs prêts à l’emploi.  
Fencing (STONITH) | Obligatoire pour éviter la corruption des données : STONITH (Shoot The Other Node In The Head) coupe ou redémarre le serveur en panne via un dispositif de fencing, par exemple la carte d’administration du serveur (IPMI/iDRAC/iLO), un watchdog avec SBD ou une API cloud. | Logiciel : [résolution du split brain sans matériel supplémentaire.](</fr/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
Failback | Manuel et technique : risque de divergence des données ou de split brain pendant la resynchronisation. | Automatique et transparent : resynchronisation en arrière-plan et failback sûr.  
Maintenance | Compétences spécialisées nécessaires pour mettre à jour et dépanner chaque composant. | Facile à maintenir par les administrateurs système avec la console web.  

## Quand SafeKit n’est pas le bon choix pour Podman {#safekit-ha-limitations}

  * **Vous avez besoin d’ordonnancement automatique, de mise à l’échelle ou de plus de deux nœuds :** utilisez un orchestrateur comme Kubernetes. Avec SafeKit, vous choisissez le serveur qui exécute chaque groupe de conteneurs.
  * **Les conteneurs sont sans état :** s’ils ne conservent aucune donnée, plusieurs instances derrière un répartiteur de charge peuvent suffire. SafeKit propose aussi des [clusters farm](/fr/architectures/network-load-balancing-cluster/) avec équilibrage de charge pour les applications sans état.
  * **Les deux sites sont très éloignés :** la réplication synchrone nécessite une faible latence, en général un temps aller-retour inférieur à 5 ms. En cas de latence élevée, utilisez une réplication asynchrone.
  * **Les volumes de données sont très volumineux ou contiennent des millions de fichiers :** après une panne, la resynchronisation prend environ 3 heures par To sur un réseau à 1 Gb/s et environ 1 heure par To à 10 Gb/s. Elle est aussi plus longue au-delà d’environ 1 million de fichiers.
  * **Vous avez besoin de plus de 32 modules indépendants :** un cluster SafeKit exécute au maximum 32 modules mirror.

Consultez toutes les limitations dans le [guide d’installation rapide de Podman](/fr/quick-install/safekit-quick-installation-guide-with-podman/#safekit-ha-limitations).

## FAQ : comment SafeKit met-il en œuvre la haute disponibilité pour Podman ? {#how-safekit-implements-podman-ha}

### Comment obtenir la haute disponibilité pour Podman sur deux serveurs ? {#how-can-i-achieve-high-availability-for-podman-on-two-servers}

**SafeKit** fournit la haute disponibilité entre deux serveurs redondants, sans disque partagé. Vous configurez la **réplication en temps réel** des répertoires qui contiennent les données persistantes des conteneurs. Si un serveur tombe en panne, SafeKit bascule automatiquement et redémarre les conteneurs sur l’autre serveur en quelques secondes.

### Comment fonctionne le basculement réseau automatique pour les conteneurs Podman ? {#how-does-automatic-network-failover-work-for-podman-containers}

SafeKit utilise une **adresse IP virtuelle (VIP) basculée automatiquement**. Les clients se connectent à cette adresse unique. Si le serveur primaire tombe en panne, SafeKit déplace l’IP virtuelle sur l’autre serveur avec un **ARP gratuit**. Les clients se reconnectent alors de manière transparente à la même adresse IP, sur le serveur où l’application a redémarré.

### Qu’est-ce qu’un cluster « sans SAN » pour Podman ? {#what-is-a-sanless-cluster-for-podman}

Un **cluster sans SAN** fournit la haute disponibilité sans réseau de stockage (SAN) ni stockage en réseau (NAS) coûteux. **SafeKit** utilise la **réplication synchrone** pour copier les données entre les disques locaux des deux serveurs. Le stockage partagé n’est plus un point de défaillance unique, et l’**objectif de point de reprise (RPO) est zéro** : aucune donnée n’est perdue lors d’un basculement.

### Peut-on mettre en place un cluster Podman sans compétences Kubernetes ? {#is-it-possible-to-set-up-a-podman-cluster-without-kubernetes-skills}

Oui. Cet article explique comment [mettre en place rapidement un cluster Podman](</fr/quick-install/safekit-quick-installation-guide-with-podman/>) sans compétences en clustering et sans Kubernetes. Les **scripts de redémarrage** de SafeKit démarrent et arrêtent automatiquement les conteneurs. Cette solution est beaucoup plus simple à déployer et à maintenir que Kubernetes.

### En quoi la réplication SafeKit diffère-t-elle des solutions au niveau bloc comme DRBD ? {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-podman}

La plupart des solutions sans SAN, comme DRBD, utilisent la **réplication au niveau bloc**. **SafeKit** utilise la **réplication au niveau fichier**. C’est transparent pour l’application : vous n’avez pas besoin de déplacer les données vers un nouveau volume disque répliqué. Il suffit de configurer les répertoires existants de l’application à répliquer, même sur le **disque système**. La haute disponibilité est mise en œuvre là où l’application est déjà installée, sans reconfiguration des disques ni modification de l’application.

### SafeKit peut-il assurer la haute disponibilité d’autres applications ? {#can-safekit-provide-high-availability-for-applications-beyond-podman}

Oui. **SafeKit** est un logiciel de haute disponibilité générique pour **Windows et Linux**. Il fournit la **réplication en temps réel et le basculement automatique** pour tout répertoire, service ou base de données. Il prend en charge de nombreuses technologies : **machines virtuelles Hyper-V et KVM**, **Podman**, **K3s** et **applications cloud**. SafeKit protège les charges de travail critiques dans tout environnement informatique, sans matériel spécial.

### Puis-je exécuter plusieurs conteneurs Podman dans un cluster actif-actif ? {#can-i-run-several-podman-containers-in-an-active-active-cluster}

Oui. Déployez un module **mirror.safe** pour chaque conteneur, sous un nom différent. Chaque module réplique et redémarre son conteneur indépendamment, avec sa propre adresse IP virtuelle. Certains conteneurs s’exécutent sur le serveur 1 et d’autres sur le serveur 2 : les deux serveurs sont donc actifs. Avec la console SafeKit, vous pouvez déplacer chaque conteneur d’un serveur à l’autre pour équilibrer la charge.

### SafeKit fonctionne-t-il avec Podman rootless ? {#podman-rootless}

Oui. Répliquez les volumes stockés dans le répertoire personnel de l’utilisateur, et démarrez les conteneurs sous cet utilisateur dans le script `start_prim`. L’utilisateur et sa configuration doivent exister sur les deux serveurs.

### Puis-je utiliser Quadlet et systemd pour gérer les conteneurs ? {#podman-quadlet-systemd}

Oui. Définissez les conteneurs avec des fichiers Quadlet sur les deux serveurs, sans les activer au boot. Placez ensuite les commandes `systemctl start` et `systemctl stop` des services générés dans `start_prim` et `stop_prim`.

## Pages associées {#related-pages}

  * [Guide d’installation rapide : Podman (mirror.safe)](/fr/quick-install/safekit-quick-installation-guide-with-podman/)
  * [Haute disponibilité Docker](/fr/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Haute disponibilité Kubernetes K3s avec deux nœuds](/fr/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/)
  * [Architecture du cluster mirror : réplication en temps réel et basculement](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Haute disponibilité KVM](/fr/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Toutes les solutions de haute disponibilité SafeKit](/fr/solutions/)

{{%  insert-safekit-4-buttons-fr  %}}
