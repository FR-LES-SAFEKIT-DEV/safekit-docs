---
title: "Haute disponibilité Kubernetes K3s avec seulement deux nœuds"
canonical: "https://safekit.eviden.com/fr/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "Haute disponibilité Kubernetes K3s sur deux nœuds avec SafeKit : réplication synchrone et basculement automatique, sans stockage externe ni quorum etcd."
category: "solutions"
lang: "fr"
topics: "Haute disponibilité K3s simple : pourquoi choisir SafeKit plutôt que MetalLB et Longhorn ?, Comment fonctionne le cluster mirror SafeKit avec Kubernetes K3s ?, Limitations de la haute disponibilité SafeKit, Comparaison : SafeKit et la pile K3s standard (MetalLB et Longhorn), Guide vidéo : configurer un cluster HA mirror SafeKit, FAQ : comment SafeKit met-il en œuvre un cluster de haute disponibilité Kubernetes K3s ?"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, safekit-ha-limitations, safekit-k3s-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-k3s-cluster"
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
schemaMentions: [{"name": "K3s", "maker": "Cloud Native Computing Foundation"}, {"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}]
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

### Comment configurer un cluster mirror SafeKit ? {#safekit-mirror-cluster-configure}


![Console web SafeKit : configuration d’un cluster mirror, avec réseaux de heartbeat, IP virtuelle et réplication de répertoires en temps réel](/images/en/safekit-mirror-cluster-config.png "w:763")


La **console web SafeKit** permet de mettre en place la haute disponibilité de vos applications critiques. En quelques étapes, vous configurez un **cluster mirror SafeKit** :

  * **Failover de l’application (onglet Macros) :** les services de l’application à redémarrer automatiquement après une panne.
  * **Réseau(x) de heartbeat :** le ou les chemins réseau que les nœuds utilisent pour se surveiller mutuellement et décider du failover.
  * **IP virtuelle :** l’IP virtuelle (VIP) permet aux clients de se reconnecter de façon transparente après un failover.
  * **Réplication en temps réel :** les répertoires critiques à répliquer, avec une réplication synchrone au niveau octet.
  * **Checkers :** ils surveillent l’application et lancent une reprise automatique si un processus tombe en panne.


Le cluster SafeKit inclut un checker split-brain qui gère l’isolement réseau sans troisième machine témoin ni réseau de heartbeat supplémentaire. En savoir plus sur [le heartbeat, le failover et le quorum dans un cluster](</fr/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>).

### Comment surveiller un cluster mirror SafeKit ? {#safekit-mirror-cluster-monitoring}


![Console web SafeKit : surveillance en temps réel d’un cluster mirror à 2 nœuds dans les états PRIM et SECOND, avec réplication active](/images/en/safekit-mirror-cluster-monitor.png "w:478")


La **console SafeKit** donne une vue unique de votre infrastructure de haute disponibilité. Les administrateurs voient l’**état** du cluster et suivent la synchronisation des données en temps réel.

Pour un cluster mirror à 2 nœuds, la console affiche le rôle de chaque serveur :

  * **PRIM (primaire) :** le nœud actif, qui exécute l’application et détient l’IP virtuelle. Il écrit sur son disque local et réplique en temps réel vers le nœud secondaire.
  * **SECOND (secondaire) :** le nœud de secours, qui reçoit les mises à jour synchrones au niveau octet. Il est prêt à prendre le relais immédiatement si le nœud primaire tombe en panne.
  * **État ALONE :** indique que le cluster fonctionne sur un seul nœud (par exemple pendant une maintenance ou après une panne) : la redondance est temporairement perdue.
  * **Progression de la resynchronisation :** quand un nœud en panne revient, son état est orange pendant la resynchronisation des données en arrière-plan, sans interruption de service.


La console permet aussi de **basculer le rôle primaire en un clic** pour une maintenance planifiée, pendant que les utilisateurs continuent de travailler.


{{%  insert-safekit-usage-fr  %}}
 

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

## Guide vidéo : configurer un cluster HA mirror SafeKit {#videoguide-safekit-mirror-cluster}

### Vidéo SafeKit : clustering au niveau applicatif (8:48) {#demo-mirror-ha-cluster}

Cette vidéo montre la haute disponibilité SafeKit pour Microsoft SQL Server, mais elle donne aussi un bon aperçu de la façon dont SafeKit protège K3s. SafeKit fonctionne de la même manière pour toute base de données ou application critique.

### Points clés de la vidéo {#video-highlights}

  1. 🎬 [2 nœuds avec SQL Server](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=0s>) (0:32)
  2. 🎬 [Configurer le cluster et le module mirror.safe](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=32s>) (3:58)
  3. 🎬 [Démarrer et tester la réplication SQL, la migration et le basculement sur crash](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=270s>) (4:17)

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


### Quelles autres applications et quels autres environnements SafeKit peut-il protéger ? {#beyond-k3s-which-applications-and-environments-can-safekit-protect}

SafeKit est une solution de haute disponibilité polyvalente **pour Windows et Linux**. Il fournit la **réplication synchrone en temps réel** et le basculement automatique pour de nombreuses charges de travail critiques :

  * **Environnements virtuels et physiques :** machines virtuelles Hyper-V ou KVM complètes.
  * **Conteneurs :** environnements Docker et Podman.
  * **Données et services :** répertoires de fichiers, services et bases de données.
  * **Infrastructure cloud :** haute disponibilité pour les applications cloud.


SafeKit fournit aussi des **clusters <span class="notranslate farm-term" translate="no">Farm</span>**, avec **équilibrage de charge réseau et basculement** natifs pour les applications sans état comme les **serveurs web**.

💡 [Voir la liste complète des solutions HA prises en charge.](</fr/solutions/>)


{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}
