---
title: "Haute disponibilité SQL Server sans perte de données"
canonical: "https://safekit.eviden.com/fr/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "Haute disponibilité SQL Server avec SafeKit : réplication synchrone et basculement automatique sur 2 nœuds, toutes éditions dont Express et Standard, sans SAN."
category: "solutions"
lang: "fr"
topics: "Ce que SafeKit protège dans un déploiement SQL Server, Fonctionnement du module sqlserver.safe, Déroulement d’un basculement SQL Server, Haute disponibilité native et SafeKit pour SQL Server, Quand SafeKit n’est pas le bon choix pour SQL Server, FAQ sur la haute disponibilité SQL Server, Pages associées"
hashpart: "what-safekit-protects-sqlserver, sqlserver-safe-module, sqlserver-failover-sequence, native-sqlserver-high-availability-vs-safekit, sqlserver-safekit-limits, sqlserver-ha-faq, related-pages"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "SQL Server Basic availability groups", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# Haute disponibilité SQL Server sans perte de données {#sql-server-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protège Microsoft SQL Server avec un cluster mirror à deux serveurs utilisant la réplication synchrone et le basculement automatique, sans stockage partagé.

En cas de panne d’un serveur, SafeKit transfère l’adresse IP virtuelle et redémarre SQL Server sur l’autre serveur. La solution fonctionne avec toutes les éditions de SQL Server.

</div>

![Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit pour Microsoft SQL Server : IP virtuelle, basculement automatique, failback automatique et réplication en temps réel](/images/fr/safekit-sql-server-6-1024.svg "w:512")

## Ce que SafeKit protège dans un déploiement SQL Server {#what-safekit-protects-sqlserver}

SQL Server est installé sur les deux serveurs, de la même manière. SafeKit ne réplique pas le logiciel SQL Server. Il réplique uniquement les répertoires qui changent pendant que SQL Server fonctionne :

  * les **fichiers de données** (`.mdf`, `.ndf`) de vos bases de données,
  * les **fichiers journaux de transactions** (`.ldf`),
  * les **bases de données système** (`master`, `msdb`, `model`), afin que les connexions (logins), les travaux SQL Server Agent et les paramètres soient aussi présents sur l’autre serveur.

La réplication est synchrone et au niveau octet. Une écriture n’est acquittée que lorsqu’elle est présente sur les deux serveurs. Une transaction validée n’est donc jamais perdue (RPO = 0).

Les clients se connectent à SQL Server par une **adresse IP virtuelle**. Après un basculement, ils se reconnectent à la même adresse, sans aucune modification côté client.

<a class="btn-quick-install" href="/fr/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/">⚡ Guide d’installation rapide : SQL Server (sqlserver.safe) ></a>

## Fonctionnement du module sqlserver.safe {#sqlserver-safe-module}

Le module **sqlserver.safe** est une configuration SafeKit prête à l’emploi pour Microsoft SQL Server sous Windows. Vous renseignez quelques valeurs dans la console web SafeKit :

| Paramètre | Valeur dans sqlserver.safe |
|---|---|
| Services SQL Server démarrés par SafeKit (macro SERVICES) | `MSSQLServer` par défaut, pour l’instance par défaut. Pour une instance nommée, saisissez `MSSQL$<instance>`. |
| Démarrage au boot | SafeKit passe ces services en **Manuel**. |
| Checker de processus | Surveille `sqlservr.exe`. S’il s’arrête, SafeKit redémarre SQL Server. |
| Adresse IP virtuelle | Les clients et les applications s’y connectent, par exemple sur le port 1433 pour l’instance par défaut. |
| Répertoires répliqués | Par défaut, les répertoires `DATA` et `Log` d’une instance par défaut de SQL Server 2022 (`C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` et `...\MSSQL\Log`). Modifiez-les selon votre version, votre instance et les répertoires de vos bases de données. |

Pour redémarrer d’autres services avec SQL Server, par exemple SQL Server Agent (`SQLSERVERAGENT`, ou `SQLAgent$<instance>` pour une instance nommée), ajoutez-les à la liste SERVICES.

