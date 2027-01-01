---
title: "Haute disponibilité MariaDB sans perte de données"
canonical: "https://safekit.eviden.com/fr/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "Haute disponibilité MariaDB avec SafeKit : réplication synchrone et basculement automatique sur 2 nœuds, sans troisième nœud Galera, sans MaxScale ni SAN."
category: "solutions"
lang: "fr"
topics: "Ce que SafeKit protège dans un déploiement MariaDB, Fonctionnement du module mysql.safe pour MariaDB, Déroulement d’un basculement MariaDB, Haute disponibilité native et SafeKit pour MariaDB, Quand SafeKit n’est pas le bon choix pour MariaDB, FAQ sur la haute disponibilité MariaDB, Pages associées"
hashpart: "what-safekit-protects-mariadb, mariadb-safe-module, mariadb-failover-sequence, native-mariadb-high-availability-vs-safekit, mariadb-safekit-limits, mariadb-ha-faq, related-pages"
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
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}, {"name": "MariaDB replication", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# Haute disponibilité MariaDB sans perte de données {#mariadb-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protège MariaDB avec un cluster mirror à deux serveurs utilisant la réplication synchrone et le basculement automatique, sans stockage partagé.

En cas de panne d’un serveur, SafeKit transfère l’adresse IP virtuelle et redémarre MariaDB sur l’autre serveur. La solution fonctionne sous Windows et Linux.

</div>

![Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit pour MariaDB : IP virtuelle, basculement automatique, failback automatique et réplication en temps réel](/images/fr/safekit-mariadb-1024.svg "w:512")

## Ce que SafeKit protège dans un déploiement MariaDB {#what-safekit-protects-mariadb}

MariaDB est installé sur les deux serveurs, de la même manière. SafeKit ne réplique pas le logiciel MariaDB. Il réplique le **répertoire de données MariaDB**, qui contient :

  * les **bases de données** et les tablespaces InnoDB,
  * le **redo log InnoDB** et les **journaux binaires** (binary logs),
  * sous Windows, le fichier de configuration `my.ini`, qui se trouve par défaut dans le répertoire de données.

La réplication est synchrone et au niveau octet. Une écriture n’est acquittée que lorsqu’elle est présente sur les deux serveurs. Une transaction validée n’est donc jamais perdue (RPO = 0).

Les clients se connectent à MariaDB par une **adresse IP virtuelle**. Après un basculement, ils se reconnectent à la même adresse, sans aucune modification côté client.

<a class="btn-quick-install" href="/fr/quick-install/safekit-quick-installation-guide-with-mariadb/">⚡ Guide d’installation rapide : MariaDB (mysql.safe) ></a>

## Fonctionnement du module mysql.safe pour MariaDB {#mariadb-safe-module}

MariaDB utilise le module **mysql.safe**, une configuration SafeKit prête à l’emploi pour MySQL et MariaDB. Il existe pour Windows et pour Linux. Vous renseignez quelques valeurs dans la console web SafeKit :

| Paramètre | Windows | Linux |
|---|---|---|
| Services MariaDB démarrés par SafeKit (macro SERVICES) | Saisissez le nom de votre service MariaDB, `MariaDB` par défaut. | Saisissez `mariadb`, le nom du service systemd de MariaDB. |
| Démarrage au boot | SafeKit passe ces services en **Manuel**. | SafeKit **désactive** le démarrage au boot de ces services. |
| Checker de processus | Saisissez `mariadbd.exe` (MariaDB 10.5 et versions ultérieures) ou `mysqld.exe`. | Saisissez `mariadbd` (MariaDB 10.5 et versions ultérieures) ou `mysqld`. |
| Adresse IP virtuelle | Les clients et les applications s’y connectent, sur le port 3306 par défaut. | Comme sous Windows. |
| Répertoires répliqués | Saisissez le répertoire de données, par exemple `C:\Program Files\MariaDB <version>\data`. | `/var/lib/mysql` par défaut. |

Pour redémarrer d’autres services avec MariaDB, ajoutez-les à la liste SERVICES.

Les scripts `start_prim` et `stop_prim` du module sont génériques : ils démarrent les services dans l’ordre de la liste SERVICES et les arrêtent dans l’ordre inverse. Si un service ne démarre pas, SafeKit arrête le module et journalise l’erreur. Vous n’avez pas besoin d’écrire de scripts. Si vous avez besoin d’une séquence de démarrage ou d’arrêt spécifique, vous pouvez personnaliser `start_prim` et `stop_prim` depuis la console web.

### Protéger une application basée sur MariaDB {#mariadb-based-application}

Si votre application utilise MariaDB, SafeKit peut protéger toute l’application, et pas seulement la base de données :

  * **Services applicatifs :** ajoutez les services de votre application à la liste SERVICES, après les services MariaDB. SafeKit les démarre après MariaDB, les arrête avant MariaDB et les bascule avec la base de données.
  * **Répertoires applicatifs :** ajoutez les répertoires de votre application (fichiers, configuration, documents) aux répertoires répliqués, en plus des répertoires de la base MariaDB. SafeKit les réplique de façon synchrone, comme la base de données.
  * **Checkers applicatifs :** ajoutez un checker de processus pour chaque processus de votre application, comme le checker `mariadbd` du module. Pour un test plus poussé, ajoutez un checker TCP sur le port de votre application, ou un checker personnalisé : un script que vous écrivez pour tester l’application, par exemple avec une requête SQL ou une requête HTTP. Quand un checker détecte une panne, SafeKit redémarre l’application sur le même serveur ou la bascule sur l’autre serveur.

C’est une vraie différence avec les solutions natives de MariaDB. La réplication MariaDB, MaxScale et Galera Cluster protègent uniquement MariaDB : les serveurs d’application, leurs services et leurs fichiers nécessitent une autre solution de haute disponibilité.

## Déroulement d’un basculement MariaDB {#mariadb-failover-sequence}

  1. **Fonctionnement normal :** MariaDB s’exécute sur le serveur principal. SafeKit réplique en temps réel chaque écriture dans les répertoires répliqués vers le serveur secondaire.
  2. **Panne :** si le serveur principal s’arrête, le serveur secondaire le détecte (30 secondes par défaut). Si un processus MariaDB tombe en panne, SafeKit redémarre d’abord MariaDB sur le même serveur.
  3. **Basculement :** le serveur secondaire prend l’adresse IP virtuelle et démarre les services MariaDB.
  4. **Reprise :** MariaDB démarre et InnoDB effectue sa récupération après panne normale à partir du redo log. Comme le redo log a été répliqué de façon synchrone, toutes les transactions validées sont présentes.
  5. **Failback :** quand le premier serveur revient, SafeKit resynchronise en arrière-plan uniquement les données modifiées. MariaDB continue de fonctionner pendant ce temps.

Le temps de basculement est égal au temps de détection plus le temps de démarrage et de récupération de MariaDB.

Pour en savoir plus sur la réplication, les heartbeats et la protection contre le split brain, consultez l’[architecture du cluster mirror](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Haute disponibilité native et SafeKit pour MariaDB {#native-mariadb-high-availability-vs-safekit}

MariaDB dispose d’options natives de haute disponibilité. Elles sont le bon choix dans certains cas, par exemple pour obtenir des réplicas lisibles, plus de deux nœuds ou un basculement très court de la base de données. **SafeKit** est plus simple quand vous voulez une seule solution à 2 nœuds qui protège la base de données ou l’application avec ses fichiers, avec toutes les éditions et sans stockage partagé.

Solution | Basculement automatique | Infrastructure minimale | Remarques  
---|---|---|---  
MariaDB replication + MaxScale | Oui, avec MariaDB MaxScale | 2 serveurs + MaxScale | Base de données uniquement  
MariaDB Galera Cluster | Oui | 3 serveurs | Base de données uniquement ; multi-primaire  
SafeKit | Oui | 2 serveurs | Bascule toute l’application : la base de données, les autres services applicatifs et leurs répertoires de données ; toutes les éditions  

## Quand SafeKit n’est pas le bon choix pour MariaDB {#mariadb-safekit-limits}

  * **Vous avez besoin de réplicas en lecture** pour répartir la charge de lecture : utilisez la réplication MariaDB. Avec SafeKit, le serveur secondaire est une copie de secours que MariaDB n’ouvre pas.
  * **Vous avez besoin de plus de deux nœuds ou d’écritures multi-primaires :** utilisez MariaDB Galera Cluster.
  * **Les deux sites sont très éloignés :** la réplication synchrone nécessite une faible latence, en général un temps aller-retour inférieur à 5 ms. En cas de latence élevée, utilisez une réplication asynchrone.
  * **La base de données est très volumineuse :** après une panne, la resynchronisation prend environ 3 heures par To sur un réseau à 1 Gb/s et environ 1 heure par To à 10 Gb/s.

Une alternative est la haute disponibilité au niveau des machines virtuelles avec le module [hyperv.safe](/fr/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) ou [kvm.safe](/fr/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux) : MariaDB n’est installé qu’une seule fois, dans une machine virtuelle, et SafeKit réplique et bascule toute la machine virtuelle. Vous n’avez pas à configurer les services, les checkers et les répertoires de MariaDB : tout le serveur est protégé tel quel. La bascule est plus longue, car toute la machine virtuelle redémarre.

Consultez toutes les limitations dans le [guide d’installation rapide de MariaDB](/fr/quick-install/safekit-quick-installation-guide-with-mariadb/#safekit-ha-limitations).

## FAQ sur la haute disponibilité MariaDB {#mariadb-ha-faq}

### Pourquoi MariaDB utilise-t-il le module mysql.safe ? {#mariadb-mysql-module}

MariaDB est compatible avec MySQL et se gère de la même manière : un service, un processus et un répertoire de données. Vous modifiez seulement le nom du service, le checker et le répertoire de données dans le module.

### Ai-je besoin d’un troisième serveur ou de MaxScale ? {#mariadb-no-third-server}

Non. Galera Cluster nécessite au moins trois serveurs, et le basculement automatique avec la réplication nécessite MaxScale. SafeKit nécessite deux serveurs et fournit lui-même l’adresse IP virtuelle.

### SafeKit peut-il aussi protéger l’application qui utilise MariaDB ? {#mariadb-application-protection}

Oui. Consultez [Protéger une application basée sur MariaDB](#mariadb-based-application).

## Pages associées {#related-pages}

  * [Guide d’installation rapide : MariaDB (mysql.safe)](/fr/quick-install/safekit-quick-installation-guide-with-mariadb/)
  * [Architecture du cluster mirror : réplication en temps réel et basculement](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Haute disponibilité SQL Server](/fr/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité PostgreSQL](/fr/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité MySQL](/fr/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité Firebird](/fr/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité Oracle](/fr/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Toutes les solutions de haute disponibilité SafeKit](/fr/solutions/)

{{%  insert-safekit-4-buttons-fr  %}}