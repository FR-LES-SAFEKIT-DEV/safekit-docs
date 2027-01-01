---
title: "Haute disponibilité Oracle sans perte de données"
canonical: "https://safekit.eviden.com/fr/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "Haute disponibilité Oracle avec SafeKit : réplication synchrone et basculement automatique sur 2 nœuds, pour toutes les éditions dont SE2, sans RAC, Data Guard ni SAN."
category: "solutions"
lang: "fr"
topics: "Ce que SafeKit protège dans un déploiement Oracle, Fonctionnement du module oracle.safe, Déroulement d’un basculement Oracle, Haute disponibilité native et SafeKit pour Oracle, Quand SafeKit n’est pas le bon choix pour Oracle, FAQ sur la haute disponibilité Oracle, Pages associées"
hashpart: "what-safekit-protects-oracle, oracle-safe-module, oracle-failover-sequence, native-oracle-high-availability-vs-safekit, oracle-safekit-limits, oracle-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 32 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}, {"name": "Oracle Active Data Guard", "maker": "Oracle"}, {"name": "Oracle Automatic Storage Management", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Haute disponibilité Oracle sans perte de données {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protège Oracle avec un cluster mirror à deux serveurs utilisant la réplication synchrone et le basculement automatique, sans stockage partagé.

En cas de panne d’un serveur, SafeKit transfère l’adresse IP virtuelle et redémarre Oracle sur l’autre serveur. La solution fonctionne sous Windows et Linux.

</div>

![Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit pour Oracle : IP virtuelle, basculement automatique, failback automatique et réplication en temps réel](/images/fr/safekit-oracle-1024.svg "w:512")

## Ce que SafeKit protège dans un déploiement Oracle {#what-safekit-protects-oracle}

Oracle est installé sur les deux serveurs, de la même manière. SafeKit ne réplique pas le logiciel Oracle. Il réplique uniquement les répertoires qui changent pendant que la base de données fonctionne :

  * les **fichiers de données** (datafiles) de votre base,
  * les **fichiers de contrôle**,
  * les **redo logs en ligne**, et les redo logs archivés si vous utilisez le mode ARCHIVELOG.

La réplication est synchrone et au niveau octet. Une écriture n’est acquittée que lorsqu’elle est présente sur les deux serveurs. Une transaction validée n’est donc jamais perdue (RPO = 0).

Les clients se connectent à Oracle par une **adresse IP virtuelle**. Après un basculement, ils se reconnectent à la même adresse, sans aucune modification côté client.

<a class="btn-quick-install" href="/fr/quick-install/safekit-quick-installation-guide-with-oracle/">⚡ Guide d’installation rapide : Oracle (oracle.safe) ></a>

## Fonctionnement du module oracle.safe {#oracle-safe-module}

Le module **oracle.safe** est une configuration SafeKit prête à l’emploi pour Oracle. Il existe pour Windows et pour Linux. Vous renseignez quelques valeurs dans la console web SafeKit :

| Paramètre | Windows | Linux |
|---|---|---|
| Services Oracle démarrés par SafeKit (macro SERVICES) | `OracleService` par défaut. Saisissez le nom du service de votre instance, par exemple `OracleServiceORCL`. Vous pouvez ajouter le service du listener à la liste. | `oracle` par défaut. Saisissez le nom de votre service systemd Oracle, en général `dbora`, qui démarre le listener et les bases de données avec `dbstart` et `dbshut`. S’il n’existe pas, créez-le avant de configurer le module. |
| Démarrage au boot | SafeKit passe ces services en **Manuel**. | SafeKit **désactive** le démarrage au boot de ces services. |
| Checker de processus | Surveille `oracle.exe`. Pour surveiller une seule instance, ajoutez son SID au checker. | Surveille les processus d’arrière-plan Oracle (`ora_*`). Pour surveiller une seule instance, ajoutez son SID au checker. |
| Checker du listener | Optionnel (`tnslsnr.exe`), désactivé par défaut. | Optionnel (`tnslsnr`), désactivé par défaut. |
| Adresse IP virtuelle | Utilisée par le listener Oracle Net (SQL\*Net). Faites pointer `tnsnames.ora` ou vos chaînes de connexion vers elle. | Comme sous Windows. |
| Répertoires répliqués | Vides par défaut : vous saisissez les répertoires des fichiers de données, des fichiers de contrôle et des redo logs. | Comme sous Windows. |