Les scripts `start_prim` et `stop_prim` du module sont génériques : ils démarrent les services dans l’ordre de la liste SERVICES et les arrêtent dans l’ordre inverse. Si un service ne démarre pas, SafeKit arrête le module et journalise l’erreur. Vous n’avez pas besoin d’écrire de scripts. Si vous avez besoin d’une séquence de démarrage ou d’arrêt spécifique, vous pouvez personnaliser `start_prim` et `stop_prim` depuis la console web.

### Protéger une application basée sur SQL Server {#sqlserver-based-application}

Si votre application utilise SQL Server, SafeKit peut protéger toute l’application, et pas seulement la base de données :

  * **Services applicatifs :** ajoutez les services de votre application à la liste SERVICES, après les services SQL Server. SafeKit les démarre après SQL Server, les arrête avant SQL Server et les bascule avec la base de données.
  * **Répertoires applicatifs :** ajoutez les répertoires de votre application (fichiers, configuration, documents) aux répertoires répliqués, en plus des répertoires de la base SQL Server. SafeKit les réplique de façon synchrone, comme la base de données.
  * **Checkers applicatifs :** ajoutez un checker de processus pour chaque processus de votre application, comme le checker `sqlservr.exe` du module. Pour un test plus poussé, ajoutez un checker TCP sur le port de votre application, ou un checker personnalisé : un script que vous écrivez pour tester l’application, par exemple avec une requête SQL ou une requête HTTP. Quand un checker détecte une panne, SafeKit redémarre l’application sur le même serveur ou la bascule sur l’autre serveur.

C’est une vraie différence avec les solutions natives de SQL Server. Les groupes de disponibilité Always On et les instances de cluster de basculement protègent uniquement SQL Server : les serveurs d’application, leurs services et leurs fichiers nécessitent une autre solution de haute disponibilité.

## Déroulement d’un basculement SQL Server {#sqlserver-failover-sequence}

  1. **Fonctionnement normal :** SQL Server s’exécute sur le serveur principal. SafeKit réplique en temps réel chaque écriture dans les répertoires répliqués vers le serveur secondaire.
  2. **Panne :** si le serveur principal s’arrête, le serveur secondaire le détecte (30 secondes par défaut). Si un processus SQL Server tombe en panne, SafeKit redémarre d’abord SQL Server sur le même serveur.
  3. **Basculement :** le serveur secondaire prend l’adresse IP virtuelle et démarre les services SQL Server.
  4. **Reprise :** SQL Server démarre et effectue sa récupération après panne normale à partir des journaux de transactions. Comme les journaux ont été répliqués de façon synchrone, toutes les transactions validées sont présentes.
  5. **Failback :** quand le premier serveur revient, SafeKit resynchronise en arrière-plan uniquement les données modifiées. SQL Server continue de fonctionner pendant ce temps.

Le temps de basculement est égal au temps de détection plus le temps de démarrage et de récupération de SQL Server.

