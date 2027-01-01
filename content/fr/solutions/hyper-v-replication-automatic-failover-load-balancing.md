---
title: "Cluster de basculement Hyper-V sans disque partagé"
canonical: "https://safekit.eviden.com/fr/solutions/hyper-v-replication-automatic-failover-load-balancing/"
description: "Haute disponibilité Hyper-V avec SafeKit : réplication synchrone et basculement automatique des VM sur 2 serveurs, sans SAN, témoin ni Active Directory."
category: "solutions"
lang: "fr"
topics: "Ce que SafeKit protège dans un déploiement Hyper-V, Fonctionnement du module hyperv.safe, Déroulement d’un basculement Hyper-V, Haute disponibilité native et SafeKit pour Hyper-V, Comparatif des solutions de HA de VM du marché, Quand SafeKit n’est pas le bon choix pour Hyper-V, FAQ sur la haute disponibilité Hyper-V, Pages associées"
hashpart: "safekit-hyperv-ha-cluster, hyperv-safe-module, safekit-hyperv-ha-how-it-works, safekit-hyperv-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, hyperv-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 32 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Haute disponibilité des machines virtuelles avec SafeKit : machines virtuelles répliquées entre deux hôtes hyperviseurs et redémarrées sur le second après une panne"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Hyper-V"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Hyper-V Replica", "maker": "Microsoft"}]
---

# Cluster de basculement Hyper-V sans disque partagé {#hyper-v-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Haute disponibilité Hyper-V sans SAN : SafeKit réplique les machines virtuelles en temps réel entre deux serveurs et les redémarre automatiquement en cas de panne.

</div>

![Haute disponibilité des machines virtuelles avec SafeKit : machines virtuelles répliquées entre deux hôtes hyperviseurs et redémarrées sur le second après une panne](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Cluster de haute disponibilité Hyper-V SafeKit : réplication des VM en temps réel et basculement automatique](/images/fr/safekit-vm-repli-720-720.svg "w:512")

## Ce que SafeKit protège dans un déploiement Hyper-V {#safekit-hyperv-ha-cluster}

Le rôle Hyper-V est installé sur les deux serveurs Windows. SafeKit réplique le répertoire de chaque machine virtuelle (VM). Ce répertoire doit contenir **tous les fichiers de la VM** :

  * la **configuration de la VM** (`.vmcx`, `.vmrs`),
  * les **disques durs virtuels** (`.vhdx`),
  * les **points de contrôle de production** de la VM.

La VM est créée sur un seul serveur. Sur l’autre serveur, vous créez uniquement son répertoire vide. Lors du basculement, SafeKit enregistre la VM dans Hyper-V sur l’autre serveur à partir de la configuration répliquée, puis la démarre.

La réplication est synchrone et au niveau octet, avec les permissions NTFS des fichiers. Une écriture dans le disque virtuel n’est acquittée que lorsqu’elle est présente sur les deux serveurs. Aucune donnée écrite par la VM n’est donc perdue (RPO = 0).

La VM conserve sa propre adresse IP. Après un basculement, elle redémarre sur l’autre serveur avec la même adresse IP : vous ne configurez pas d’adresse IP virtuelle. Les deux serveurs doivent être sur le même LAN ou VLAN, avec les mêmes noms de commutateurs virtuels.

Chaque VM s’exécute dans son propre module SafeKit (jusqu’à 32 VM). Vous choisissez le serveur principal de chaque VM : les deux serveurs peuvent donc exécuter des VM (actif-actif).

<a class="btn-quick-install" href="/fr/quick-install/safekit-quick-installation-guide-with-hyper-v/">⚡ Guide d’installation rapide : Hyper-V (hyperv.safe) ></a>

## Fonctionnement du module hyperv.safe {#hyperv-safe-module}

Le module **hyperv.safe** est une configuration SafeKit prête à l’emploi pour Hyper-V sous Windows. Vous renseignez quelques valeurs dans la console web SafeKit :

