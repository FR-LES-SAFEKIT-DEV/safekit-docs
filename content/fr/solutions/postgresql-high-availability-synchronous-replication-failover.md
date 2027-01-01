---
title: "Haute disponibilité PostgreSQL sans perte de données"
canonical: "https://safekit.eviden.com/fr/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Haute disponibilité PostgreSQL avec SafeKit : réplication synchrone sur 2 nœuds et basculement automatique de la base et de l’application, sans Patroni, etcd ni SAN."
category: "solutions"
lang: "fr"
topics: "Ce que SafeKit protège dans un déploiement PostgreSQL, Fonctionnement du module postgresql.safe, Déroulement d’un basculement PostgreSQL, Haute disponibilité native et SafeKit pour PostgreSQL, Quand SafeKit n’est pas le bon choix pour PostgreSQL, FAQ sur la haute disponibilité PostgreSQL, Pages associées"
hashpart: "safekit-mirror-ha-cluster, postgresql-safe-module, safekit-mirror-cluster, native-postgresql-high-availability-vs-safekit, safekit-ha-limitations, postgresql-ha-faq, related-pages"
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
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "PostgreSQL streaming replication", "maker": "PostgreSQL Global Development Group"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}]
schemaApplications: ["PostgreSQL"]
---

# Haute disponibilité PostgreSQL sans perte de données {#postgresql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protège PostgreSQL avec un cluster mirror à deux serveurs utilisant la réplication synchrone et le basculement automatique, sans stockage partagé.

En cas de panne d’un serveur, SafeKit transfère l’adresse IP virtuelle et redémarre PostgreSQL sur l’autre serveur. La solution fonctionne sous Windows et Linux.

</div>

![Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit pour PostgreSQL : IP virtuelle, basculement automatique, failback automatique et réplication en temps réel](/images/fr/safekit-postgresql-1024.svg "w:512")

## Ce que SafeKit protège dans un déploiement PostgreSQL {#safekit-mirror-ha-cluster}

PostgreSQL est installé sur les deux serveurs, de la même manière. SafeKit ne réplique pas le logiciel PostgreSQL. Il réplique le **répertoire de données** du cluster de bases de données (`PGDATA`), qui contient :

  * les **bases de données**,
  * le **journal de transactions** (WAL, `pg_wal`),
  * les fichiers de configuration stockés dans le répertoire de données (`postgresql.conf`, `pg_hba.conf`).

Si vous utilisez des tablespaces en dehors du répertoire de données, ajoutez leurs répertoires aux répertoires répliqués.

La réplication est synchrone et au niveau octet. Une écriture n’est acquittée que lorsqu’elle est présente sur les deux serveurs. Une transaction validée n’est donc jamais perdue (RPO = 0).

Les clients se connectent à PostgreSQL par une **adresse IP virtuelle**. Après un basculement, ils se reconnectent à la même adresse, sans aucune modification côté client.

<a class="btn-quick-install" href="/fr/quick-install/safekit-quick-installation-guide-with-postgresql/">⚡ Guide d’installation rapide : PostgreSQL (postgresql.safe) ></a>

## Fonctionnement du module postgresql.safe {#postgresql-safe-module}

Le module **postgresql.safe** est une configuration SafeKit prête à l’emploi pour PostgreSQL. Il existe pour Windows et pour Linux. Vous renseignez quelques valeurs dans la console web SafeKit :

