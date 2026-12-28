---
title: "SafeKit vs. Stratus : cluster HA ou serveur tolérant aux pannes ?"
canonical: "https://safekit.eviden.com/fr/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "SafeKit vs. Stratus ftServer, everRun et ztC : cluster HA ou tolérance aux pannes ? Comparez RTO, les pannes logicielles, les mises à niveau, les sites et les coûts."
category: "best-practises"
lang: "fr"
topics: "Réponse rapide : SafeKit ou Stratus, Table des matières, Quelle est la différence entre la haute disponibilité et la tolérance aux pannes ?, La gamme de produits tolérants aux pannes Stratus, Avantages et inconvénients : SafeKit / Stratus et VMware FT, Quand choisir Stratus et quand choisir SafeKit, FAQ : SafeKit vs. Stratus et tolérance aux pannes, Sources"
hashpart: "quick-answer-safekit-vs-stratus, table-of-contents, what-is-the-difference-between-high-availability-and-fault-tolerance, stratus-product-line, pros-and-cons-of-high-availability-and-fault-tolerance, when-to-choose-stratus-or-safekit, faq-safekit-vs-stratus, sources"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "High availability cluster with failover between two servers versus a fault tolerant system running in lockstep"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "SafeKit est-il une alternative à Stratus everRun ?", "answer": "**Oui, pour les applications qui peuvent redémarrer.** Les deux s’exécutent sur deux serveurs standard. everRun protège des machines virtuelles entières sur son propre hôte basé sur KVM, avec un niveau de haute disponibilité (HA) et un niveau de tolérance aux pannes (FT). SafeKit s’exécute sur vos serveurs Windows ou Linux existants, vos machines virtuelles ou vos instances cloud et protège soit l’application, soit la machine virtuelle, avec une réplication en temps réel et un basculement automatique en environ une minute."}, {"question": "La tolérance aux pannes protège-t-elle contre les défaillances logicielles ?", "answer": "**Pas contre les pannes à l’intérieur du système protégé.** Un serveur ou une machine virtuelle tolérante aux pannes exécute le système d’exploitation et l’application sous la forme d’une image unique. Il masque les pannes matérielles, mais une panne ou un blocage de l’application ou du système d’exploitation invité se produit dans cette image unique. SafeKit détecte les pannes d’application avec des vérificateurs et redémarre l’application, localement ou sur l’autre serveur, dans un système d’exploitation distinct."}, {"question": "Quel est le temps de récupération de SafeKit par rapport à Stratus ?", "answer": "En cas de panne matérielle, un système tolérant aux pannes a un temps de récupération (RTO) de zéro : l’application continue de fonctionner. SafeKit redémarre l’application sur l’autre serveur en environ une minute. Les deux ne perdent aucune donnée validée (RPO = 0) : SafeKit utilise la réplication synchrone."}, {"question": "Stratus ou SafeKit peuvent-ils fonctionner sur deux sites ?", "answer": "**Oui, les deux, à des distances métropolitaines.** Stratus documente everRun SplitSite avec un service de quorum obligatoire et une latence aller-retour maximale de 10 ms pour les machines virtuelles HA et de 2 ms pour les machines virtuelles FT. SafeKit exécute ses deux nœuds dans deux salles informatiques ou deux sites sur un LAN à faible latence ou VLAN étendu. Stratus ftServer et ztC Endurance sont des systèmes uniques situés à un seul endroit."}, {"question": "SafeKit nécessite-t-il du matériel spécifique ?", "answer": "**Non.** SafeKit est un logiciel installé sur des serveurs physiques standard, des machines virtuelles ou des instances cloud exécutant Windows ou Linux, sans stockage partagé ni hyperviseur dédié."}]
translation: "translate_md 2026-12-28.9 | glossary 2026-12-28.2 | Translation LLM | 60 expressions"
---

# SafeKit vs. Stratus : cluster HA ou serveur tolérant aux pannes ? {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

SafeKit vs. Stratus ftServer, everRun et ztC : cluster HA ou tolérance aux pannes ? Comparez RTO, les pannes logicielles, les mises à niveau, les sites et les coûts.

