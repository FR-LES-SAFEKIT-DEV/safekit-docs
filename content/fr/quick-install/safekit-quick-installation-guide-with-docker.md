---
title: "Installer SafeKit pour la haute disponibilité Docker (mirror.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-with-docker/"
description: "Guide étape par étape : installez le module SafeKit mirror.safe pour Docker sur Linux, avec réplication des données de conteneur en temps réel et basculement."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour Docker, Limitations de la haute disponibilité SafeKit, Présentation de la solution SafeKit/Docker, Installation de la solution SafeKit/Docker sur Linux (mirror.safe), Configuration pas à pas de la solution SafeKit/Docker, Démonstration de la solution mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--docker-solution, installation-of-the-safekit--docker-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--docker-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 38 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "Haute disponibilité des conteneurs avec SafeKit : conteneurs répliqués en temps réel entre deux serveurs avec basculement automatique"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Installer SafeKit pour la haute disponibilité Docker (mirror.safe) {#install-safekit-for-docker-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guide pas à pas : installez le module SafeKit mirror.safe pour Docker sous Linux, avec réplication en temps réel des données des conteneurs et basculement automatique.

</div>

![Haute disponibilité des conteneurs avec SafeKit : conteneurs répliqués en temps réel entre deux serveurs avec basculement automatique](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Installer SafeKit pour la haute disponibilité Docker (mirror.safe)](/images/fr/safekit-docker-5-1024-install.svg "w:512")

![Cluster Docker actif-actif SafeKit : le conteneur 1 est principal sur le serveur 1 et le conteneur 2 sur le serveur 2, chacun répliqué en temps réel sur l’autre serveur](/images/fr/safekit-docker-active-active-720-720.svg "w:512")

Pour exécuter plusieurs conteneurs dans un cluster actif-actif, déployez le module **mirror.safe** plusieurs fois sous des noms différents, un module par conteneur. Appliquez ce guide d’installation une fois pour chaque module, avec le nom du conteneur, ses répertoires répliqués et sa propre adresse IP virtuelle. Vous pouvez ensuite choisir le serveur principal de chaque module pour répartir la charge entre les deux serveurs.


{{%  insert-safekit-mirror-guide-fr app="Docker" mod="mirror"  %}}
 

## Présentation de la solution SafeKit/Docker {#overview-of-the-safekit--docker-solution}

La solution est décrite ici : **💡 [SafeKit : Logiciel de haute disponibilité et de réplication de données en temps réel Docker](</fr/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)**.

## Installation de la solution SafeKit/Docker sur Linux (mirror.safe) {#installation-of-the-safekit--docker-solution-on-linux-mirrorsafe}

### Prérequis {#prerequisites}

  * L’application Docker que vous souhaitez redémarrer dans SafeKit doit être installée sur 2 nœuds (machines virtuelles ou serveurs physiques).



{{%  insert-safekit-installation-package-linux-fr app="" mod="mirror"  %}}
 

### Exemple 1 avec une application Docker Compose {#example-1-with-a-docker-compose-application}

Avec une application Docker Compose, vous disposez d’un fichier **docker-compose.yml** décrivant l’application et tous ses conteneurs.

  * Tout d’abord, sur les deux serveurs, installez l’application docker compose sans la démarrer : **docker-compose -f docker-compose.yml up --no-start**
  * Sur un serveur, pour chaque volume dans docker-compose.yml, exécutez cette commande : **docker volume inspect volume_name**  
Il renverra les **répertoires hôtes des volumes Docker** (ces chemins ne sont pas indiqués dans docker-compose.yml).  
Vous obtiendrez une liste de chemins tels que **/var/lib/docker/volumes/ <volume_name> /_data**
  * Accédez à la section **de configuration étape par étape** et 
    * Déployez le module **mirror.safe**
    * définir une **adresse IP virtuelle** qui sera commutée en cas de défaillance
    * définir la liste de **/var/lib/docker/volumes/ <volume_name> /_data** comme **répertoires répliqués**
    * à mettre respectivement dans les scripts start_prim et stop_prim : **/usr/local/bin/docker-compose-f docker-compose.yml --no-ansi start** et **/usr/local/bin/docker-compose-f docker-compose.yml --no-ansi stop**


### Exemple 2 avec une application Docker qui démarre un ensemble de conteneurs {#example-2-with-a-docker-application-starting-a-set-of-containers}

Nous supposons ici une application Docker **myappli** qui démarre un ensemble de conteneurs.

  * Tout d’abord, sur les deux serveurs, installez **myappli** sans le démarrer
  * Sur un serveur, répertoriez les volumes utilisés par myapply : **ls /var/lib/docker/volumes**  
Vous obtiendrez ainsi une liste de chemins d’accès tels que **/var/lib/docker/volumes/ <volume_name> /_data**
  * Accédez à la section **de configuration étape par étape** et 
    * Déployez le module **mirror.safe**
    * définir une **adresse IP virtuelle** qui sera commutée en cas de défaillance
    * définir la liste de **/var/lib/docker/volumes/ <volume_name> /_data** comme **répertoires répliqués**
    * à mettre respectivement dans les scripts start_prim et stop_prim : **/.../myappli start** et **/.../myappli stop**


### Exemple 3 avec une image Docker simple {#example-3-with-a-simple-docker-image}

La configuration est présentée sur l’exemple de l’image Docker nginx (serveur web).

  * Création de volumes Docker  
Sur les deux serveurs, créez un volume Docker portant le même nom : **docker volume create replicated_vol**  
Obtenez le chemin d’accès au répertoire où le volume est stocké sur l’hôte : **docker volume inspect replicated_vol**  
(par exemple : **/var/lib/docker/storage/replicated_vol/_data**)
  * Création de conteneurs Docker  
Sur les deux serveurs, créez un conteneur Docker nginx qui se lie au volume précédent : **docker container create --name mynginx -v replicated_vol:/usr/share/nginx/html -p 9011:80 nginx**  
Remplissez le volume avec un fichier index.html : **docker cp index.html mynginx:/usr/share/nginx/html/index.html**
  * Accédez à la section **de configuration étape par étape** et 
    * Déployez le module **mirror.safe**
    * définir une **adresse IP virtuelle** qui sera commutée en cas de défaillance
    * Définir **/var/lib/docker/storage/replicated_vol/_data** comme répertoire répliqué
    * à mettre respectivement dans les scripts start_prim et stop_prim : **docker start mynginx** et **docker stop mynginx**
    * après la configuration SafeKit, testez l’accès à index.html avec **http://vitual-ip:9011**


## Configuration pas à pas de la solution SafeKit/Docker {#step-by-step-configuration-of-the-safekit--docker-solution}


{{%  insert-safekit-82-configuration-fr app="Docker" mod="mirror"  %}}
 

## Démonstration de la solution mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-fr  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}