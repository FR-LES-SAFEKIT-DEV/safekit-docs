---
title: "Instalar SafeKit: alta disponibilidad de Podman (mirror.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-with-podman/"
description: "Guía paso a paso: instale el módulo SafeKit mirror.safe para Podman en Linux, con replicación de datos de contenedores en tiempo real y conmutación por error."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para Podman, Limitaciones de la alta disponibilidad de SafeKit, Descripción general de la solución SafeKit/Podman, Instalación de la solución SafeKit/Podman en Linux (mirror.safe), Configuración paso a paso de la solución SafeKit/Podman, Demostración de la solución mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--podman-solution, installation-of-the-safekit--podman-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--podman-solution, demonstration-of-the-safekit-mirror-solution"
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

# Instalar SafeKit: alta disponibilidad de Podman (mirror.safe) {#install-safekit-for-podman-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guía paso a paso: instale el módulo SafeKit mirror.safe para Podman en Linux, con replicación en tiempo real de los datos de contenedores y conmutación por error automática.

</div>

![Alta disponibilidad de contenedores con SafeKit: contenedores replicados en tiempo real entre dos servidores con conmutación automática](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Instalar SafeKit: alta disponibilidad de Podman (mirror.safe)](/images/es/safekit-podman-5-1024-install.svg "w:512")

Para ejecutar varios contenedores en un clúster activo-activo, despliegue el módulo **mirror.safe** varias veces con nombres diferentes, un módulo por contenedor. Aplique esta guía de instalación una vez para cada módulo, con el nombre del contenedor, sus directorios replicados y su propia dirección IP virtual. Después puede elegir el servidor primario de cada módulo para repartir la carga entre los dos servidores.

![Clúster Podman activo-activo de SafeKit: el contenedor 1 es primario en el servidor 1 y el contenedor 2 en el servidor 2, cada uno replicado en tiempo real en el otro servidor](/images/es/safekit-podman-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-es app="Podman" mod="mirror"  %}}
 

## Descripción general de la solución SafeKit/Podman {#overview-of-the-safekit--podman-solution}

La solución se describe aquí: **💡 [SafeKit: Software de alta disponibilidad y replicación de datos en tiempo real Podman](</es/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)**.

## Instalación de la solución SafeKit/Podman en Linux (mirror.safe) {#installation-of-the-safekit--podman-solution-on-linux-mirrorsafe}

### Requisitos previos {#prerequisites}

  * Necesita la aplicación Podman que desea reiniciar en SafeKit instalada en 2 nodos (máquinas virtuales o servidores físicos).



{{%  insert-safekit-installation-package-linux-es app="" mod="mirror"  %}}
 

### Ejemplo con una imagen de contenedor sencilla {#example-with-a-simple-container-image}

En este ejemplo, mostraremos cómo SafeKit podría gestionar un contenedor nginx (servidor web), es decir: la replicación de un directorio al que se accede en el contenedor y el reinicio del contenedor en otro nodo en caso de fallo.

#### Requisitos previos {#prerequisites-1}

  * Cree un directorio replicado **en ambos nodos**  
Cree un directorio **/replicated_dir_path** que será replicado por SafeKit y que contendrá las páginas HTML servidas por nginx
  * Rellene este directorio con un archivo HTML inicial **en ambos nodos**
        
        cp index.html /replicated_dir_path

  * Cree un contenedor **en ambos nodos**  
Cree un contenedor nginx en ambos nodos que vincule el directorio **/replicated_dir_path** a **/usr/share/nginx/html**: 
        
        podman container create --name mynginx -v /replicated_dir_path:/usr/share/nginx/html -p 9011:80 nginx


#### Configuración SafeKit {#safekit-configuration}

  * Ir a la sección **de configuración paso a paso**
  * Crear y configurar un módulo **mirror.safe**
  * Configure una **dirección IP virtual** que se conmutará en caso de fallo
  * Establecer **/replicated_dir_path** como un directorio replicado
  * Coloque respectivamente en los scripts start_prim y stop_prim: **podman start mynginx** y **podman stop mynginx**  
Nota: Es posible que deba usar "podman start --security-opt label=disable mynginx" con SE Linux.
  * Implemente e inicie el módulo mirror SafeKit


#### Pruebas {#tests}

  * Prueba el acceso a nginx en **http://vitual-ip:9011/index.html**
  * Replicación de la prueba:  
En el nodo en estado PRIM SafeKit, añada otros archivos HTML al directorio replicado: 
        
        cp page.html /replicated_dir_path

  * Detenga el módulo mirror en el nodo en estado SafeKit PRIM
  * Compruebe que el contenedor se ha reiniciado en el nodo secundario
  * Prueba el acceso a **http://vitual-ip:9011/index.html** y a** http://vitual-ip:9011/page.html**


## Configuración paso a paso de la solución SafeKit/Podman {#step-by-step-configuration-of-the-safekit--podman-solution}


{{%  insert-safekit-82-configuration-es app="Podman" mod="mirror"  %}}
 

## Demostración de la solución mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}