</div>

![cluster de haute disponibilité avec basculement entre deux serveurs par rapport à un système tolérant aux pannes fonctionnant en mode synchrone](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

## Réponse rapide : SafeKit ou Stratus {#quick-answer-safekit-vs-stratus}

**Stratus** vend des plateformes tolérantes aux pannes (ztC Endurance, ftServer, ztC Edge) et des logiciels de tolérance aux pannes (everRun). Ils maintiennent un serveur ou une machine virtuelle en fonctionnement en cas de pannes matérielles **sans redémarrage (RTO = 0)**.

**SafeKit** est un logiciel de haute disponibilité pour Windows et Linux. Il réplique les données de manière synchrone entre deux serveurs standard et **redémarre l’application sur l’autre serveur en environ une minute**, sans perte de données (RPO = 0).

Choisissez un système tolérant aux pannes lorsqu’aucune interruption n’est acceptable et que le risque principal est lié au matériel. Choisissez SafeKit lorsque vous avez également besoin d’une protection contre **les défaillances d’applications et de systèmes d’exploitation**, **les mises à niveau serveur par serveur**, **deux salles informatiques ou sites**, et **du matériel standard, des machines virtuelles ou le cloud**.

{{%  insert-safekit-4-buttons-fr  %}}

## Table des matières {#table-of-contents}

  * [Quelle est la différence entre la haute disponibilité et la tolérance aux pannes ?](#what-is-the-difference-between-high-availability-and-fault-tolerance)
  * [La gamme de produits tolérants aux pannes Stratus](#stratus-product-line)
  * [Avantages et inconvénients : SafeKit, Stratus et VMware FT](#pros-and-cons-of-high-availability-and-fault-tolerance)
  * [Quand choisir Stratus et quand choisir SafeKit](#when-to-choose-stratus-or-safekit)
  * [FAQ : SafeKit vs. Stratus et tolérance aux pannes](#faq-safekit-vs-stratus)
  * [Sources](#sources)
  * [🔍 Explorez SafeKit](#hub)

## Quelle est la différence entre la haute disponibilité et la tolérance aux pannes ? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

![cluster de haute disponibilité SafeKit comparé à un système tolérant aux pannes : redémarrage de l’application versus basculement matériel ininterrompu](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

### Qu’est-ce que la haute disponibilité ? {#what-is-high-availability}

Un **cluster de haute disponibilité (HA)** utilise deux serveurs. Lorsqu’une défaillance matérielle ou logicielle se produit, l’application critique est **redémarrée** sur l’autre serveur. La courte interruption correspond au temps nécessaire pour détecter la défaillance et redémarrer l’application.

Il existe deux types de clusters HA :

  * **Les clusters matériels** reposent sur des disques partagés, ce qui crée des dépendances entre les serveurs et la baie de disques partagée.
  * **Les clusters logiciels** tels que SafeKit s’appuient sur **la réplication de données en temps réel** et sont indépendants du matériel : ils fonctionnent sur des serveurs physiques, des machines virtuelles ou dans le cloud.

### Qu’est-ce que la tolérance aux pannes ? {#what-is-fault-tolerance}

Un **système tolérant aux pannes (FT)** duplique le matériel ou la machine virtuelle et maintient les deux copies synchronisées. Lorsqu’un composant tombe en panne, la copie redondante continue **sans redémarrer** le système d’exploitation ou l’application.

La tolérance aux pannes est mise en œuvre de trois manières :

  * **Matériel tolérant les pannes** : composants redondants présentés comme un serveur unique (Stratus ztC Endurance, Stratus ftServer).
  * **Logiciel de tolérance aux pannes sur deux serveurs** : une couche de virtualisation dédiée maintient une machine virtuelle synchronisée sur deux machines physiques (niveau Stratus everRun FT).
  * **Fonctionnalité de l’hyperviseur** : une copie secondaire d’une machine virtuelle suit la machine virtuelle principale sur un autre hôte (tolérance aux pannes VMware vSphere).

Dans les trois cas, le système d’exploitation et l’application s’exécutent en tant **qu’image unique**. La tolérance aux pannes masque les défaillances matérielles, mais une panne ou un blocage de l’application ou du système d’exploitation invité se produit dans cette image unique et n’est pas masqué.

## La gamme de produits tolérants aux pannes Stratus {#stratus-product-line}

Les produits Stratus sont désormais vendus par Penguin Solutions. La gamme actuelle, telle que décrite par le fournisseur :

Produit | Type | Caractéristiques principales (documentation du fournisseur)  
---|---|---  
**Stratus ztC Endurance** | Matériel tolérant aux pannes | Quatre paires de modules redondants et remplaçables à chaud (calcul, stockage, E/S, alimentation) fonctionnant comme un système unique. Prend en charge Windows Server (avec Hyper-V en option), Red Hat Enterprise Linux, Oracle Linux et VMware vSphere. Annoncé avec une disponibilité de 99,99999 %, sous réserve de pièces autorisées, d’un contrat de support actif et des mises à jour recommandées.  
**Stratus ftServer** | Matériel tolérant aux pannes | Tolérance aux pannes matérielles sans point de défaillance unique, avec une disponibilité annoncée de plus de 99,999 %.  
**Stratus everRun** | Logiciel sur deux serveurs standard | Protège les machines virtuelles sur un hôte basé sur KVM installé sur deux machines physiques. Deux niveaux par machine virtuelle : **HA** (certaines pannes nécessitent un redémarrage automatique de la machine virtuelle, pour les applications qui tolèrent des interruptions de quelques minutes) et **FT** (aucun temps d’arrêt en cas de panne matérielle). Option SplitSite pour deux sites.  
**Stratus ztC Edge** | Plateforme Edge | Plateforme d’informatique en périphérie robuste avec virtualisation intégrée et protection automatisée pour les sites OT.  
  
Le produit le plus proche de SafeKit est **everRun** : les deux utilisent deux serveurs standard. La différence réside dans le niveau de protection : everRun protège **les machines virtuelles** sur son propre hôte de virtualisation, tandis que SafeKit protège une **application ou une machine virtuelle** sur vos serveurs, machines virtuelles ou instances cloud Windows ou Linux existants.

## Avantages et inconvénients : SafeKit, Stratus et VMware FT {#pros-and-cons-of-high-availability-and-fault-tolerance}

**Comparaison de SafeKit, des produits tolérants aux pannes Stratus et de la tolérance aux pannes de VMware vSphere**

Critères | SafeKit (logiciel de cluster HA) | Stratus ztC Endurance/ftServer | Stratus everRun | VMware vSphere FT  
---|---|---|---|---  
Matériel | N’importe quel serveur physique, machine virtuelle ou instance cloud standard | Matériel tolérant aux pannes Stratus | Deux serveurs x86 standard avec l’hôte everRun | Hôtes ESXi avec des processeurs compatibles vMotion et un réseau de journalisation de 10 Gbit  
Systèmes d’exploitation | Windows et Linux | Windows Server, RHEL, Oracle Linux, VMware vSphere | Machines virtuelles invitées sur l’hôte everRun basé sur KVM | Machines virtuelles invitées sur vSphere  
Ce qui est protégé | L’application (ou une machine virtuelle entière avec Hyper-V ou KVM) | L’ensemble du serveur | Machines virtuelles entières | Machines virtuelles entières  
Défaillance matérielle | L’application a redémarré sur l’autre serveur | Aucune interruption | Niveau FT : aucune interruption. Niveau HA : certains défauts nécessitent un redémarrage de la VM | Aucune interruption  
Défaillance de l’application ou du système d’exploitation | Détecté par les vérificateurs ; l’application a redémarré localement ou sur l’autre serveur, dans un système d’exploitation distinct | Couvre les pannes matérielles ; une panne d’application ou de système d’exploitation se produit dans l’image système unique et nécessite un redémarrage | Le niveau FT couvre les pannes matérielles ; une panne d’application ou de système d’exploitation invité se produit dans l’image de machine virtuelle unique et nécessite un redémarrage | Couvre les pannes de l’hôte ; un plant d’application ou de système d’exploitation invité se produit dans l’image de machine virtuelle unique et nécessite un redémarrage  
Délai de reprise (RTO) | Environ 1 minute | 0 en cas de défaillance matérielle | 0 (FT) ou un redémarrage de la VM (HA) | 0 en cas de défaillance de l’hôte  
Perte de données (RPO) | 0 (réplication synchrone) | 0 | 0 | 0  
Mises à niveau du système d’exploitation et des applications | Serveur par serveur, les versions N et N+1 peuvent coexister | Image unique : une mise à jour qui nécessite un redémarrage interrompt l’application | Image de machine virtuelle unique | Image de machine virtuelle unique  
Deux chambres ou deux sites | Oui, sur un LAN à faible latence ou VLAN étendu | Châssis unique : composants redondants dans un seul système et à un seul emplacement | Oui avec SplitSite : quorum requis, RTT ≤ 10 ms (VM HA), RTT ≤ 2 ms (VM FT) | Option de tolérance aux pannes de Metro Cluster dans vSphere 8 (voir la documentation du fournisseur)  
Limites de taille | Quelques To et moins d’un million de fichiers répliqués par module mirror ; jusqu’à 32 modules mirror par cluster | Modèle par plateforme | Par système everRun | Jusqu’à 2 vCPU par machine virtuelle FT (vSphere Standard/Enterprise), jusqu’à 8 (Enterprise Plus, VVF)  
Modèle de coûts | Licence logicielle perpétuelle par serveur, sur les serveurs que vous possédez déjà | Matériel dédié et contrat de support | Licence logicielle et assistance sur deux serveurs | Inclus dans les éditions vSphere ; nécessite une licence vSphere  
  
**En résumé**, les systèmes tolérants aux pannes n’entraînent **aucune interruption en cas de défaillance matérielle**. SafeKit permet **un redémarrage en une minute**, mais couvre également **les défaillances logicielles**, **les mises à niveau progressives** et **deux sites**, sur **des serveurs standard** **sans stockage partagé**.

## Quand choisir Stratus et quand choisir SafeKit {#when-to-choose-stratus-or-safekit}

### Quand un système tolérant aux pannes est le meilleur choix {#when-to-choose-fault-tolerance}

  * **Aucune interruption n’est acceptable**, pas même une minute : par exemple, un processus qui perd son état ou ses connexions lors du redémarrage.
  * L’application **ne peut pas redémarrer correctement** ou ne peut pas être configurée pour un redémarrage automatique.
  * Vous voulez **une seule boîte** sur un site distant ou industriel, avec des pièces remplaçables à chaud et entretenues par du personnel local.
  * **La défaillance matérielle** est le principal risque et le logiciel est stable.

### Quand SafeKit est le meilleur choix {#when-to-choose-safekit}

  * L’application **redémarre dans quelques secondes ou quelques minutes** et un RTO d’environ une minute est acceptable.
  * Vous avez besoin d’une protection contre **les pannes d’applications et de systèmes d’exploitation**, les causes les plus fréquentes d’interruption de service.
  * Vous souhaitez **appliquer les correctifs et mettre à niveau les serveurs un par un**, sans temps d’arrêt planifié de l’ensemble du système.
  * Les deux nœuds doivent se trouver dans **deux salles informatiques ou sur deux sites**.
  * Vous souhaitez utiliser **des serveurs standard, des machines virtuelles ou des instances cloud**, Windows ou Linux, sans matériel dédié ni hyperviseur dédié.
  * Vous êtes un **éditeur de logiciels** qui souhaite ajouter une [option de haute disponibilité simple à son application](</fr/use-cases/application-clustering-software/>).

Pour en savoir plus sur les objectifs de reprise, consultez [RPO et RTO](</fr/best-practises/what-is-rpo-and-rto-with-examples/>), [Haute disponibilité HA de VM ou HA applicative](</fr/best-practises/vm-ha-vs-application-ha/>) et [Haute disponibilité en périphérie](</fr/use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/>).

## FAQ : SafeKit vs. Stratus et tolérance aux pannes {#faq-safekit-vs-stratus}

### SafeKit est-il une alternative à Stratus everRun ? {#is-safekit-an-alternative-to-stratus-everrun}

**Oui, pour les applications qui peuvent redémarrer.** Les deux s’exécutent sur deux serveurs standard. everRun protège des machines virtuelles entières sur son propre hôte basé sur KVM, avec un niveau de haute disponibilité (HA) et un niveau de tolérance aux pannes (FT). SafeKit s’exécute sur vos serveurs Windows ou Linux existants, vos machines virtuelles ou vos instances cloud et protège soit l’application, soit la machine virtuelle, avec une réplication en temps réel et un basculement automatique en environ une minute.

### La tolérance aux pannes protège-t-elle contre les défaillances logicielles ? {#does-fault-tolerance-protect-against-software-failures}

**Pas contre les pannes à l’intérieur du système protégé.** Un serveur ou une machine virtuelle tolérante aux pannes exécute le système d’exploitation et l’application sous la forme d’une image unique. Il masque les pannes matérielles, mais une panne ou un blocage de l’application ou du système d’exploitation invité se produit dans cette image unique. SafeKit détecte les pannes d’application avec des vérificateurs et redémarre l’application, localement ou sur l’autre serveur, dans un système d’exploitation distinct.

### Quel est le temps de récupération de SafeKit par rapport à Stratus ? {#recovery-time-safekit-vs-stratus}

En cas de panne matérielle, un système tolérant aux pannes a un temps de récupération (RTO) de zéro : l’application continue de fonctionner. SafeKit redémarre l’application sur l’autre serveur en environ une minute. Les deux ne perdent aucune donnée validée (RPO = 0) : SafeKit utilise la réplication synchrone.

### Stratus ou SafeKit peuvent-ils fonctionner sur deux sites ? {#two-sites-stratus-safekit}

**Oui, les deux, à des distances métropolitaines.** Stratus documente everRun SplitSite avec un service de quorum obligatoire et une latence aller-retour maximale de 10 ms pour les machines virtuelles HA et de 2 ms pour les machines virtuelles FT. SafeKit exécute ses deux nœuds dans deux salles informatiques ou deux sites sur un LAN à faible latence ou VLAN étendu. Stratus ftServer et ztC Endurance sont des systèmes uniques situés à un seul endroit.

### SafeKit nécessite-t-il du matériel spécifique ? {#does-safekit-require-specific-hardware}

**Non.** SafeKit est un logiciel installé sur des serveurs physiques standard, des machines virtuelles ou des instances cloud exécutant Windows ou Linux, sans stockage partagé ni hyperviseur dédié.

## Sources {#sources}

Les informations sur les produits tiers proviennent de la documentation publique de leurs fournisseurs, vérifiée le 28 décembre 2026 :

  * Penguin Solutions : [Plateformes informatiques tolérantes aux pannes (Stratus)](https://www.penguinsolutions.com/en-us/solutions/fault-tolerant-computing-platforms)
  * Penguin Solutions : [Stratus ztC Endurance](https://www.penguinsolutions.com/en-us/products/stratus-ztc-endurance)
  * Documentation Stratus everRun : [Modes de fonctionnement](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/N_ModesOfOp.htm), [Fonctionnement en haute disponibilité](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/O_HA_Ops.htm), [Création d’une configuration SplitSite](https://everrundoc.stratus.com/7.9.4.1/en-us/Content/Help/P02_Support/C03_SysRef/S05_ALSRConfig/N_ALSR.htm)
  * Broadcom : [exigences, limites et licences de la tolérance aux pannes vSphere](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-availability/providing-fault-tolerance-for-virtual-machines/fault-tolerance-requirements-limits-and-licensing.html)

Stratus, ftServer, everRun, SplitSite et ztC sont des marques commerciales de Penguin Solutions. VMware et vSphere sont des marques commerciales de Broadcom. Toutes les autres marques commerciales sont la propriété de leurs propriétaires respectifs.


{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}