| Paramètre | Windows | Linux |
|---|---|---|
| Services PostgreSQL démarrés par SafeKit (macro SERVICES) | `postgresql-9.5` par défaut. Saisissez le nom de votre service, par exemple `postgresql-x64-16`. | `postgresql` par défaut. Saisissez le nom de votre service systemd s’il est différent. |
| Démarrage au boot | SafeKit passe ces services en **Manuel**. | SafeKit **désactive** le démarrage au boot de ces services. |
| Checker de processus | Surveille `pg_ctl.exe`. | Surveille l’état du service systemd `postgresql`. |
| Adresse IP virtuelle | Les clients et les applications s’y connectent, sur le port 5432 par défaut. | Comme sous Windows. |
| Répertoires répliqués | Le répertoire de données, défini dans la macro POSTGRESQLDIR (`C:\Program Files\PostgreSQL\9.5\data\` par défaut ; modifiez-le selon votre version). `pg_stat_tmp` et `postmaster.pid` ne sont pas répliqués. | `/var/lib/pgsql/data` par défaut (famille Red Hat). `pg_stat_tmp` n’est pas répliqué. Sous Debian et Ubuntu, saisissez `/var/lib/postgresql/<version>/main` et ajoutez `/etc/postgresql/<version>/main`, qui contient la configuration. |
| Arrêt forcé | Si le service ne s’arrête pas, `stop_prim` supprime le fichier `postmaster.pid` et arrête les processus `postgres` restants. | Arrêt standard du service. |

Pour redémarrer d’autres services avec PostgreSQL, par exemple pgBouncer, ajoutez-les à la liste SERVICES.

Les scripts `start_prim` et `stop_prim` du module sont génériques : ils démarrent les services dans l’ordre de la liste SERVICES et les arrêtent dans l’ordre inverse. Si un service ne démarre pas, SafeKit arrête le module et journalise l’erreur. Vous n’avez pas besoin d’écrire de scripts. Si vous avez besoin d’une séquence de démarrage ou d’arrêt spécifique, vous pouvez personnaliser `start_prim` et `stop_prim` depuis la console web.

### Protéger une application basée sur PostgreSQL {#postgresql-based-application}

Si votre application utilise PostgreSQL, SafeKit peut protéger toute l’application, et pas seulement la base de données :

  * **Services applicatifs :** ajoutez les services de votre application à la liste SERVICES, après les services PostgreSQL. SafeKit les démarre après PostgreSQL, les arrête avant PostgreSQL et les bascule avec la base de données.
  * **Répertoires applicatifs :** ajoutez les répertoires de votre application (fichiers, configuration, documents) aux répertoires répliqués, en plus des répertoires de la base PostgreSQL. SafeKit les réplique de façon synchrone, comme la base de données.
  * **Checkers applicatifs :** ajoutez un checker de processus pour chaque processus de votre application, comme le checker de `pg_ctl.exe` (Windows) ou du service `postgresql` (Linux) du module. Pour un test plus poussé, ajoutez un checker TCP sur le port de votre application, ou un checker personnalisé : un script que vous écrivez pour tester l’application, par exemple avec une requête SQL ou une requête HTTP. Quand un checker détecte une panne, SafeKit redémarre l’application sur le même serveur ou la bascule sur l’autre serveur.

C’est une vraie différence avec les solutions natives de PostgreSQL. La streaming replication et Patroni protègent uniquement PostgreSQL : les serveurs d’application, leurs services et leurs fichiers nécessitent une autre solution de haute disponibilité.

## Déroulement d’un basculement PostgreSQL {#safekit-mirror-cluster}

  1. **Fonctionnement normal :** PostgreSQL s’exécute sur le serveur principal. SafeKit réplique en temps réel chaque écriture dans les répertoires répliqués vers le serveur secondaire.
  2. **Panne :** si le serveur principal s’arrête, le serveur secondaire le détecte (30 secondes par défaut). Si un processus PostgreSQL tombe en panne, SafeKit redémarre d’abord PostgreSQL sur le même serveur.
  3. **Basculement :** le serveur secondaire prend l’adresse IP virtuelle et démarre les services PostgreSQL.
  4. **Reprise :** PostgreSQL démarre et rejoue le journal de transactions (write-ahead log), comme après une coupure de courant. Comme le WAL a été répliqué de façon synchrone, toutes les transactions validées sont présentes.
  5. **Failback :** quand le premier serveur revient, SafeKit resynchronise en arrière-plan uniquement les données modifiées. PostgreSQL continue de fonctionner pendant ce temps.

Le temps de basculement est égal au temps de détection plus le temps de démarrage et de récupération de PostgreSQL.

Pour en savoir plus sur la réplication, les heartbeats et la protection contre le split brain, consultez l’[architecture du cluster mirror](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Haute disponibilité native et SafeKit pour PostgreSQL {#native-postgresql-high-availability-vs-safekit}

PostgreSQL dispose d’options natives de haute disponibilité. Elles sont le bon choix dans certains cas, par exemple pour obtenir des réplicas lisibles, plus de deux nœuds ou un basculement très court de la base de données. **SafeKit** est plus simple quand vous voulez une seule solution à 2 nœuds qui protège la base de données ou l’application avec ses fichiers, avec toutes les éditions et sans stockage partagé.

Solution | Basculement automatique | Infrastructure minimale | Remarques  
---|---|---|---  
PostgreSQL streaming replication | Non : manuel ou avec un outil externe | 2 serveurs | Base de données uniquement  
Patroni | Oui | 2 serveurs de base de données + cluster etcd à 3 nœuds | Base de données uniquement ; plusieurs composants (Patroni, etcd, proxy)  
SafeKit | Oui | 2 serveurs | Bascule toute l’application : la base de données, les autres services applicatifs et leurs répertoires de données ; toutes les éditions  

## Quand SafeKit n’est pas le bon choix pour PostgreSQL {#safekit-ha-limitations}

  * **Vous avez besoin d’un serveur de secours lisible** (hot standby) pour des rapports : utilisez la streaming replication de PostgreSQL. Avec SafeKit, le serveur secondaire est une copie de secours que PostgreSQL n’ouvre pas.
  * **Vous avez besoin de plus de deux nœuds :** utilisez la streaming replication avec Patroni.
  * **Les deux sites sont très éloignés :** la réplication synchrone nécessite une faible latence, en général un temps aller-retour inférieur à 5 ms. En cas de latence élevée, utilisez une réplication asynchrone.
  * **La base de données est très volumineuse :** après une panne, la resynchronisation prend environ 3 heures par To sur un réseau à 1 Gb/s et environ 1 heure par To à 10 Gb/s.

Une alternative est la haute disponibilité au niveau des machines virtuelles avec le module [hyperv.safe](/fr/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) ou [kvm.safe](/fr/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux) : PostgreSQL n’est installé qu’une seule fois, dans une machine virtuelle, et SafeKit réplique et bascule toute la machine virtuelle. Vous n’avez pas à configurer les services, les checkers et les répertoires de PostgreSQL : tout le serveur est protégé tel quel. La bascule est plus longue, car toute la machine virtuelle redémarre.

Consultez toutes les limitations dans le [guide d’installation rapide de PostgreSQL](/fr/quick-install/safekit-quick-installation-guide-with-postgresql/#safekit-ha-limitations).

## FAQ sur la haute disponibilité PostgreSQL {#postgresql-ha-faq}

### Quelles versions de PostgreSQL SafeKit prend-il en charge ? {#postgresql-versions}

SafeKit ne dépend pas de la version de PostgreSQL. Il démarre le service PostgreSQL et réplique son répertoire de données. Vous saisissez le nom du service et le répertoire de données de votre version.

### Ai-je besoin de Patroni, d’etcd ou d’un proxy ? {#postgresql-no-patroni}

Non. SafeKit fournit le basculement, la réplication et l’adresse IP virtuelle avec deux serveurs. Il n’y a ni cluster etcd, ni troisième nœud, ni proxy de connexion à installer.

### Puis-je protéger plusieurs clusters PostgreSQL sur les mêmes serveurs ? {#postgresql-several-clusters}

Oui. Listez le service de chaque cluster dans la liste SERVICES et ajoutez le répertoire de données de chaque cluster aux répertoires répliqués.

### SafeKit peut-il aussi protéger l’application qui utilise PostgreSQL ? {#postgresql-application-protection}

Oui. Consultez [Protéger une application basée sur PostgreSQL](#postgresql-based-application).

## Pages associées {#related-pages}

  * [Guide d’installation rapide : PostgreSQL (postgresql.safe)](/fr/quick-install/safekit-quick-installation-guide-with-postgresql/)
  * [Architecture du cluster mirror : réplication en temps réel et basculement](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Haute disponibilité SQL Server](/fr/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité MySQL](/fr/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité MariaDB](/fr/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Haute disponibilité Firebird](/fr/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité Oracle](/fr/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Toutes les solutions de haute disponibilité SafeKit](/fr/solutions/)

{{%  insert-safekit-4-buttons-fr  %}}