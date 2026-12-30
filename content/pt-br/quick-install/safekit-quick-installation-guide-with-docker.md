---
title: "Instalar SafeKit para alta disponibilidade de Docker (mirror.safe)"
canonical: "https://safekit.eviden.com/pt-br/quick-install/safekit-quick-installation-guide-with-docker/"
description: "Guia passo a passo: instale o módulo SafeKit mirror.safe para Docker no Linux, com replicação de dados de contêiner em tempo real e failover."
category: "quick-install"
lang: "pt-br"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para Docker, Limitações da alta disponibilidade do SafeKit, Visão geral da solução SafeKit/Docker, Instalação da solução SafeKit/Docker no Linux (mirror.safe), Configuração passo a passo da solução SafeKit/Docker, Demonstração da solução mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--docker-solution, installation-of-the-safekit--docker-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--docker-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 30 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "Alta disponibilidade de contêineres com SafeKit: contêineres replicados em tempo real entre dois servidores com failover automático"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Instalar SafeKit para alta disponibilidade de Docker (mirror.safe) {#install-safekit-for-docker-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guia passo a passo: instale o módulo SafeKit mirror.safe para Docker no Linux, com replicação em tempo real dos dados dos contêineres e failover automático.

</div>

![Alta disponibilidade de contêineres com SafeKit: contêineres replicados em tempo real entre dois servidores com failover automático](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Instalar SafeKit para alta disponibilidade de Docker (mirror.safe)](/images/pt-br/safekit-docker-5-1024-install.svg "w:512")

Para executar vários contêineres em um cluster ativo-ativo, implante o módulo **mirror.safe** várias vezes com nomes diferentes, um módulo para cada contêiner. Aplique este guia de instalação uma vez para cada módulo, com o nome do contêiner, seus diretórios replicados e seu próprio endereço IP virtual. Depois, você pode escolher o servidor primário de cada módulo para dividir a carga entre os dois servidores.

![Cluster Docker ativo-ativo do SafeKit: o contêiner 1 é primário no servidor 1 e o contêiner 2 no servidor 2, cada um replicado em tempo real no outro servidor](/images/pt-br/safekit-docker-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-pt-br app="Docker" mod="mirror"  %}}
 

## Visão geral da solução SafeKit/Docker {#overview-of-the-safekit--docker-solution}

A solução é descrita aqui: **💡 [SafeKit: Software de Replicação de Dados em Tempo Real e Alta Disponibilidade Docker](</pt-br/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)**.

## Instalação da solução SafeKit/Docker no Linux (mirror.safe) {#installation-of-the-safekit--docker-solution-on-linux-mirrorsafe}

### Pré-requisitos {#prerequisites}

  * Você precisa ter o aplicativo Docker que deseja reiniciar no SafeKit instalado em 2 nós (máquinas virtuais ou servidores físicos).



{{%  insert-safekit-installation-package-linux-pt-br app="" mod="mirror"  %}}
 

### Exemplo 1 com uma aplicação Docker Compose {#example-1-with-a-docker-compose-application}

Com um aplicativo Docker Compose, você tem um arquivo **docker-compose.yml** que descreve o aplicativo e todos os seus contêineres.

  * Primeiro, em ambos os servidores, instale o aplicativo docker compose sem iniciá-lo: **docker-compose -f docker-compose.yml up --no-start**
  * Em um servidor, para cada volume em docker-compose.yml, execute este comando: **docker volume inspect volume_name**  
Ele retornará os **diretórios do host dos volumes do Docker** (esses caminhos não são fornecidos no docker-compose.yml).  
Você receberá uma lista de caminhos como **/var/lib/docker/volumes/ <volume_name> /_data**
  * Acesse a seção **de configuração passo a passo** e 
    * implantar o módulo **mirror.safe**
    * defina um **endereço IP virtual** que será alternado em caso de falha
    * Defina a lista de **/var/lib/docker/volumes/ <volume_name> /_data** como **diretórios replicados**
    * coloque respectivamente nos scripts start_prim e stop_prim: **/usr/local/bin/docker-compose-f docker-compose.yml --no-ansi start** e **/usr/local/bin/docker-compose-f docker-compose.yml --no-ansi stop**


### Exemplo 2 com uma aplicação Docker que inicia um conjunto de contêineres {#example-2-with-a-docker-application-starting-a-set-of-containers}

Suponhamos aqui uma aplicação Docker **myappli**, que inicia um conjunto de contêineres.

  * Primeiro, em ambos os servidores, instale **o myappli** sem iniciá-lo
  * Em um servidor, liste os volumes usados pelo myapply: **ls /var/lib/docker/volumes**  
Assim, você obterá uma lista de caminhos como **/var/lib/docker/volumes/ <volume_name> /_data**
  * Acesse a seção **de configuração passo a passo** e 
    * implantar o módulo **mirror.safe**
    * defina um **endereço IP virtual** que será alternado em caso de falha
    * Defina a lista de **/var/lib/docker/volumes/ <volume_name> /_data** como **diretórios replicados**
    * coloque respectivamente nos scripts start_prim e stop_prim: **/.../myappli start** e **/.../myappli stop**


### Exemplo 3 com uma imagem Docker simples {#example-3-with-a-simple-docker-image}

A configuração é apresentada no exemplo da imagem Docker do nginx (servidor web).

  * Criação de volume Docker  
Em ambos os servidores, crie um volume docker com o mesmo nome: **docker volume create replicated_vol**  
Obtenha o caminho do diretório onde o volume está armazenado no host: **docker volume inspect replicated_vol**  
(por exemplo: **/var/lib/docker/storage/replicated_vol/_data**)
  * Criação de contêineres Docker  
Em ambos os servidores, crie um contêiner docker nginx que se vincule ao volume anterior: **docker container create --name mynginx -v replicated_vol:/usr/share/nginx/html -p 9011:80 nginx**  
Preencha o volume com algum arquivo index.html: **docker cp index.html mynginx:/usr/share/nginx/html/index.html**
  * Acesse a seção **de configuração passo a passo** e 
    * implantar o módulo **mirror.safe**
    * defina um **endereço IP virtual** que será alternado em caso de falha
    * Defina **/var/lib/docker/storage/replicated_vol/_data** como um diretório replicado
    * coloque, respectivamente, nos scripts start_prim e stop_prim: **docker start mynginx** e **docker stop mynginx**
    * após a configuração SafeKit, teste o acesso ao index.html com **http://vitual-ip:9011**


## Configuração passo a passo da solução SafeKit/Docker {#step-by-step-configuration-of-the-safekit--docker-solution}


{{%  insert-safekit-82-configuration-pt-br app="Docker" mod="mirror"  %}}
 

## Demonstração da solução mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-pt-br  %}}

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}