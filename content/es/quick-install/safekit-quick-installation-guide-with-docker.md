---
title: "Instalar SafeKit: alta disponibilidad de Docker (mirror.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-with-docker/"
description: "Guía paso a paso: instale el módulo SafeKit mirror.safe para Docker en Linux, con replicación de datos de contenedores en tiempo real y conmutación por error."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para Docker, Limitaciones de la alta disponibilidad de SafeKit, Descripción general de la solución SafeKit/Docker, Instalación de la solución SafeKit/Docker en Linux (mirror.safe), Configuración paso a paso de la solución SafeKit/Docker, Demostración de la solución mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--docker-solution, installation-of-the-safekit--docker-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--docker-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "Alta disponibilidad de contenedores con SafeKit: contenedores replicados en tiempo real entre dos servidores con conmutación automática"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Instalar SafeKit: alta disponibilidad de Docker (mirror.safe) {#install-safekit-for-docker-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guía paso a paso: instale el módulo SafeKit mirror.safe para Docker en Linux, con replicación en tiempo real de los datos de contenedores y conmutación por error automática.

</div>

![Alta disponibilidad de contenedores con SafeKit: contenedores replicados en tiempo real entre dos servidores con conmutación automática](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Instalar SafeKit: alta disponibilidad de Docker (mirror.safe)](/images/es/safekit-docker-5-1024-install.svg "w:512")

Para ejecutar varios contenedores en un clúster activo-activo, despliegue el módulo **mirror.safe** varias veces con nombres diferentes, un módulo por contenedor. Aplique esta guía de instalación una vez para cada módulo, con el nombre del contenedor, sus directorios replicados y su propia dirección IP virtual. Después puede elegir el servidor primario de cada módulo para repartir la carga entre los dos servidores.

![Clúster Docker activo-activo de SafeKit: el contenedor 1 es primario en el servidor 1 y el contenedor 2 en el servidor 2, cada uno replicado en tiempo real en el otro servidor](/images/es/safekit-docker-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-es app="Docker" mod="mirror"  %}}
 

## Descripción general de la solución SafeKit/Docker {#overview-of-the-safekit--docker-solution}

La solución se describe aquí: **💡 [SafeKit: Software de alta disponibilidad y replicación de datos en tiempo real Docker](</es/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)**.

## Instalación de la solución SafeKit/Docker en Linux (mirror.safe) {#installation-of-the-safekit--docker-solution-on-linux-mirrorsafe}

### Requisitos previos {#prerequisites}

  * Necesita la aplicación Docker que desea reiniciar en SafeKit instalada en 2 nodos (máquinas virtuales o servidores físicos).



{{%  insert-safekit-installation-package-linux-es app="" mod="mirror"  %}}
 

### Ejemplo 1 con una aplicación Docker Compose {#example-1-with-a-docker-compose-application}

Con una aplicación Docker Compose, tienes un archivo **docker-compose.yml** que describe la aplicación y todos sus contenedores.

  * Primero, en ambos servidores, instale la aplicación docker compose sin iniciarla: **docker-compose -f docker-compose.yml up --no-start**
  * En un servidor, para cada volumen en docker-compose.yml, ejecute este comando: **docker volume inspect nombre_volumen**  
Devolverá los **directorios del host de los volúmenes de Docker** (estas rutas no se especifican en docker-compose.yml).  
Recibirá una lista de rutas como **/var/lib/docker/volumes/ <volume_name> /_data**
  * Vaya a la sección **de configuración paso a paso** y 
    * Implemente el módulo **mirror.safe**
    * establezca una **dirección IP virtual** que se conmutará en caso de fallo
    * establecer la lista de **/var/lib/docker/volumes/ <volume_name> /_data** como **directorios replicados**
    * colocar respectivamente en los scripts start_prim y stop_prim: **/usr/local/bin/docker-compose-f docker-compose.yml --no-ansi start** y **/usr/local/bin/docker-compose-f docker-compose.yml --no-ansi stop**


### Ejemplo 2 con una aplicación Docker que inicia un conjunto de contenedores {#example-2-with-a-docker-application-starting-a-set-of-containers}

Aquí suponemos una aplicación Docker **myappli**, que inicia un conjunto de contenedores.

  * Primero, en ambos servidores, instale **myappli** sin iniciarlo
  * En un servidor, enumere los volúmenes utilizados por myapply: **ls /var/lib/docker/volumes**  
De este modo, obtendrá una lista de rutas como **/var/lib/docker/volumes/ <volume_name> /_data**
  * Vaya a la sección **de configuración paso a paso** y 
    * Implemente el módulo **mirror.safe**
    * establezca una **dirección IP virtual** que se conmutará en caso de fallo
    * establecer la lista de **/var/lib/docker/volumes/ <volume_name> /_data** como **directorios replicados**
    * colocar respectivamente en los scripts start_prim y stop_prim: **/.../myappli start** y **/.../myappli stop**


### Ejemplo 3 con una imagen Docker sencilla {#example-3-with-a-simple-docker-image}

La configuración se presenta en el ejemplo de la imagen Docker de nginx (servidor web).

  * Creación de volúmenes Docker  
En ambos servidores, cree un volumen de Docker con el mismo nombre: **docker volume create replicated_vol**  
Obtenga la ruta del directorio donde se almacena el volumen en el host: **docker volume inspect replicated_vol**  
(por ejemplo: **/var/lib/docker/storage/replicated_vol/_data**)
  * Creación de contenedores Docker  
En ambos servidores, cree un contenedor docker de nginx que se vincule al volumen anterior: **docker container create --name mynginx -v replicated_vol:/usr/share/nginx/html -p 9011:80 nginx**  
Rellene el volumen con algún archivo index.html: **docker cp index.html mynginx:/usr/share/nginx/html/index.html**
  * Vaya a la sección **de configuración paso a paso** y 
    * Implemente el módulo **mirror.safe**
    * establezca una **dirección IP virtual** que se conmutará en caso de fallo
    * establecer **/var/lib/docker/storage/replicated_vol/_data** como un directorio replicado
    * colocar respectivamente en los scripts start_prim y stop_prim: **docker start mynginx** y **docker stop mynginx**
    * Después de la configuración SafeKit, pruebe el acceso a index.html con **http://vitual-ip:9011**


## Configuración paso a paso de la solución SafeKit/Docker {#step-by-step-configuration-of-the-safekit--docker-solution}


{{%  insert-safekit-82-configuration-es app="Docker" mod="mirror"  %}}
 

## Demostración de la solución mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}