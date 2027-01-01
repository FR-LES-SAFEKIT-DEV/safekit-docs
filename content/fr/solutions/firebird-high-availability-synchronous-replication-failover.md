---
title: "Haute disponibilité Firebird sans perte de données"
canonical: "https://safekit.eviden.com/fr/solutions/firebird-high-availability-synchronous-replication-failover/"
description: "Haute disponibilité Firebird avec SafeKit : réplication synchrone sur 2 nœuds et basculement automatique du serveur et de ses bases sous Windows ou Linux, sans SAN."
category: "solutions"
lang: "fr"
topics: "Ce que SafeKit protège dans un déploiement Firebird, Fonctionnement du module firebird.safe, Déroulement d’un basculement Firebird, Haute disponibilité native et SafeKit pour Firebird, Quand SafeKit n’est pas le bon choix pour Firebird, FAQ sur la haute disponibilité Firebird, Pages associées"
hashpart: "what-safekit-protects-firebird, firebird-safe-module, firebird-failover-sequence, native-firebird-high-availability-vs-safekit, firebird-safekit-limits, firebird-ha-faq, related-pages"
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
schemaMentions: [{"name": "Firebird", "maker": "Firebird Project"}, {"name": "Firebird replication", "maker": "Firebird Project"}]
schemaApplications: ["Firebird"]
---

# Haute disponibilité Firebird sans perte de données {#firebird-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protège Firebird avec un cluster mirror à deux serveurs utilisant la réplication synchrone et le basculement automatique, sans stockage partagé.

En cas de panne d’un serveur, SafeKit transfère l’adresse IP virtuelle et redémarre Firebird sur l’autre serveur. La solution fonctionne sous Windows et Linux.

</div>

![Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit pour Firebird : IP virtuelle, basculement automatique, failback automatique et réplication en temps réel](/images/fr/safekit-firebird-1024.svg "w:512")

## Ce que SafeKit protège dans un déploiement Firebird {#what-safekit-protects-firebird}

Firebird est installé sur les deux serveurs, de la même manière. SafeKit ne réplique pas le logiciel Firebird. Il réplique les répertoires qui contiennent :

  * vos **fichiers de base de données** (`.fdb`),
  * les fichiers de configuration que vous modifiez, par exemple `databases.conf`, si vous ajoutez leur répertoire.

Une base de données Firebird est un fichier unique qui change à chaque écriture. SafeKit réplique chaque écriture de façon synchrone, au niveau octet.

La réplication est synchrone et au niveau octet. Une écriture n’est acquittée que lorsqu’elle est présente sur les deux serveurs. Une transaction validée n’est donc jamais perdue (RPO = 0).

Les clients se connectent à Firebird par une **adresse IP virtuelle**. Après un basculement, ils se reconnectent à la même adresse, sans aucune modification côté client.

<a class="btn-quick-install" href="/fr/quick-install/safekit-quick-installation-guide-with-firebird/">⚡ Guide d’installation rapide : Firebird (firebird.safe) ></a>

## Fonctionnement du module firebird.safe {#firebird-safe-module}

Le module **firebird.safe** est une configuration SafeKit prête à l’emploi pour Firebird. Il existe pour Windows et pour Linux. Vous renseignez quelques valeurs dans la console web SafeKit :

| Paramètre | Windows | Linux |
|---|---|---|
| Services Firebird démarrés par SafeKit (macro SERVICES) | `Firebird Server - DefaultInstance` par défaut. | `firebird` par défaut. Saisissez le nom de votre service systemd s’il est différent. |
| Démarrage au boot | SafeKit passe ces services en **Manuel**. | SafeKit **désactive** le démarrage au boot de ces services. |
| Checker de processus | Surveille `firebird.exe`. | Surveille `firebird`. |
| Adresse IP virtuelle | Les clients et les applications s’y connectent, sur le port 3050 par défaut. | Comme sous Windows. |
| Répertoires répliqués | Par défaut, le répertoire de la base d’exemple de Firebird 3.0 (`C:\Program Files\Firebird\Firebird_3_0\examples\empbuild`). Remplacez-le par les répertoires de vos bases de données. | `/opt/firebird/examples/empbuild` par défaut. Remplacez-le par les répertoires de vos bases de données. |

Pour redémarrer d’autres services avec Firebird, ajoutez-les à la liste SERVICES.

Les scripts `start_prim` et `stop_prim` du module sont génériques : ils démarrent les services dans l’ordre de la liste SERVICES et les arrêtent dans l’ordre inverse. Si un service ne démarre pas, SafeKit arrête le module et journalise l’erreur. Vous n’avez pas besoin d’écrire de scripts. Si vous avez besoin d’une séquence de démarrage ou d’arrêt spécifique, vous pouvez personnaliser `start_prim` et `stop_prim` depuis la console web.

### Protéger une application basée sur Firebird {#firebird-based-application}

Si votre application utilise Firebird, SafeKit peut protéger toute l’application, et pas seulement la base de données :

  * **Services applicatifs :** ajoutez les services de votre application à la liste SERVICES, après les services Firebird. SafeKit les démarre après Firebird, les arrête avant Firebird et les bascule avec la base de données.
  * **Répertoires applicatifs :** ajoutez les répertoires de votre application (fichiers, configuration, documents) aux répertoires répliqués, en plus des répertoires de la base Firebird. SafeKit les réplique de façon synchrone, comme la base de données.
  * **Checkers applicatifs :** ajoutez un checker de processus pour chaque processus de votre application, comme le checker `firebird` du module. Pour un test plus poussé, ajoutez un checker TCP sur le port de votre application, ou un checker personnalisé : un script que vous écrivez pour tester l’application, par exemple avec une requête SQL ou une requête HTTP. Quand un checker détecte une panne, SafeKit redémarre l’application sur le même serveur ou la bascule sur l’autre serveur.

