---
title: "Haute disponibilité Kubernetes K3s avec seulement deux nœuds"
canonical: "https://safekit.eviden.com/fr/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "Haute disponibilité K3s sur 2 nœuds avec SafeKit : datastore MariaDB et volumes NFS répliqués, IP virtuelle et basculement automatique, sans quorum etcd ni Longhorn."
category: "solutions"
lang: "fr"
topics: "Haute disponibilité K3s simple : pourquoi choisir SafeKit plutôt que MetalLB et Longhorn ?, Comment fonctionne le cluster mirror SafeKit avec Kubernetes K3s ?, Fonctionnement du module k3s.safe, Comparaison : SafeKit et la pile K3s standard (MetalLB et Longhorn), Quand SafeKit n’est pas le bon choix pour K3s, FAQ : comment SafeKit met-il en œuvre un cluster de haute disponibilité Kubernetes K3s ?, Pages associées"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, k3s-safe-module, safekit-k3s-ha-comparison, safekit-ha-limitations, safekit-mirror-k3s-cluster, related-pages"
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
schemaApplications: ["K3s"]
schemaMentions: [{"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}, {"name": "kube-vip", "maker": "kube-vip project"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Haute disponibilité Kubernetes K3s avec seulement deux nœuds {#kubernetes-k3s-high-availability-with-just-two-nodes}

<div class="hero">

<div class="hero-copy">

Haute disponibilité Kubernetes K3s sur deux nœuds avec SafeKit : réplication synchrone et basculement automatique, sans stockage externe ni quorum etcd.

</div>

![Haute disponibilité des conteneurs avec SafeKit : conteneurs répliqués en temps réel entre deux serveurs avec basculement automatique](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Architecture SafeKit pour la haute disponibilité K3s à 2 nœuds : IP virtuelle, réplication en temps réel et basculement automatique](/images/fr/safekit-mirror-k3s-1024.svg "w:512")

**Haute disponibilité (HA) sans partage pour les clusters K3s à 2 nœuds**

## Haute disponibilité K3s simple : pourquoi choisir SafeKit plutôt que MetalLB et Longhorn ? {#safekit-k3s-ha-introduction}

Les compléments open source habituels pour la haute disponibilité de K3s (MetalLB ou kube-vip pour l’IP virtuelle, Longhorn pour le stockage répliqué) fonctionnent bien dans les grands datacenters, mais ils sont complexes pour des sites locaux à 2 nœuds. **SafeKit** remplace ces outils réseau et stockage distincts par un seul moteur de haute disponibilité.

### Pourquoi utiliser SafeKit pour la haute disponibilité (HA) de K3s à 2 nœuds ? {#why-use-safekit-for-2-node-k3s-high-availability-ha}

  * **Vraie haute disponibilité à 2 nœuds :** SafeKit fournit une redondance complète avec seulement **2 nœuds**. Aucun troisième nœud n’est nécessaire pour le quorum _etcd_.
  * **Aucune perte de données (RPO=0) :** la **réplication synchrone au niveau octet** remplace un stockage bloc lourd, avec les performances de disques SSD locaux.
  * **Réplication au niveau fichier :** la réplication est transparente pour l’application. SafeKit protège les bases de données et tous les répertoires et données associés. Vous répliquez les répertoires existants là où ils sont installés, même sur le **disque système**.
  * **IP virtuelle (VIP) intégrée :** SafeKit gère l’adresse IP du cluster au niveau du noyau. Vous n’avez pas besoin de configurer **MetalLB**.
  * **Basculement et failback automatiques :** si un nœud tombe en panne, l’autre nœud prend le relais immédiatement. Quand le nœud en panne est réparé, SafeKit **resynchronise automatiquement les données**, sans action manuelle.
  * **Très faible surcharge :** SafeKit n’a besoin ni de pods de stockage (CSI/Longhorn) ni de pods réseau (CNI/MetalLB). Davantage de RAM et de CPU restent disponibles pour vos applications.
  * **Pour les généralistes IT :** une **console web simple** et des scripts de déploiement automatique remplacent le **YAML d’infrastructure** complexe pour le réseau et le stockage. Vous vous concentrez sur vos applications.


<a class="btn-quick-install" href="/fr/quick-install/safekit-quick-installation-guide-with-kubernetes/">⚡ Guide d’installation rapide d’un cluster HA Kubernetes ></a>

## Comment fonctionne le cluster mirror SafeKit avec Kubernetes K3s ? {#safekit-mirror-cluster}

### Comment SafeKit assure-t-il la haute disponibilité de K3s ? {#safekit-k3s-architecture-table}

**Architecture et redondance d’un cluster K3s à 2 nœuds avec SafeKit**

Cluster K3s à 2 nœuds | SafeKit PRIM (nœud primaire) | SafeKit SECOND (nœud secondaire)  
---|---|---  
Charge de travail | Les services master et agent K3s sont actifs : ils gèrent le cluster et exécutent les pods. | Les services master et agent K3s sont aussi actifs : ils partagent la charge et assurent la haute disponibilité.  
Stockage NFS et PV |  • Héberge l’IP virtuelle et le port NFS<br>• Gère les exports NFS actifs<br>• Stocke les volumes persistants (PV) K3s  | Miroir synchrone : SafeKit réplique tous les volumes persistants en temps réel, sans perte de données.  
Base de configuration |  • Héberge l’IP virtuelle et le port MariaDB<br>• Gère la base de configuration K3s active  | Réplication de la base : la base MariaDB est mise en miroir de façon synchrone, et l’état du cluster est conservé en cas de basculement.  
  
**Basculement automatique :** si le nœud primaire tombe en panne, SafeKit déplace automatiquement les IP virtuelles et les services de stockage vers le nœud secondaire. Le cluster K3s continue de fonctionner.

### Étape 1 : réplication de fichiers au niveau octet dans un cluster mirror {#step-1-byte-level-file-replication-in-a-mirror-cluster}

Cette étape montre l’architecture de haute disponibilité entre le **serveur 1 (PRIM)** et le **serveur 2 (SECOND)**. Les deux serveurs exécutent les composants master et agent K3s, comme le montre le [tableau d’architecture](#safekit-k3s-architecture-table).


![Réplication de fichiers au niveau octet dans un cluster mirror Kubernetes K3s](/images/en/safekit-prim-second-300.png "w:300")


L’**IP virtuelle (VIP)**, le **stockage persistant NFS** et **MariaDB** sont actifs uniquement sur le serveur 1 (PRIM). Les masters K3s des deux nœuds lisent l’état du cluster via l’IP virtuelle et le port MariaDB. SafeKit assure la [réplication synchrone](</fr/best-practises/synchronous-replication-vs-asynchronous-replication/>) de MariaDB et des fichiers NFS persistants : **aucune donnée n’est perdue (RPO=0)** après une panne.

Les masters K3s répartissent la charge sur les deux nœuds (ou plus) en communiquant directement avec les agents K3s. Les clients externes se connectent à l’[adresse IP virtuelle du cluster](</fr/best-practises/how-a-virtual-ip-address-works/>) sur le nœud PRIM. Avec les mécanismes Kubernetes standard, le master K3s envoie le trafic vers les pods des différents nœuds. Les pods accèdent aussi à leurs **volumes persistants (PV)** sur le serveur PRIM via l’IP virtuelle et le port NFS.

### Étape 2 : basculement automatique et continuité de service {#step-2-automatic-failover-and-service-continuity}

Quand le **serveur 1 (PRIM)** tombe en panne, le **serveur 2 (SECOND)** prend automatiquement le relais du cluster.


![Basculement dans un cluster mirror Kubernetes K3s](/images/en/safekit-stop-alone-300.png "w:300")


SafeKit détecte la panne et déplace immédiatement l’**adresse IP virtuelle** du cluster vers le serveur 2. Il démarre ensuite **MariaDB** et les **services NFS** locaux. Grâce à la réplication synchrone de l’étape 1, toutes les bases MariaDB et tous les fichiers des volumes persistants (PV) NFS sont déjà à jour sur le serveur 2 : aucune donnée n’est perdue.

L’état du cluster est conservé, donc le **master K3s** du serveur 2 continue de fonctionner. Il détecte la perte de l’agent du serveur 1 et replanifie automatiquement les pods concernés sur les agents K3s restants. Le temps total de basculement (RTO) est égal au temps de détection de la panne (30 secondes par défaut) plus le temps de démarrage de K3s sur le nœud secondaire.

Pendant l’arrêt du serveur 1, MariaDB et NFS continuent de fonctionner sur le serveur 2 et écrivent les modifications uniquement en local.

### Étape 3 : failback et réintégration automatique {#step-3-failback-and-automatic-reintegration}

Le **failback** a lieu quand le serveur 1 redémarre après la correction du problème. SafeKit resynchronise automatiquement les fichiers MariaDB et NFS, et copie uniquement les données modifiées sur le serveur 2 pendant l’arrêt. La réintégration **n’interrompt pas le service** : le master et l’agent K3s continuent de fonctionner sur le serveur 2.


![Resynchronisation automatique et failback dans un cluster mirror K3s](/images/en/safekit-resynchro-alone-300.png "w:300")


SafeKit adapte le temps de reprise à la façon dont le serveur s’est arrêté :

  * **Arrêt propre :** si SafeKit a été arrêté normalement sur le serveur 1, seules les zones modifiées dans les fichiers sont resynchronisées, grâce aux **bitmaps de suivi des modifications**. La réintégration est très rapide.
  * **Crash système (par exemple une coupure de courant) :** si le serveur 1 s’est arrêté anormalement, les bitmaps ne sont pas utilisés, par sécurité. SafeKit resynchronise tous les fichiers modifiés après le dernier point de synchronisation, ce qui garantit l’**intégrité complète des données**.


### Étape 4 : haute disponibilité et répartition de charge rétablies {#step-4-restoring-high-availability-and-load-distribution}

Après la réintégration, le cluster est de nouveau en **mode miroir complet**, comme à l’étape 1. La haute disponibilité est rétablie : **MariaDB** et **NFS** restent actifs sur le serveur 2, et SafeKit réplique en temps réel toutes les modifications de fichiers vers le serveur 1.


![Retour au fonctionnement normal dans un cluster mirror Kubernetes K3s](/images/en/safekit-second-prim-300.png "w:300")


Le **master K3s** et l’**agent K3s** redémarrent automatiquement sur le serveur 1. L’ordonnanceur Kubernetes considère de nouveau le serveur 1 comme un nœud sain et peut y replacer des pods pour répartir la charge sur les deux serveurs.

Si l’administrateur veut que MariaDB et NFS s’exécutent de nouveau sur le serveur 1 (son rôle PRIM d’origine), il peut lancer une **bascule** manuellement dans la console web au moment opportun, ou l’automatiser dans la configuration.

## Fonctionnement du module k3s.safe {#k3s-safe-module}

Le module **k3s.safe** est une configuration SafeKit prête à l’emploi pour un cluster K3s à 2 nœuds sous Linux. Le script `k3sconfig.sh`, livré avec le module, installe MariaDB, le serveur NFS, SafeKit et K3s sur deux nœuds Ubuntu 24.04 et configure le module.

| Paramètre | Valeur dans k3s.safe |
|---|---|
| `VIRTUALIP` | L’adresse IP virtuelle du cluster. MariaDB et le serveur NFS écoutent sur cette adresse, et les clients accèdent aux services K3s par cette adresse. |
| Datastore K3s | K3s stocke l’état du cluster dans **MariaDB** (datastore externe) au lieu d’etcd. SafeKit réplique `/var/lib/mysql` et surveille le processus `mariadbd` (macro `MYSQLPROC`). |
| `STORAGEDIR` | `/var/SKreplicated-storage` par défaut. Il contient un seul fichier, `replicatedVolume`, formaté avec un système de fichiers XFS. SafeKit réplique ce répertoire. |
| `NFSPROVDIR` | `/var/SKexported-storage` par défaut. Le nœud primaire monte le fichier du volume répliqué sur ce répertoire et l’exporte en NFS. |
| Volumes persistants | Le chart Helm `nfs-subdir-external-provisioner` crée les volumes persistants (PV) des pods sur ce partage NFS, avec la classe de stockage `nfs-client`. |

Ce que font les scripts du module :

  * **Sur le nœud primaire (`start_prim`) :** démarre MariaDB sur l’IP virtuelle, monte le volume répliqué, démarre le serveur NFS et exporte le partage, puis démarre K3s et rend le nœud planifiable (`kubectl uncordon`).
  * **Sur le nœud secondaire (`start_second`) :** démarre K3s et rend le nœud planifiable. Les deux nœuds exécutent des pods.
  * **À l’arrêt (`stop_prim`) :** vide le nœud de ses pods (`kubectl drain`), arrête K3s, arrête le serveur NFS et démonte le volume, puis arrête MariaDB.

Les scripts sont modifiables dans la console web si votre déploiement nécessite d’autres actions.

### Protéger les applications qui s’exécutent dans K3s {#k3s-application-checkers}

Vous déployez vos applications avec les outils Kubernetes habituels (Helm, YAML). Utilisez la classe de stockage `nfs-client` pour leurs volumes persistants : leurs données sont alors répliquées par SafeKit. Le répartiteur de charge de services de K3s (Klipper) écoute sur l’adresse IP virtuelle : après un basculement, les utilisateurs accèdent donc aux applications à l’adresse `http://<virtual-ip>:<port>`.

  * **Sondes Kubernetes :** K3s redémarre un pod en panne grâce à ses sondes liveness, sur l’un ou l’autre nœud.
  * **Checkers SafeKit :** ajoutez un checker TCP sur l’adresse IP virtuelle et le port d’un service critique, ou un checker personnalisé : un script qui teste l’application, par exemple avec une requête HTTP. Quand un checker détecte une panne, SafeKit redémarre le module sur le même nœud ou le bascule sur l’autre nœud.

## Comparaison : SafeKit et la pile K3s standard (MetalLB et Longhorn) {#safekit-k3s-ha-comparison}

**Comparaison : SafeKit et la pile open source standard (MetalLB + Longhorn)**

Fonction | SafeKit (k3s.safe) | MetalLB + Longhorn (Kubernetes standard)  
---|---|---  
Architecture | Tout-en-un : réseau, réplication et basculement dans un seul package. | Pile à construire soi-même : plusieurs packages distincts (CNI, CSI, répartiteur de charge).  
Matériel | Vraie HA à 2 nœuds : redondance complète sans troisième nœud témoin. | 3 nœuds serveurs avec etcd intégré, ou 2 nœuds serveurs avec une base de données externe qui doit elle-même être hautement disponible. Longhorn conserve 3 réplicas par défaut.  
Réseau (VIP) | Natif : l’IP virtuelle est gérée par le système d’exploitation, de façon transparente pour K3s. | Complexe : MetalLB doit être installé avec une configuration L2 ou BGP, avec des pods speaker qui consomment du CPU et de la RAM sur chaque nœud.  
Stockage | Réplication synchrone au niveau octet : réplication en temps réel des répertoires existants, sur des disques système standard, avec une faible charge CPU et réseau. | Niveau bloc : stockage bloc distribué (Longhorn) avec des pods de stockage, qui consomment plus de ressources.  
Basculement | Indépendant : SafeKit s’exécute en dehors du runtime de conteneurs. Il surveille directement le système d’exploitation et le matériel, donc le basculement fonctionne même si le plan de contrôle Kubernetes ou le moteur de conteneurs est bloqué. | Dépend de la détection des nœuds par Kubernetes : un nœud en panne passe NotReady après environ 1 minute, et les pods qui utilisent un volume Longhorn redémarrent sur un autre nœud après environ 5 à 7 minutes, avec le paramètre Longhorn « Pod Deletion Policy When Node is Down » ou une suppression forcée manuelle.  
Administration | Simple : une seule console web, sans expert Kubernetes. | Spécialisée : exige une bonne connaissance de YAML, de Helm et des contrôleurs Kubernetes.  
  
**En résumé**, une pile standard (MetalLB + Longhorn) est modulaire et convient aux experts Kubernetes, mais le basculement du réseau et du stockage dépend de la détection des nœuds par Kubernetes. **SafeKit** fonctionne comme une couche indépendante, en dehors de Kubernetes : il détecte un nœud en panne avec ses propres heartbeats et bascule l’IP virtuelle, MariaDB et le stockage NFS sur l’autre nœud. La reprise est automatique et les données restent cohérentes, sans quorum à 3 nœuds et sans configuration complexe.

SafeKit a aussi des limites : le cluster n’a que 2 nœuds, et les volumes persistants sont servis en NFS par le nœud principal, donc les pods du nœud secondaire y accèdent par le réseau.

Kubernetes est une marque déposée de The Linux Foundation.

## Quand SafeKit n’est pas le bon choix pour K3s {#safekit-ha-limitations}

  * **Vous avez besoin de plus de deux nœuds ou d’un grand cluster :** utilisez K3s avec etcd intégré sur trois nœuds serveurs, ou avec un datastore externe hautement disponible, et un stockage distribué comme Longhorn.
  * **Les pods ont besoin d’un stockage très rapide :** les volumes persistants sont servis en NFS par le nœud primaire. Les pods du nœud secondaire y accèdent par le réseau. Pour les bases de données à fortes E/S, envisagez un module au niveau applicatif, par exemple le module [PostgreSQL](/fr/solutions/postgresql-high-availability-synchronous-replication-failover/) ou [MySQL](/fr/solutions/mysql-high-availability-synchronous-replication-failover/) en dehors de Kubernetes.
  * **Les deux sites sont très éloignés :** la réplication synchrone nécessite une faible latence, en général un temps aller-retour inférieur à 5 ms. En cas de latence élevée, utilisez une réplication asynchrone.
  * **Les volumes sont très volumineux :** après une panne, la resynchronisation prend environ 3 heures par To sur un réseau à 1 Gb/s et environ 1 heure par To à 10 Gb/s. Comme les volumes persistants sont dans un seul fichier de volume, le nombre de fichiers dans les pods n’a pas d’impact.
  * **Votre distribution Linux n’est pas Ubuntu 24.04 :** `k3sconfig.sh` est écrit pour Ubuntu 24.04. Sur une autre distribution, adaptez les noms de paquets et les chemins dans le script.

Consultez toutes les limitations dans le [guide d’installation rapide de Kubernetes K3s](/fr/quick-install/safekit-quick-installation-guide-with-kubernetes/#safekit-ha-limitations).

## FAQ : comment SafeKit met-il en œuvre un cluster de haute disponibilité Kubernetes K3s ? {#safekit-mirror-k3s-cluster}

### Comment mettre en œuvre la haute disponibilité d’un cluster Kubernetes K3s à 2 nœuds ? {#how-do-i-implement-high-availability-for-a-2-node-kubernetes-k3s-cluster}

Utilisez le **module mirror SafeKit k3s.safe**. Vous déployez un environnement redondant sans stockage NFS externe, sans base de configuration externe et sans expertise Kubernetes.

### Pourquoi utiliser K3s pour l’edge computing et l’IoT ? {#why-use-k3s-for-edge-and-iot-computing}

[K3s](<https://k3s.io/>) est le moteur Kubernetes de référence pour l’**IoT et l’edge computing**. C’est une distribution légère et certifiée, conçue pour les environnements aux ressources limitées. Il est plus simple à exploiter que Kubernetes standard et reste entièrement compatible.

### Quelles sont les principales fonctions du module mirror k3s.safe ? {#what-are-the-key-features-of-the-k3ssafe-mirror-module}

Le module k3s.safe fournit une pile HA complète pour K3s :

  * **Deux nœuds actifs :** 2 masters/agents K3s s’exécutent en même temps et hébergent des pods.
  * **Réplication de la base :** réplication en temps réel de la base de configuration MariaDB entre les nœuds.
  * **Stockage persistant :** réplication des volumes persistants via un provisionneur dynamique NFS intégré (nfs-client).
  * **Continuité réseau :** une adresse IP virtuelle donne aux clients un accès transparent.
  * **Reprise automatique :** basculement et failback automatiques.

### Ai-je besoin d’un troisième nœud pour le quorum ? {#k3s-no-third-node}

Non. K3s utilise MariaDB comme datastore au lieu d’etcd intégré : il n’a donc pas besoin d’un quorum etcd à 3 nœuds. SafeKit réplique MariaDB entre les deux nœuds et gère l’isolement réseau avec son checker split-brain. Vous pouvez ajouter un checker split-brain qui envoie un ping à un élément robuste du réseau, comme un routeur.

### Que deviennent les pods du nœud en panne ? {#k3s-pods-after-failover}

Le serveur K3s du nœud restant continue de fonctionner, car son datastore et les volumes persistants sont déjà sur ce nœud après le basculement. Il replanifie les pods du nœud en panne. Quand ce nœud devient primaire, le module retire l’autre nœud du cluster, pour que Kubernetes n’attende pas le délai d’expiration du nœud.

### Quelle classe de stockage mes applications doivent-elles utiliser ? {#k3s-storage-class}

La classe de stockage `nfs-client`, créée par le chart nfs-subdir-external-provisioner. Les volumes créés avec une autre classe de stockage, par exemple le provisionneur local-path de K3s, sont sur le disque local d’un seul nœud et ne sont pas répliqués.

### Existe-t-il une solution plus simple sans Kubernetes ? {#k3s-simpler-without-kubernetes}

Oui. Si vous n’avez besoin ni de l’API Kubernetes, ni des charts Helm, ni de l’ordonnancement automatique, exécutez vos conteneurs directement avec [Docker](/fr/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/) ou [Podman](/fr/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/) et le module générique mirror.safe. Vous déployez un module pour chaque conteneur ou groupe de conteneurs, avec sa propre adresse IP virtuelle et ses propres volumes répliqués. Certains conteneurs s’exécutent sur le serveur 1 et d’autres sur le serveur 2 : les deux serveurs sont actifs (actif-actif). Chaque module bascule indépendamment sur l’autre serveur. Il n’y a ni plan de contrôle Kubernetes, ni datastore, ni couche NFS à gérer. En contrepartie, vous choisissez le serveur qui exécute chaque conteneur : il n’y a ni ordonnancement ni mise à l’échelle automatique.

## Pages associées {#related-pages}

  * [Guide d’installation rapide : Kubernetes K3s (k3s.safe)](/fr/quick-install/safekit-quick-installation-guide-with-kubernetes/)
  * [Haute disponibilité Docker](/fr/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Haute disponibilité Podman](/fr/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [Architecture du cluster mirror : réplication en temps réel et basculement](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Haute disponibilité KVM](/fr/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Toutes les solutions de haute disponibilité SafeKit](/fr/solutions/)

{{%  insert-safekit-4-buttons-fr  %}}
