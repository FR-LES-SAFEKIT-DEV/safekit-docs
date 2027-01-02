---
title: "Haute disponibilité Windows : cluster de basculement sans SAN"
canonical: "https://safekit.eviden.com/fr/solutions/windows-high-availability-software-synchronous-replication-failover/"
description: "Haute disponibilité Windows pour toute application : cluster à 2 nœuds, réplication synchrone, IP virtuelle et basculement automatique, sans SAN ni AD."
category: "solutions"
lang: "fr"
topics: "Ce que SafeKit protège sous Windows, Fonctionnement du module mirror.safe sous Windows, Comment fonctionne le cluster mirror SafeKit pour Windows ?, Haute disponibilité native et SafeKit pour Windows, Quand SafeKit n’est pas le bon choix pour Windows, FAQ sur la haute disponibilité Windows, Pages associées"
hashpart: "what-safekit-protects-windows, windows-mirror-safe-module, safekit-mirror-cluster, native-windows-high-availability-vs-safekit, safekit-ha-limitations, windows-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 32 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Haute disponibilité Windows avec SafeKit : deux serveurs exécutant des applications de bureau avec réplication en temps réel, utilisateurs connectés via une IP virtuelle"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
---

# Haute disponibilité Windows : cluster de basculement sans SAN {#windows-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit est un logiciel de haute disponibilité pour Windows. Il protège toute application avec un cluster mirror à deux serveurs : réplication synchrone, adresse IP virtuelle et basculement automatique, sans stockage partagé.

En cas de panne d’un serveur ou de l’application, SafeKit déplace l’adresse IP virtuelle et redémarre l’application sur l’autre serveur, avec ses données à jour.

</div>