Pour redémarrer d’autres services avec Oracle, par exemple le listener, ajoutez-les à la liste SERVICES.

Les scripts `start_prim` et `stop_prim` du module sont génériques : ils démarrent les services dans l’ordre de la liste SERVICES et les arrêtent dans l’ordre inverse. Si un service ne démarre pas, SafeKit arrête le module et journalise l’erreur. Vous n’avez pas besoin d’écrire de scripts. Si vous avez besoin d’une séquence de démarrage ou d’arrêt spécifique, vous pouvez personnaliser `start_prim` et `stop_prim` depuis la console web.

### Protéger une application basée sur Oracle {#oracle-based-application}

Si votre application utilise Oracle, SafeKit peut protéger toute l’application, et pas seulement la base de données :

  * **Services applicatifs :** ajoutez les services de votre application à la liste SERVICES, après les services Oracle. SafeKit les démarre après Oracle, les arrête avant Oracle et les bascule avec la base de données.
  * **Répertoires applicatifs :** ajoutez les répertoires de votre application (fichiers, configuration, documents) aux répertoires répliqués, en plus des répertoires de la base Oracle. SafeKit les réplique de façon synchrone, comme la base de données.
  * **Checkers applicatifs :** ajoutez un checker de processus pour chaque processus de votre application, comme le checker `oracle.exe` (Windows) ou `ora_*` (Linux) du module. Pour un test plus poussé, ajoutez un checker TCP sur le port de votre application, ou un checker personnalisé : un script que vous écrivez pour tester l’application, par exemple avec une requête SQL ou une requête HTTP. Quand un checker détecte une panne, SafeKit redémarre l’application sur le même serveur ou la bascule sur l’autre serveur.

C’est une vraie différence avec les solutions natives d’Oracle. Data Guard et RAC protègent uniquement la base de données : les serveurs d’application, leurs services et leurs fichiers nécessitent une autre solution de haute disponibilité.

## Déroulement d’un basculement Oracle {#oracle-failover-sequence}

  1. **Fonctionnement normal :** Oracle s’exécute sur le serveur principal. SafeKit réplique en temps réel chaque écriture dans les fichiers de données, les fichiers de contrôle et les redo logs vers le serveur secondaire.
  2. **Panne :** si le serveur principal s’arrête, le serveur secondaire le détecte (30 secondes par défaut). Si un processus Oracle tombe en panne, SafeKit redémarre d’abord Oracle sur le même serveur.
  3. **Basculement :** le serveur secondaire prend l’adresse IP virtuelle et démarre les services Oracle.
  4. **Reprise :** Oracle ouvre la base de données et effectue sa récupération après panne normale à partir des redo logs. Comme les redo logs ont été répliqués de façon synchrone, toutes les transactions validées sont présentes.
  5. **Failback :** quand le premier serveur revient, SafeKit resynchronise en arrière-plan uniquement les données modifiées. Oracle continue de fonctionner pendant ce temps.

Le temps de basculement est égal au temps de détection plus le temps de démarrage et de récupération après panne d’Oracle.