C’est une vraie différence avec les solutions natives de Firebird. La réplication Firebird protège uniquement la base de données, et elle n’offre pas de basculement automatique : les serveurs d’application, leurs services et leurs fichiers nécessitent une autre solution de haute disponibilité.

## Déroulement d’un basculement Firebird {#firebird-failover-sequence}

  1. **Fonctionnement normal :** Firebird s’exécute sur le serveur principal. SafeKit réplique en temps réel chaque écriture dans les répertoires répliqués vers le serveur secondaire.
  2. **Panne :** si le serveur principal s’arrête, le serveur secondaire le détecte (30 secondes par défaut). Si un processus Firebird tombe en panne, SafeKit redémarre d’abord Firebird sur le même serveur.
  3. **Basculement :** le serveur secondaire prend l’adresse IP virtuelle et démarre les services Firebird.
  4. **Reprise :** Firebird démarre et ouvre les bases de données. Comme chaque écriture a été répliquée de façon synchrone, toutes les transactions validées sont présentes.
  5. **Failback :** quand le premier serveur revient, SafeKit resynchronise en arrière-plan uniquement les données modifiées. Firebird continue de fonctionner pendant ce temps.

Le temps de basculement est égal au temps de détection plus le temps de démarrage et de récupération de Firebird.

Pour en savoir plus sur la réplication, les heartbeats et la protection contre le split brain, consultez l’[architecture du cluster mirror](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Haute disponibilité native et SafeKit pour Firebird {#native-firebird-high-availability-vs-safekit}

Firebird dispose d’options natives de haute disponibilité. Elles sont le bon choix dans certains cas, par exemple pour obtenir des réplicas lisibles, plus de deux nœuds ou un basculement très court de la base de données. **SafeKit** est plus simple quand vous voulez une seule solution à 2 nœuds qui protège la base de données ou l’application avec ses fichiers, avec toutes les éditions et sans stockage partagé.

Solution | Basculement automatique | Infrastructure minimale | Remarques  
---|---|---|---  
Firebird replication | Non : manuel ou avec un outil externe | 2 serveurs | Base de données uniquement ; synchrone ou asynchrone (Firebird 4 et versions ultérieures)  
SafeKit | Oui | 2 serveurs | Bascule toute l’application : la base de données, les autres services applicatifs et leurs répertoires de données ; toutes les éditions  

## Quand SafeKit n’est pas le bon choix pour Firebird {#firebird-safekit-limits}

  * **Les deux sites sont très éloignés :** la réplication synchrone nécessite une faible latence, en général un temps aller-retour inférieur à 5 ms. En cas de latence élevée, utilisez une réplication asynchrone.
  * **La base de données est très volumineuse :** après une panne, la resynchronisation prend environ 3 heures par To sur un réseau à 1 Gb/s et environ 1 heure par To à 10 Gb/s.

Une alternative est la haute disponibilité au niveau des machines virtuelles avec le module [hyperv.safe](/fr/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) ou [kvm.safe](/fr/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux) : Firebird n’est installé qu’une seule fois, dans une machine virtuelle, et SafeKit réplique et bascule toute la machine virtuelle. Vous n’avez pas à configurer les services, les checkers et les répertoires de Firebird : tout le serveur est protégé tel quel. La bascule est plus longue, car toute la machine virtuelle redémarre.

Consultez toutes les limitations dans le [guide d’installation rapide de Firebird](/fr/quick-install/safekit-quick-installation-guide-with-firebird/#safekit-ha-limitations).

## FAQ sur la haute disponibilité Firebird {#firebird-ha-faq}

### Quelles versions de Firebird SafeKit prend-il en charge ? {#firebird-versions}

SafeKit ne dépend pas de la version de Firebird. Il démarre le service Firebird et réplique les fichiers des bases de données. Les valeurs par défaut du module correspondent à Firebird 3.0 : modifiez le nom du service et les répertoires selon votre version.

### La réplication Firebird offre-t-elle un basculement automatique ? {#firebird-native-failover}

Non. Firebird 4 et les versions ultérieures répliquent la base de données, mais le passage sur le réplica est manuel ou nécessite un outil externe. SafeKit ajoute le basculement automatique, l’adresse IP virtuelle et la réplication de l’application.

### SafeKit peut-il aussi protéger l’application qui utilise Firebird ? {#firebird-application-protection}

Oui. Consultez [Protéger une application basée sur Firebird](#firebird-based-application).

## Pages associées {#related-pages}

  * [Guide d’installation rapide : Firebird (firebird.safe)](/fr/quick-install/safekit-quick-installation-guide-with-firebird/)
  * [Architecture du cluster mirror : réplication en temps réel et basculement](/fr/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Haute disponibilité SQL Server](/fr/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité PostgreSQL](/fr/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité MySQL](/fr/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Haute disponibilité MariaDB](/fr/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Haute disponibilité Oracle](/fr/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Toutes les solutions de haute disponibilité SafeKit](/fr/solutions/)

{{%  insert-safekit-4-buttons-fr  %}}