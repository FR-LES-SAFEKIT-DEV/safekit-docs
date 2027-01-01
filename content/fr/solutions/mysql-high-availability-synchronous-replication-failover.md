---
title: "Haute disponibilité MySQL sans perte de données"
canonical: "https://safekit.eviden.com/fr/solutions/mysql-high-availability-synchronous-replication-failover/"
description: "Haute disponibilité MySQL avec SafeKit : réplication synchrone et basculement automatique sur 2 nœuds pour Community ou Enterprise, sans InnoDB Cluster ni SAN."
category: "solutions"
lang: "fr"
topics: "Ce que SafeKit protège dans un déploiement MySQL, Fonctionnement du module mysql.safe, Déroulement d’un basculement MySQL, Haute disponibilité native et SafeKit pour MySQL, Quand SafeKit n’est pas le bon choix pour MySQL, FAQ sur la haute disponibilité MySQL, Pages associées"
hashpart: "what-safekit-protects-mysql, mysql-safe-module, mysql-failover-sequence, native-mysql-high-availability-vs-safekit, mysql-safekit-limits, mysql-ha-faq, related-pages"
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
schemaMentions: [{"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "MySQL replication", "maker": "Oracle"}]
schemaApplications: ["MySQL"]
---

# Haute disponibilité MySQL sans perte de données {#mysql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protège MySQL avec un cluster mirror à deux serveurs utilisant la réplication synchrone et le basculement automatique, sans stockage partagé.

En cas de panne d’un serveur, SafeKit transfère l’adresse IP virtuelle et redémarre MySQL sur l’autre serveur. La solution fonctionne sous Windows et Linux.

</div>

![Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit pour MySQL : IP virtuelle, basculement automatique, failback automatique et réplication en temps réel](/images/fr/safekit-mysql-1024.svg "w:512")

## Ce que SafeKit protège dans un déploiement MySQL {#what-safekit-protects-mysql}

MySQL est installé sur les deux serveurs, de la même manière. SafeKit ne réplique pas le logiciel MySQL. Il réplique le **répertoire de données MySQL**, qui contient :

  * les **bases de données** et les tablespaces InnoDB,
  * les **redo logs InnoDB** et les **journaux binaires** (binary logs),
  * sous Windows, le fichier de configuration `my.ini`, qui se trouve par défaut dans le même répertoire.

La réplication est synchrone et au niveau octet. Une écriture n’est acquittée que lorsqu’elle est présente sur les deux serveurs. Une transaction validée n’est donc jamais perdue (RPO = 0).

Les clients se connectent à MySQL par une **adresse IP virtuelle**. Après un basculement, ils se reconnectent à la même adresse, sans aucune modification côté client.

<a class="btn-quick-install" href="/fr/quick-install/safekit-quick-installation-guide-with-mysql/">⚡ Guide d’installation rapide : MySQL (mysql.safe) ></a>

## Fonctionnement du module mysql.safe {#mysql-safe-module}

Le module **mysql.safe** est une configuration SafeKit prête à l’emploi pour MySQL. Il existe pour Windows et pour Linux. Vous renseignez quelques valeurs dans la console web SafeKit :

| Paramètre | Windows | Linux |
|---|---|---|
| Services MySQL démarrés par SafeKit (macro SERVICES) | `mysql` par défaut. Saisissez le nom de votre service, par exemple `MySQL80`. | `mysqld` par défaut (famille Red Hat). Sous Debian et Ubuntu, le service est `mysql`. |
| Démarrage au boot | SafeKit passe ces services en **Manuel**. | SafeKit **désactive** le démarrage au boot de ces services. |
| Checker de processus | Surveille `mysqld.exe`. | Surveille `mysqld`. |
| Adresse IP virtuelle | Les clients et les applications s’y connectent, sur le port 3306 par défaut. | Comme sous Windows. |
| Répertoires répliqués | `C:\ProgramData\MySQL\MySQL Server 5.7` par défaut. Modifiez-le selon votre version, par exemple `MySQL Server 8.0`. | `/var/lib/mysql` par défaut. |

Pour redémarrer d’autres services avec MySQL, ajoutez-les à la liste SERVICES.

Les scripts `start_prim` et `stop_prim` du module sont génériques : ils démarrent les services dans l’ordre de la liste SERVICES et les arrêtent dans l’ordre inverse. Si un service ne démarre pas, SafeKit arrête le module et journalise l’erreur. Vous n’avez pas besoin d’écrire de scripts. Si vous avez besoin d’une séquence de démarrage ou d’arrêt spécifique, vous pouvez personnaliser `start_prim` et `stop_prim` depuis la console web.

### Protéger une application basée sur MySQL {#mysql-based-application}

Si votre application utilise MySQL, SafeKit peut protéger toute l’application, et pas seulement la base de données :

  * **Services applicatifs :** ajoutez les services de votre application à la liste SERVICES, après les services MySQL. SafeKit les démarre après MySQL, les arrête avant MySQL et les bascule avec la base de données.
  * **Répertoires applicatifs :** ajoutez les répertoires de votre application (fichiers, configuration, documents) aux répertoires répliqués, en plus des répertoires de la base MySQL. SafeKit les réplique de façon synchrone, comme la base de données.
  * **Checkers applicatifs :** ajoutez un checker de processus pour chaque processus de votre application, comme le checker `mysqld` du module. Pour un test plus poussé, ajoutez un checker TCP sur le port de votre application, ou un checker personnalisé : un script que vous écrivez pour tester l’application, par exemple avec une requête SQL ou une requête HTTP. Quand un checker détecte une panne, SafeKit redémarre l’application sur le même serveur ou la bascule sur l’autre serveur.

C’est une vraie différence avec les solutions natives de MySQL. La réplication MySQL et InnoDB Cluster protègent uniquement MySQL : les serveurs d’application, leurs services et leurs fichiers nécessitent une autre solution de haute disponibilité.

## Déroulement d’un basculement MySQL {#mysql-failover-sequence}

  1. **Fonctionnement normal :** MySQL s’exécute sur le serveur principal. SafeKit réplique en temps réel chaque écriture dans les répertoires répliqués vers le serveur secondaire.
  2. **Panne :** si le serveur principal s’arrête, le serveur secondaire le détecte (30 secondes par défaut). Si un processus MySQL tombe en panne, SafeKit redémarre d’abord MySQL sur le même serveur.
  3. **Basculement :** le serveur secondaire prend l’adresse IP virtuelle et démarre les services MySQL.
  4. **Reprise :** MySQL démarre et InnoDB effectue sa récupération après panne normale à partir des redo logs. Comme les redo logs ont été répliqués de façon synchrone, toutes les transactions validées sont présentes.
  5. **Failback :** quand le premier serveur revient, SafeKit resynchronise en arrière-plan uniquement les données modifiées. MySQL continue de fonctionner pendant ce temps.

Le temps de basculement est égal au temps de détection plus le temps de démarrage et de récupération de MySQL.

Pour en savoir plus sur la réplication, les heartbeats et la protection contre le split brain, consultez l’[architecture du cluster mirror](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Haute disponibilité native et SafeKit pour MySQL {#native-mysql-high-availability-vs-safekit}

MySQL dispose d’options natives de haute disponibilité. Elles sont le bon choix dans certains cas, par exemple pour obtenir des réplicas lisibles, plus de deux nœuds ou un basculement très court de la base de données. **SafeKit** est plus simple quand vous voulez une seule solution à 2 nœuds qui protège la base de données ou l’application avec ses fichiers, avec toutes les éditions et sans stockage partagé.

Solution | Basculement automatique | Infrastructure minimale | Remarques  
---|---|---|---  
MySQL replication | Non : manuel ou avec un outil externe | 2 serveurs | Base de données uniquement  
MySQL InnoDB Cluster | Oui | 3 serveurs | Base de données uniquement  
SafeKit | Oui | 2 serveurs | Bascule toute l’application : la base de données, les autres services applicatifs et leurs répertoires de données ; toutes les éditions  

## Quand SafeKit n’est pas le bon choix pour MySQL {#mysql-safekit-limits}

  * **Vous avez besoin de réplicas en lecture** pour répartir la charge de lecture : utilisez la réplication MySQL. Avec SafeKit, le serveur secondaire est une copie de secours que MySQL n’ouvre pas.
  * **Vous avez besoin de plus de deux nœuds ou d’écritures multi-primaires :** utilisez MySQL InnoDB Cluster.
  * **Les deux sites sont très éloignés :** la réplication synchrone nécessite une faible latence, en général un temps aller-retour inférieur à 5 ms. En cas de latence élevée, utilisez une réplication asynchrone.
  * **La base de données est très volumineuse :** après une panne, la resynchronisation prend environ 3 heures par To sur un réseau à 1 Gb/s et environ 1 heure par To à 10 Gb/s.

Si vous utilisez MySQL Enterprise Edition, vérifiez les conditions de licence d’Oracle pour le serveur secondaire. Une alternative est la haute disponibilité au niveau des machines virtuelles avec le module [hyperv.safe](/fr/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) ou [kvm.safe](/fr/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux) : MySQL n’est installé qu’une seule fois, dans une machine virtuelle, et SafeKit réplique et bascule toute la machine virtuelle. Vous n’avez pas à configurer les services, les checkers et les répertoires de MySQL : tout le serveur est protégé tel quel. La bascule est plus longue, car toute la machine virtuelle redémarre.

Consultez toutes les limitations dans le [guide d’installation rapide de MySQL](/fr/quick-install/safekit-quick-installation-guide-with-mysql/#safekit-ha-limitations).

## FAQ sur la haute disponibilité MySQL {#mysql-ha-faq}

### SafeKit fonctionne-t-il avec MySQL Community Edition ? {#mysql-community}

Oui. SafeKit réplique les fichiers des bases de données. Il fonctionne donc avec MySQL Community Edition et MySQL Enterprise Edition.

### Ai-je besoin d’un troisième serveur ? {#mysql-no-third-server}

Non. InnoDB Cluster nécessite au moins trois serveurs. SafeKit nécessite deux serveurs, sans témoin.

### SafeKit fonctionne-t-il aussi avec MariaDB ? {#mysql-mariadb}

Oui. Le même module mysql.safe protège MariaDB. Consultez [Haute disponibilité MariaDB](/fr/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/).

### SafeKit peut-il aussi protéger l’application qui utilise MySQL ? {#mysql-application-protection}

Oui. Consultez [Protéger une application basée sur MySQL](#mysql-based-application).

## Pages associées {#related-pages}

  * [Guide d’installation rapide : MySQL (mysql.safe)](/fr/quick-install/safekit-quick-installation-guide-with-mysql/)
  * [Architecture du cluster mirror : réplication en temps réel et basculement](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Haute disponibilité SQL Server](/fr/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité PostgreSQL](/fr/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité MariaDB](/fr/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Haute disponibilité Firebird](/fr/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité Oracle](/fr/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Toutes les solutions de haute disponibilité SafeKit](/fr/solutions/)

Oracle et MySQL sont des marques déposées d’Oracle et/ou de ses filiales.

{{%  insert-safekit-4-buttons-fr  %}}