| Paramètre | Valeur dans hyperv.safe |
|---|---|
| `VM_PATH` | La racine des répertoires répliqués, par exemple `D:\Repli-Hyper-V`. |
| `VM_NAME` | Le nom Hyper-V de la VM, par exemple `VM1`. SafeKit réplique le répertoire `VM_PATH\VM_NAME`. |
| `NORMAL_STOP` et `FORCE_STOP` | `stop` par défaut : le système d’exploitation invité s’arrête. `save` enregistre l’état de la VM et `off` la met hors tension. |
| Démarrage | `start_prim` démarre le service de gestion Hyper-V, enregistre la VM si elle n’est pas encore connue sur ce serveur, puis la démarre. Si un démarrage normal échoue, il supprime l’état enregistré et démarre à nouveau la VM. |
| Démarrage au boot | SafeKit règle l’**Automatic Start Action** de la VM sur **Nothing** : c’est SafeKit qui démarre la VM, et non l’hôte Hyper-V. |
| Checker de VM | Un checker personnalisé (`vmcheck.ps1`) utilise le **Hyper-V Heartbeat Service** de la VM. Si la VM ne répond plus (bloquée, plantée ou arrêtée), SafeKit la redémarre sur le même serveur. Après 3 redémarrages en 24 heures, la VM bascule sur l’autre serveur. Avec l’action `stopstart`, elle bascule immédiatement. Le checker attend 50 secondes le démarrage de la VM (`-InitialGrace 10`, par pas de 5 secondes). |
| VM existante | Si les fichiers d’une VM sont répartis dans plusieurs répertoires, exportez la VM dans un seul répertoire puis importez-la à nouveau. Le script `preparevm.ps1` du module le fait pour vous. |

Le répertoire répliqué doit se trouver sur un volume **NTFS** : ReFS n’est pas pris en charge. Utilisez uniquement des **points de contrôle de production** : les points de contrôle standard ne sont pas pris en charge.

Les scripts du module sont génériques pour toute VM Hyper-V. Vous n’avez pas besoin d’écrire de scripts. Si vous avez besoin d’une séquence spécifique, vous pouvez les personnaliser depuis la console web.

### Protéger les applications qui s’exécutent dans la VM {#hyperv-applications-in-the-vm}

Avec la haute disponibilité au niveau VM, SafeKit redémarre toute la VM : le système d’exploitation, les applications et leurs données. Vous n’avez pas besoin de connaître les applications.

Le checker de VM détecte que la VM est arrêtée, plantée ou bloquée. Il ne voit pas une application qui tombe en panne dans une VM en cours d’exécution. Pour la détecter :

  * **Checker TCP :** ajoutez un checker TCP sur l’adresse IP de la VM et le port de l’application.
  * **Checker personnalisé :** ajoutez un script qui teste l’application, par exemple avec une requête SQL ou une requête HTTP.

Quand un checker détecte une panne, SafeKit redémarre la VM sur le même serveur ou la bascule sur l’autre serveur.

## Déroulement d’un basculement Hyper-V {#safekit-hyperv-ha-how-it-works}

  1. **Fonctionnement normal :** la VM s’exécute sur le serveur principal. SafeKit réplique en temps réel chaque écriture dans les fichiers de la VM vers le serveur secondaire.
  2. **Panne :** si le serveur principal s’arrête, le serveur secondaire le détecte (30 secondes par défaut). Si la VM ne répond plus au heartbeat Hyper-V, SafeKit la redémarre d’abord sur le même serveur.
  3. **Basculement :** le serveur secondaire enregistre la VM dans Hyper-V, si nécessaire, et la démarre à partir de sa copie à jour des fichiers de la VM.
  4. **Reprise :** le système d’exploitation invité démarre comme après une coupure de courant. Les systèmes de fichiers et les bases de données de la VM effectuent leur récupération après panne normale. Comme chaque écriture a été répliquée de façon synchrone, aucune donnée validée n’est perdue.
  5. **Failback :** quand le premier serveur revient, SafeKit resynchronise en arrière-plan uniquement les données modifiées. La VM continue de fonctionner pendant ce temps.

Le temps de basculement est égal au temps de détection plus le temps de démarrage de la VM.

Depuis la console web, vous pouvez aussi déplacer une VM sur l’autre serveur pour une maintenance planifiée. SafeKit arrête proprement la VM et la démarre sur l’autre serveur. Ce n’est pas une migration dynamique : la VM redémarre.

## Haute disponibilité native et SafeKit pour Hyper-V {#safekit-hyperv-ha-comparison}

Windows Server dispose d’options natives de haute disponibilité pour Hyper-V. Elles sont le bon choix pour les grands clusters, avec de nombreux hôtes et la migration dynamique. **SafeKit** est plus simple quand vous voulez un cluster Hyper-V à 2 serveurs sans stockage partagé, sans témoin de quorum et sans Active Directory.

Solution | Basculement automatique | Infrastructure minimale | Remarques  
---|---|---|---  
Hyper-V + Windows Server Failover Clustering sur un SAN | Oui | 2 serveurs + stockage partagé + témoin de quorum | Active Directory généralement requis (clusters de groupe de travail pris en charge pour Hyper-V depuis Windows Server 2025)  
Hyper-V + Storage Spaces Direct | Oui | 2 serveurs + témoin de quorum | Édition Datacenter de Windows Server  
Hyper-V Replica | Non : basculement manuel | 2 serveurs | Réplication asynchrone, toutes les 30 secondes, 5 ou 15 minutes : les données récentes peuvent être perdues  
SafeKit | Oui | 2 serveurs | Réplication synchrone de fichiers et basculement des VM dans un seul produit ; pas de témoin, pas d’Active Directory ; Hyper-V sur Windows Server ou Windows 11