Pour en savoir plus sur la réplication, les heartbeats et la protection contre le split brain, consultez l’[architecture du cluster mirror](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Haute disponibilité native et SafeKit pour Oracle {#native-oracle-high-availability-vs-safekit}

Oracle dispose d’options natives de haute disponibilité. Elles sont le bon choix dans certains cas, par exemple pour obtenir des réplicas lisibles, plus de deux nœuds ou un basculement très court de la base de données. **SafeKit** est plus simple quand vous voulez une seule solution à 2 nœuds qui protège la base de données ou l’application avec ses fichiers, avec toutes les éditions et sans stockage partagé.

Solution | Basculement automatique | Infrastructure minimale | Remarques  
---|---|---|---  
Oracle Data Guard | Oui, avec un observateur (Fast-Start Failover) | 2 serveurs + observateur | Enterprise Edition  
Oracle Real Application Clusters (RAC) | Oui | 2 serveurs + stockage partagé | Stockage partagé ; option d’Enterprise Edition  
Oracle Standard Edition High Availability | Oui | 2 serveurs + stockage partagé | Stockage partagé (Oracle ASM) ; Standard Edition 2  
SafeKit | Oui | 2 serveurs | Bascule toute l’application : la base de données, les autres services applicatifs et leurs répertoires de données ; toutes les éditions  

## Quand SafeKit n’est pas le bon choix pour Oracle {#oracle-safekit-limits}

  * **Vous avez besoin d’une base de secours lisible** pour des rapports ou des sauvegardes : utilisez Oracle Active Data Guard. Avec SafeKit, le serveur secondaire est une copie de secours qu’Oracle n’ouvre pas.
  * **Vous avez besoin de plus de deux nœuds ou d’un équilibrage de charge de la base de données :** utilisez Oracle RAC.
  * **Les deux sites sont très éloignés :** la réplication synchrone nécessite une faible latence, en général un temps aller-retour inférieur à 5 ms. En cas de latence élevée, utilisez une réplication asynchrone, par exemple Data Guard.
  * **La base de données est très volumineuse :** après une panne, la resynchronisation prend environ 3 heures par To sur un réseau à 1 Gb/s et environ 1 heure par To à 10 Gb/s.
  * **La base de données est stockée dans Oracle ASM :** SafeKit ne prend pas en charge Oracle ASM. Il réplique des répertoires de fichiers : la base de données doit donc être stockée dans un système de fichiers.

Vérifiez les conditions de licence d’Oracle pour le serveur secondaire. Une alternative est la haute disponibilité au niveau des machines virtuelles avec le module [hyperv.safe](/fr/solutions/hyper-v-replication-automatic-failover-load-balancing/) ou [kvm.safe](/fr/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) : Oracle n’est installé qu’une seule fois, dans une machine virtuelle, et SafeKit réplique et bascule toute la machine virtuelle. La bascule est plus longue, car toute la machine virtuelle redémarre.

Consultez toutes les limitations dans le [guide d’installation rapide d’Oracle](/fr/quick-install/safekit-quick-installation-guide-with-oracle/#safekit-ha-limitations).

## FAQ sur la haute disponibilité Oracle {#oracle-ha-faq}

### SafeKit fonctionne-t-il avec Oracle Standard Edition 2 ? {#oracle-se2}

Oui. SafeKit réplique les fichiers de la base de données. Il fonctionne donc avec toutes les éditions d’Oracle. Vous n’avez pas besoin de l’Enterprise Edition, que Data Guard exige.

### Puis-je protéger plusieurs instances Oracle sur les mêmes serveurs ? {#oracle-several-instances}

Oui. Listez les services de chaque instance dans la macro SERVICES, ajoutez un checker pour chaque SID et ajoutez les répertoires de chaque base de données aux répertoires répliqués.

### Dois-je modifier mon application ? {#oracle-application-changes}

Non. L’application se connecte à l’adresse IP virtuelle au lieu de l’adresse d’un serveur. La base de données reste dans ses répertoires habituels.

### SafeKit peut-il aussi protéger l’application qui utilise Oracle ? {#oracle-application-protection}

Oui. Consultez [Protéger une application basée sur Oracle](#oracle-based-application).

## Pages associées {#related-pages}

  * [Guide d’installation rapide : Oracle (oracle.safe)](/fr/quick-install/safekit-quick-installation-guide-with-oracle/)
  * [Architecture du cluster mirror : réplication en temps réel et basculement](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Haute disponibilité SQL Server](/fr/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité PostgreSQL](/fr/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité MySQL](/fr/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Toutes les solutions de haute disponibilité SafeKit](/fr/solutions/)

Oracle et MySQL sont des marques déposées d’Oracle et/ou de ses filiales.

{{%  insert-safekit-4-buttons-fr  %}}