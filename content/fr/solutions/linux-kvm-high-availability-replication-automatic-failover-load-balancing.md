---
title: "Cluster de basculement Linux KVM sans disque partagé"
canonical: "https://safekit.eviden.com/fr/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "Haute disponibilité KVM avec SafeKit : réplication synchrone et basculement automatique des VM Linux KVM sur 2 serveurs, sans SAN, Ceph ni DRBD."
category: "solutions"
lang: "fr"
topics: "Ce que SafeKit protège dans un déploiement KVM, Fonctionnement du module kvm.safe, Déroulement d’un basculement KVM, Haute disponibilité native et SafeKit pour KVM, Comparatif des solutions de HA de VM du marché, Quand SafeKit n’est pas le bon choix pour KVM, FAQ sur la haute disponibilité KVM, Pages associées"
hashpart: "safekit-kvm-ha-cluster, kvm-safe-module, safekit-kvm-ha-how-it-works, safekit-kvm-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, kvm-ha-faq, related-pages"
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
schemaApplications: ["KVM"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Proxmox VE HA", "maker": "Proxmox Server Solutions"}, {"name": "Ceph", "maker": "Ceph Foundation"}]
---

# Cluster de basculement Linux KVM sans disque partagé {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Haute disponibilité KVM sans SAN : SafeKit réplique les machines virtuelles Linux en temps réel entre deux serveurs et les redémarre automatiquement en cas de panne.

</div>

![Haute disponibilité des machines virtuelles avec SafeKit : machines virtuelles répliquées entre deux hôtes hyperviseurs et redémarrées sur le second après une panne](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Cluster de haute disponibilité KVM SafeKit : réplication des VM en temps réel et basculement automatique](/images/fr/safekit-kvm-repli-720-720.svg "w:512")

## Ce que SafeKit protège dans un déploiement KVM {#safekit-kvm-ha-cluster}

KVM et libvirt sont installés sur les deux serveurs Linux. SafeKit réplique le répertoire de chaque machine virtuelle (VM), qui contient :

  * les **disques virtuels** de la VM (fichiers image `.qcow2` ou raw),
  * en option, les **métadonnées des snapshots** libvirt de la VM (`/var/lib/libvirt/qemu/snapshot/<VM>`).

La définition de la VM (le fichier XML libvirt) n’est pas répliquée. Vous définissez la VM sur les deux serveurs avec `virsh define`, à partir du même fichier XML. Quand vous modifiez la configuration de la VM sur un serveur, appliquez-la aussi sur l’autre serveur.

La réplication est synchrone et au niveau octet. Une écriture dans le disque virtuel n’est acquittée que lorsqu’elle est présente sur les deux serveurs. Aucune donnée écrite par la VM n’est donc perdue (RPO = 0).

La VM conserve sa propre adresse IP. Après un basculement, elle redémarre sur l’autre serveur avec la même adresse IP : vous ne configurez pas d’adresse IP virtuelle. Les deux serveurs doivent être sur le même LAN ou VLAN.

Chaque VM s’exécute dans son propre module SafeKit (jusqu’à 32 VM). Vous choisissez le serveur principal de chaque VM : les deux serveurs peuvent donc exécuter des VM (actif-actif).

<a class="btn-quick-install" href="/fr/quick-install/safekit-quick-installation-guide-with-kvm/">⚡ Guide d’installation rapide : KVM (kvm.safe) ></a>

## Fonctionnement du module kvm.safe {#kvm-safe-module}

Le module **kvm.safe** est une configuration SafeKit prête à l’emploi pour KVM sous Linux. Vous renseignez deux valeurs dans la console web SafeKit, `VM_PATH` et `VM_NAME` :

| Paramètre | Valeur dans kvm.safe |
|---|---|
| `VM_PATH` | `/var/lib/libvirt/images` par défaut : la racine des répertoires répliqués. |
| `VM_NAME` | `vm1` par défaut : le nom libvirt de la VM. SafeKit réplique le répertoire `VM_PATH/VM_NAME`. |
| Démarrage | `start_prim` exécute `virsh start` et vérifie que la VM atteint l’état `running`. Sinon, SafeKit journalise l’erreur et arrête le module. |
| Arrêt | `stop_prim` exécute `virsh shutdown` : le système d’exploitation invité s’arrête proprement. Un arrêt forcé exécute `virsh destroy --graceful`. |
| Checker de VM | Un checker personnalisé (`vmcheck`) lit l’état de la VM avec `virsh domstate` toutes les 5 secondes. Si la VM n’est pas en cours d’exécution, SafeKit la redémarre sur le même serveur. Après 3 redémarrages en 24 heures, la VM bascule sur l’autre serveur. Avec l’action `stopstart`, elle bascule immédiatement. |
| Démarrage au boot | Désactivez le démarrage automatique libvirt de la VM sur les deux serveurs (`virsh autostart <VM> --disable`) : c’est SafeKit qui démarre la VM. |
| Snapshots | Pour répliquer les snapshots libvirt de la VM, activez le second répertoire répliqué du module (`/var/lib/libvirt/qemu/snapshot/VM_NAME`). |

Avant de configurer le module, placez chaque VM dans son propre répertoire : par exemple, déplacez `vm1.qcow2` dans `/var/lib/libvirt/images/vm1/` et modifiez le chemin du disque avec `virsh edit`. Réglez le cache du disque sur `none` (`cache='none'`) pour garantir l’intégrité des données après un crash.

Les scripts `start_prim` et `stop_prim` sont génériques pour toute VM KVM. Vous n’avez pas besoin d’écrire de scripts. Si vous avez besoin d’une séquence spécifique, vous pouvez les personnaliser depuis la console web.

### Protéger les applications qui s’exécutent dans la VM {#kvm-applications-in-the-vm}

Avec la haute disponibilité au niveau VM, SafeKit redémarre toute la VM : le système d’exploitation, les applications et leurs données. Vous n’avez pas besoin de connaître les applications.

Le checker de VM détecte que la VM est arrêtée ou qu’elle a planté. Il ne voit pas une application qui tombe en panne dans une VM en cours d’exécution. Pour la détecter :

  * **Checker TCP :** ajoutez un checker TCP sur l’adresse IP de la VM et le port de l’application.
  * **Checker personnalisé :** ajoutez un script qui teste l’application, par exemple avec une requête SQL ou une requête HTTP.

Quand un checker détecte une panne, SafeKit redémarre la VM sur le même serveur ou la bascule sur l’autre serveur.

## Déroulement d’un basculement KVM {#safekit-kvm-ha-how-it-works}

  1. **Fonctionnement normal :** la VM s’exécute sur le serveur principal. SafeKit réplique en temps réel chaque écriture dans ses disques virtuels vers le serveur secondaire.
  2. **Panne :** si le serveur principal s’arrête, le serveur secondaire le détecte (30 secondes par défaut). Si la VM s’arrête ou plante, SafeKit la redémarre d’abord sur le même serveur.
  3. **Basculement :** le serveur secondaire démarre la VM avec `virsh start`, à partir de sa copie à jour des disques virtuels.
  4. **Reprise :** le système d’exploitation invité démarre comme après une coupure de courant. Les systèmes de fichiers et les bases de données de la VM effectuent leur récupération après panne normale. Comme chaque écriture a été répliquée de façon synchrone, aucune donnée validée n’est perdue.
  5. **Failback :** quand le premier serveur revient, SafeKit resynchronise en arrière-plan uniquement les données modifiées. La VM continue de fonctionner pendant ce temps.

Le temps de basculement est égal au temps de détection plus le temps de démarrage de la VM.

Depuis la console web, vous pouvez aussi déplacer une VM sur l’autre serveur pour une maintenance planifiée. SafeKit arrête proprement la VM et la démarre sur l’autre serveur. Ce n’est pas une migration à chaud : la VM redémarre.

## Haute disponibilité native et SafeKit pour KVM {#safekit-kvm-ha-comparison}

Linux dispose de plusieurs piles de haute disponibilité pour KVM. Elles sont le bon choix pour les grands clusters, avec de nombreux hôtes et la migration à chaud. **SafeKit** est plus simple quand vous voulez un cluster KVM à 2 serveurs sans stockage partagé, sans stockage distribué et sans dispositif de quorum.

Solution | Basculement automatique | Infrastructure minimale | Remarques  
---|---|---|---  
Pacemaker + DRBD | Oui | 2 serveurs + fencing (STONITH), souvent un dispositif de quorum | Plusieurs composants à configurer : Corosync, Pacemaker, DRBD, ressource libvirt  
Proxmox VE HA + Ceph | Oui | 3 serveurs | Stockage distribué (Ceph)  
Proxmox VE HA + réplication ZFS | Oui | 3 serveurs (ou 2 + un QDevice externe) | Réplication asynchrone, toutes les minutes ou moins souvent : les données écrites depuis la dernière réplication peuvent être perdues  
SafeKit | Oui | 2 serveurs | Réplication synchrone de fichiers et basculement des VM dans un seul produit ; pas de dispositif de quorum

{{%  insert-safekit-comparison-vm-ha-fr  %}}

## Quand SafeKit n’est pas le bon choix pour KVM {#safekit-ha-limitations}

  * **Vous avez besoin de plus de deux hôtes ou de la migration à chaud entre de nombreux hôtes :** utilisez un cluster KVM avec stockage partagé ou distribué, comme Proxmox VE avec Ceph.
  * **L’application ne tolère pas un redémarrage de la VM :** un basculement SafeKit redémarre la VM. Pour un basculement plus court, protégez l’application elle-même avec un module applicatif, par exemple le module [PostgreSQL](/fr/solutions/postgresql-high-availability-synchronous-replication-failover/) ou [MySQL](/fr/solutions/mysql-high-availability-synchronous-replication-failover/).
  * **Les disques virtuels ne sont pas des fichiers :** SafeKit réplique des répertoires de fichiers. Les disques de VM stockés sur des volumes logiques LVM, sur Ceph RBD ou sur des LUN iSCSI doivent d’abord être convertis en fichiers image.
  * **Les deux sites sont très éloignés :** la réplication synchrone nécessite une faible latence, en général un temps aller-retour inférieur à 5 ms. En cas de latence élevée, utilisez une réplication asynchrone.
  * **Les VM sont très volumineuses :** après une panne, la resynchronisation prend environ 3 heures par To sur un réseau à 1 Gb/s et environ 1 heure par To à 10 Gb/s.

Consultez toutes les limitations dans le [guide d’installation rapide de KVM](/fr/quick-install/safekit-quick-installation-guide-with-kvm/#safekit-ha-limitations).

## FAQ sur la haute disponibilité KVM {#kvm-ha-faq}

### Ai-je besoin d’un stockage partagé, de Ceph ou de DRBD ? {#kvm-no-shared-storage}

Non. SafeKit réplique les fichiers de la VM entre les disques locaux des deux serveurs. Il n’y a ni SAN, ni stockage distribué, ni couche de réplication séparée à gérer.

### Les deux serveurs peuvent-ils exécuter des VM en même temps ? {#kvm-active-active}

Oui. Déployez un module kvm.safe pour chaque VM et choisissez son serveur principal. Par exemple, la VM 1 s’exécute sur le serveur 1 et la VM 2 sur le serveur 2. Chaque VM est répliquée sur l’autre serveur et bascule indépendamment.

### La VM conserve-t-elle son adresse IP après un basculement ? {#kvm-ip-address}

Oui. La VM redémarre sur l’autre serveur avec la même adresse IP. Les deux serveurs doivent être sur le même LAN ou VLAN.

### Quels systèmes d’exploitation invités sont pris en charge ? {#kvm-guest-os}

SafeKit ne dépend pas du système d’exploitation invité. Il réplique les disques virtuels et démarre la VM avec libvirt : les VM Linux et Windows sont donc protégées de la même manière.

### Puis-je protéger l’application qui s’exécute dans la VM ? {#kvm-application-protection}

Oui. Consultez [Protéger les applications qui s’exécutent dans la VM](#kvm-applications-in-the-vm).

## Pages associées {#related-pages}

  * [Guide d’installation rapide : KVM (kvm.safe)](/fr/quick-install/safekit-quick-installation-guide-with-kvm/)
  * [Haute disponibilité Hyper-V](/fr/solutions/hyper-v-replication-automatic-failover-load-balancing/)
  * [Architecture du cluster mirror : réplication en temps réel et basculement](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Haute disponibilité au niveau VM ou au niveau applicatif : laquelle choisir ?](/fr/best-practises/vm-ha-vs-application-ha/)
  * [Haute disponibilité SQL Server](/fr/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité Oracle](/fr/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité PostgreSQL](/fr/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Toutes les solutions de haute disponibilité SafeKit](/fr/solutions/)

{{%  insert-safekit-4-buttons-fr  %}}