{{%  insert-safekit-comparison-vm-ha-fr  %}}

## Quand SafeKit n’est pas le bon choix pour Hyper-V {#safekit-ha-limitations}

  * **Vous avez besoin de plus de deux hôtes ou de la migration dynamique entre de nombreux hôtes :** utilisez Windows Server Failover Clustering avec un stockage partagé ou Storage Spaces Direct.
  * **L’application ne tolère pas un redémarrage de la VM :** un basculement SafeKit redémarre la VM. Pour un basculement plus court, protégez l’application elle-même avec un module applicatif, par exemple le module [SQL Server](/fr/solutions/sql-server-high-availability-synchronous-replication-failover/).
  * **Les fichiers de la VM sont sur ReFS ou utilisent des points de contrôle standard :** déplacez-les sur un volume NTFS et utilisez des points de contrôle de production.
  * **Les deux sites sont très éloignés :** la réplication synchrone nécessite une faible latence, en général un temps aller-retour inférieur à 5 ms. En cas de latence élevée, utilisez une réplication asynchrone, comme Hyper-V Replica.
  * **Les VM sont très volumineuses :** après une panne, la resynchronisation prend environ 3 heures par To sur un réseau à 1 Gb/s et environ 1 heure par To à 10 Gb/s.

Consultez toutes les limitations dans le [guide d’installation rapide de Hyper-V](/fr/quick-install/safekit-quick-installation-guide-with-hyper-v/#safekit-ha-limitations).

## FAQ sur la haute disponibilité Hyper-V {#hyperv-ha-faq}

### Ai-je besoin d’Active Directory, d’un SAN ou d’un témoin de quorum ? {#hyperv-no-ad-san-witness}

Non. SafeKit n’utilise pas Windows Server Failover Clustering. Les deux serveurs peuvent être dans un groupe de travail, avec uniquement des disques locaux. Un checker split-brain remplace le témoin de quorum.

### Les deux serveurs peuvent-ils exécuter des VM en même temps ? {#hyperv-active-active}

Oui. Déployez un module hyperv.safe pour chaque VM et choisissez son serveur principal. Par exemple, la VM 1 s’exécute sur le serveur 1 et la VM 2 sur le serveur 2. Chaque VM est répliquée sur l’autre serveur et bascule indépendamment.

### La VM conserve-t-elle son adresse IP après un basculement ? {#hyperv-ip-address}

Oui. La VM redémarre sur l’autre serveur avec la même adresse IP. Les deux serveurs doivent être sur le même LAN ou VLAN, et les commutateurs virtuels utilisés par la VM doivent avoir les mêmes noms sur les deux serveurs.

### Que surveille le checker de VM ? {#hyperv-heartbeat-checker}

Il utilise le Hyper-V Heartbeat Service, un service d’intégration qui s’exécute dans la VM. Si la VM ne répond pas au heartbeat, SafeKit la redémarre. Pour une maintenance, suspendez le checker avant d’arrêter la VM ou de restaurer un point de contrôle.

### Quels systèmes d’exploitation invités sont pris en charge ? {#hyperv-guest-os}

SafeKit ne dépend pas du système d’exploitation invité. Il réplique les fichiers de la VM et démarre la VM avec Hyper-V : les VM Windows et Linux sont donc protégées de la même manière. Le checker de VM utilise le Hyper-V Heartbeat Service : laissez les services d’intégration Hyper-V activés dans la VM. Ils sont intégrés à Windows et aux noyaux Linux récents.

### Puis-je protéger l’application qui s’exécute dans la VM ? {#hyperv-application-protection}

Oui. Consultez [Protéger les applications qui s’exécutent dans la VM](#hyperv-applications-in-the-vm).

## Pages associées {#related-pages}

  * [Guide d’installation rapide : Hyper-V (hyperv.safe)](/fr/quick-install/safekit-quick-installation-guide-with-hyper-v/)
  * [Haute disponibilité KVM](/fr/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Architecture du cluster mirror : réplication en temps réel et basculement](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Haute disponibilité au niveau VM ou au niveau applicatif : laquelle choisir ?](/fr/best-practises/vm-ha-vs-application-ha/)
  * [Haute disponibilité SQL Server](/fr/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité Oracle](/fr/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité PostgreSQL](/fr/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Toutes les solutions de haute disponibilité SafeKit](/fr/solutions/)

Microsoft, Windows Server et Hyper-V sont des marques du groupe Microsoft.

{{%  insert-safekit-4-buttons-fr  %}}