![Haute disponibilité Windows avec SafeKit : deux serveurs exécutant des applications de bureau avec réplication en temps réel, utilisateurs connectés via une IP virtuelle](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![Cluster mirror SafeKit pour Windows : IP virtuelle, basculement automatique, failback automatique et réplication en temps réel](/images/fr/safekit-windows-app-1024.svg "w:512")

## Ce que SafeKit protège sous Windows {#what-safekit-protects-windows}

Votre application est installée sur les deux serveurs, de la même manière. SafeKit ne réplique pas le logiciel de l’application ni le système d’exploitation. Il réplique uniquement les répertoires qui changent pendant que l’application fonctionne, par exemple `C:\ProgramData\<app>` ou `D:\<app>\data`, même sur le disque système :

  * les **données** de l’application, y compris ses bases de données,
  * ses **fichiers de configuration**,
  * ses **logs** ou tout autre répertoire qui doit survivre à un basculement.

La réplication est synchrone et au niveau octet, à l’intérieur des fichiers. Une écriture n’est acquittée que lorsqu’elle est présente sur les deux serveurs. Aucune donnée n’est donc perdue lors d’un basculement (RPO = 0). Les répertoires restent là où l’application les attend : vous ne les déplacez pas sur un disque partagé.

Les clients se connectent à l’application par une **adresse IP virtuelle**. Après un basculement, ils se reconnectent à la même adresse, sans aucune modification côté client.

<a class="btn-quick-install" href="/fr/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/">⚡ Guide d’installation rapide : Windows (mirror.safe) ></a>

## Fonctionnement du module mirror.safe sous Windows {#windows-mirror-safe-module}

Le module **mirror.safe** est le module SafeKit générique pour toute application Windows. Il est livré avec SafeKit. C’est un module vide que vous personnalisez dans la console web SafeKit : il n’a aucun service ni aucun répertoire répliqué prédéfini. Vous saisissez les valeurs de votre application, sans script à écrire :

| Paramètre | Valeur |
|---|---|
| Services démarrés par SafeKit (macro SERVICES) | Vide par défaut. Saisissez les noms des services Windows de votre application, dans leur ordre de démarrage, séparés par des virgules. |
| Démarrage au boot | SafeKit passe ces services en **Manuel** : seul SafeKit les démarre, sur le serveur principal. |
| Adresse IP virtuelle | Une adresse dans le même sous-réseau que les deux serveurs. Les clients l’utilisent, ou un nom DNS qui pointe vers elle. Dans le cloud, un répartiteur de charge cloud la remplace. |
| Répertoires répliqués | Vides par défaut. Saisissez les répertoires des données, de la configuration et des logs de l’application, même sur le disque système. Ils doivent exister sur les deux serveurs. |
| Checkers de processus | Aucun par défaut. Ajoutez les processus de l’application, par exemple `myapp.exe`. Si un processus surveillé s’arrête, SafeKit redémarre l’application. |
| Scripts `start_prim.ps1` et `stop_prim.ps1` | Les mêmes que dans les autres modules applicatifs : ils démarrent les services dans l’ordre de la liste SERVICES et les arrêtent dans l’ordre inverse. Si un service ne démarre pas, SafeKit arrête le module et journalise l’erreur. Vous pouvez les modifier dans la console web. |

### Protéger toute l’application {#windows-application-protection}

  * **Plusieurs services :** listez tous les services de l’application dans la macro SERVICES, par exemple un service de base de données, puis le serveur d’application, puis un frontal web. SafeKit les démarre dans cet ordre et les bascule ensemble.
  * **Applications qui ne sont pas des services Windows :** mettez leurs commandes de démarrage et d’arrêt dans les scripts `start_prim` et `stop_prim`.
  * **Checkers applicatifs :** en plus des checkers de processus, ajoutez un checker TCP sur le port de l’application, ou un checker personnalisé : un script que vous écrivez pour tester l’application, par exemple avec une requête HTTP ou une requête SQL. Quand un checker détecte une panne, SafeKit redémarre l’application sur le même serveur ou la bascule sur l’autre serveur.

## Comment fonctionne le cluster mirror SafeKit pour Windows ? {#safekit-mirror-cluster}

  1. **Fonctionnement normal :** l’application s’exécute sur le serveur principal. SafeKit réplique en temps réel et de façon synchrone chaque écriture dans les répertoires répliqués vers le serveur secondaire (RPO = 0).
  2. **Panne :** si le serveur principal s’arrête, le serveur secondaire le détecte (30 secondes par défaut). Si un checker détecte une panne applicative, SafeKit redémarre d’abord l’application sur le même serveur.
  3. **Basculement :** le serveur secondaire prend l’adresse IP virtuelle et exécute `start_prim`, qui démarre les services de l’application.
  4. **Reprise :** l’application démarre comme après une coupure de courant, avec ses données à jour. Une base de données effectue sa récupération après panne normale.
  5. **Failback :** quand le premier serveur revient, SafeKit resynchronise en arrière-plan uniquement les données modifiées. L’application continue de fonctionner pendant ce temps.

Le temps de basculement est égal au temps de détection plus le temps de démarrage de l’application.

Pour en savoir plus sur la réplication, les heartbeats et la protection contre le split brain, consultez l’[architecture du cluster mirror](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Haute disponibilité native et SafeKit pour Windows {#native-windows-high-availability-vs-safekit}

Windows dispose d’options natives de haute disponibilité. Elles sont le bon choix dans certains cas, par exemple pour exécuter plus de deux nœuds ou pour protéger des applications conçues pour un cluster de basculement. **SafeKit** est plus simple quand vous voulez un seul produit à 2 nœuds qui protège l’application avec ses fichiers, sans stockage partagé et sans Active Directory.

Solution | Basculement automatique | Infrastructure minimale | Remarques  
---|---|---|---  
Windows Server Failover Clustering | Oui | 2 serveurs + témoin de quorum | Stockage partagé ou répliqué ; Active Directory ou groupe de travail  
SafeKit | Oui | 2 serveurs | Bascule toute l’application : les services applicatifs et leurs répertoires de données ; pas de stockage partagé, pas d’Active Directory  

Microsoft et Windows Server sont des marques du groupe Microsoft.

## Quand SafeKit n’est pas le bon choix pour Windows {#safekit-ha-limitations}

  * **Vous avez besoin de plus de deux nœuds, ou de la montée en charge horizontale (scale-out) de la même application :** utilisez une pile de cluster ou le clustering natif de l’application. Un module mirror SafeKit s’exécute sur deux serveurs.
  * **L’application ne conserve aucune donnée :** plusieurs instances derrière un répartiteur de charge peuvent suffire. SafeKit propose aussi des [clusters farm](/fr/architectures/network-load-balancing-cluster/) avec équilibrage de charge pour les applications sans état.
  * **Les deux sites sont très éloignés :** la réplication synchrone nécessite une faible latence, en général un temps aller-retour inférieur à 5 ms. En cas de latence élevée, utilisez une réplication asynchrone.
  * **Les volumes de données sont très volumineux ou contiennent des millions de fichiers :** après une panne, la resynchronisation prend environ 3 heures par To sur un réseau à 1 Gb/s et environ 1 heure par To à 10 Gb/s. Elle est aussi plus longue au-delà d’environ 1 million de fichiers.
  * **Vous avez besoin de plus de 32 modules indépendants :** un cluster SafeKit exécute au maximum 32 modules mirror.

Si vous ne connaissez pas bien l’application, la haute disponibilité au niveau des machines virtuelles avec le module [hyperv.safe](/fr/solutions/hyper-v-replication-automatic-failover-load-balancing/) est une alternative : SafeKit réplique et bascule toute la machine virtuelle. Le basculement est plus long, car toute la machine virtuelle redémarre.

Consultez toutes les limitations dans le [guide d’installation rapide de Windows](/fr/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/#safekit-ha-limitations).

## FAQ sur la haute disponibilité Windows {#windows-ha-faq}

### Dois-je modifier mon application ? {#windows-application-changes}

Non. L’application reste dans ses répertoires habituels. Les clients se connectent à l’adresse IP virtuelle au lieu de l’adresse d’un serveur.

### Ai-je besoin d’Active Directory ou d’un domaine ? {#windows-active-directory}

Non. Le cluster SafeKit ne dépend pas d’Active Directory ni de LDAP. Les deux serveurs peuvent être dans un groupe de travail.

### Puis-je protéger une application qui n’est pas un service Windows ? {#windows-non-service-application}

Oui. Mettez ses commandes de démarrage et d’arrêt dans les scripts `start_prim.ps1` et `stop_prim.ps1` du module, depuis la console web.

### Puis-je protéger plusieurs applications sur les deux mêmes serveurs ? {#windows-several-applications}

Oui. Créez un module mirror par application, chacun avec sa propre adresse IP virtuelle et ses propres répertoires. Chaque module peut s’exécuter sur un serveur principal différent, ce qui donne un [cluster actif-actif](/fr/architectures/active-active-cluster-real-time-replication/).

### Cela fonctionne-t-il dans le cloud ? {#windows-cloud}

Oui. Dans AWS, Azure ou Google Cloud, un répartiteur de charge cloud remplace l’adresse IP virtuelle. Consultez [haute disponibilité dans le cloud avec un cluster mirror](/fr/solutions/cloud-high-availability-cluster-synchronous-replication-failover/).

## Pages associées {#related-pages}

  * [Guide d’installation rapide : Windows (mirror.safe)](/fr/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
  * [Haute disponibilité Linux](/fr/solutions/linux-high-availability-software-synchronous-replication-failover/)
  * [Équilibrage de charge et basculement sous Windows](/fr/solutions/windows-load-balancing-failover/)
  * [Architecture du cluster mirror : réplication en temps réel et basculement](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Heartbeat, basculement et quorum dans un cluster à 2 nœuds](/fr/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [Toutes les solutions de haute disponibilité SafeKit](/fr/solutions/)

{{%  insert-safekit-4-buttons-fr  %}}