Pour en savoir plus sur la réplication, les heartbeats et la protection contre le split brain, consultez l’[architecture du cluster mirror](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Haute disponibilité native et SafeKit pour SQL Server {#native-sqlserver-high-availability-vs-safekit}

SQL Server dispose d’options natives de haute disponibilité. Elles sont le bon choix dans certains cas, par exemple pour obtenir des réplicas lisibles, plus de deux nœuds ou un basculement très court de la base de données. **SafeKit** est plus simple quand vous voulez une seule solution à 2 nœuds qui protège la base de données ou l’application avec ses fichiers, avec toutes les éditions et sans stockage partagé.

Solution | Basculement automatique | Infrastructure minimale | Remarques  
---|---|---|---  
SQL Server Always On availability groups | Oui | 2 serveurs + témoin de quorum | Enterprise Edition (groupes de disponibilité de base en Standard Edition : une base par groupe)  
SQL Server Always On failover cluster instances | Oui | 2 serveurs + témoin de quorum | Stockage partagé  
SafeKit | Oui | 2 serveurs | Bascule toute l’application : la base de données, les autres services applicatifs et leurs répertoires de données ; toutes les éditions  

En savoir plus : [SafeKit, une alternative à Always On pour SQL Server Express et Standard](</fr/best-practises/alternative-always-on-sql-server-express-standard-editions/>).

## Quand SafeKit n’est pas le bon choix pour SQL Server {#sqlserver-safekit-limits}

  * **Vous avez besoin d’un secondaire lisible** pour des rapports ou des sauvegardes : utilisez les groupes de disponibilité Always On (Enterprise Edition).
  * **Vous avez besoin de plus de deux nœuds :** utilisez les groupes de disponibilité Always On ou une instance de cluster de basculement.
  * **Les deux sites sont très éloignés :** la réplication synchrone nécessite une faible latence, en général un temps aller-retour inférieur à 5 ms. En cas de latence élevée, utilisez une réplication asynchrone.
  * **La base de données est très volumineuse :** après une panne, la resynchronisation prend environ 3 heures par To sur un réseau à 1 Gb/s et environ 1 heure par To à 10 Gb/s.

Vérifiez les conditions de licence de Microsoft pour le serveur secondaire. Une alternative est la haute disponibilité au niveau des machines virtuelles avec le module [hyperv.safe](/fr/solutions/hyper-v-replication-automatic-failover-load-balancing/) : SQL Server n’est installé qu’une seule fois, dans une machine virtuelle, et SafeKit réplique et bascule toute la machine virtuelle. La bascule est plus longue, car toute la machine virtuelle redémarre.

Consultez toutes les limitations dans le [guide d’installation rapide de SQL Server](/fr/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/#safekit-ha-limitations).

## FAQ sur la haute disponibilité SQL Server {#sqlserver-ha-faq}

### SafeKit fonctionne-t-il avec SQL Server Express et Standard ? {#sqlserver-express-standard}

Oui. SafeKit réplique les fichiers des bases de données. Il fonctionne donc avec toutes les éditions de SQL Server, y compris Express. Les groupes de disponibilité Always On avec plusieurs bases de données et des secondaires lisibles exigent l’Enterprise Edition. Consultez aussi [SafeKit, une alternative à Always On pour SQL Server Express et Standard](/fr/best-practises/alternative-always-on-sql-server-express-standard-editions/).

### Puis-je protéger une instance nommée ou plusieurs instances ? {#sqlserver-named-instances}

Oui. Saisissez le service de chaque instance (`MSSQL$<instance>`) dans la liste SERVICES et ajoutez les répertoires de chaque instance aux répertoires répliqués.

### Les travaux SQL Server Agent et les connexions basculent-ils ? {#sqlserver-agent-logins}

Oui, si les bases de données système sont dans les répertoires répliqués. Ajoutez le service SQL Server Agent à la liste SERVICES pour que les travaux s’exécutent sur le nouveau serveur principal.

### Ai-je besoin d’Active Directory ou d’un cluster de basculement Windows ? {#sqlserver-no-ad}

Non. SafeKit n’utilise pas Windows Server Failover Clustering et ne nécessite ni domaine, ni témoin de quorum, ni stockage partagé.

### SafeKit peut-il protéger SQL Server sous Linux ? {#sqlserver-linux}

Oui. Le module sqlserver.safe est destiné à Windows. Sous Linux, partez du module générique **mirror.safe** : saisissez le service `mssql-server` dans la liste SERVICES, ajoutez un checker sur le processus `sqlservr` et répliquez le répertoire `/var/opt/mssql`, qui contient les bases de données et leurs journaux.

### SafeKit peut-il aussi protéger l’application qui utilise SQL Server ? {#sqlserver-application-protection}

Oui. Consultez [Protéger une application basée sur SQL Server](#sqlserver-based-application).

## Pages associées {#related-pages}

  * [Guide d’installation rapide : SQL Server (sqlserver.safe)](/fr/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
  * [Architecture du cluster mirror : réplication en temps réel et basculement](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Haute disponibilité PostgreSQL](/fr/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité MySQL](/fr/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité MariaDB](/fr/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Haute disponibilité Firebird](/fr/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité Oracle](/fr/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Toutes les solutions de haute disponibilité SafeKit](/fr/solutions/)

Microsoft et SQL Server sont des marques du groupe Microsoft.

{{%  insert-safekit-4-buttons-fr  %}}