---
title: "Instalar SafeKit para alta disponibilidade de Podman (mirror.safe)"
canonical: "https://safekit.eviden.com/pt-br/quick-install/safekit-quick-installation-guide-with-podman/"
description: "Guia passo a passo: instale o módulo SafeKit mirror.safe para Podman no Linux, com replicação de dados de contêiner em tempo real e failover."
category: "quick-install"
lang: "pt-br"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para Podman, Limitações da alta disponibilidade do SafeKit, Visão geral da solução SafeKit/Podman, Instalação da solução SafeKit/Podman no Linux (mirror.safe), Configuração passo a passo da solução SafeKit/Podman, Demonstração da solução mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--podman-solution, installation-of-the-safekit--podman-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--podman-solution, demonstration-of-the-safekit-mirror-solution"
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

# Instalar SafeKit para alta disponibilidade de Podman (mirror.safe) {#install-safekit-for-podman-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guia passo a passo: instale o módulo SafeKit mirror.safe para Podman no Linux, com replicação em tempo real dos dados dos contêineres e failover automático.

</div>

![Alta disponibilidade de contêineres com SafeKit: contêineres replicados em tempo real entre dois servidores com failover automático](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Instalar SafeKit para alta disponibilidade de Podman (mirror.safe)](/images/pt-br/safekit-podman-5-1024-install.svg "w:512")

Para executar vários contêineres em um cluster ativo-ativo, implante o módulo **mirror.safe** várias vezes com nomes diferentes, um módulo para cada contêiner. Aplique este guia de instalação uma vez para cada módulo, com o nome do contêiner, seus diretórios replicados e seu próprio endereço IP virtual. Depois, você pode escolher o servidor primário de cada módulo para dividir a carga entre os dois servidores.

![Cluster Podman ativo-ativo do SafeKit: o contêiner 1 é primário no servidor 1 e o contêiner 2 no servidor 2, cada um replicado em tempo real no outro servidor](/images/pt-br/safekit-podman-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-pt-br app="Podman" mod="mirror"  %}}
 

## Visão geral da solução SafeKit/Podman {#overview-of-the-safekit--podman-solution}

A solução é descrita aqui: **💡 [SafeKit: Software de Replicação de Dados em Tempo Real e Alta Disponibilidade Podman](</pt-br/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)**.

## Instalação da solução SafeKit/Podman no Linux (mirror.safe) {#installation-of-the-safekit--podman-solution-on-linux-mirrorsafe}

### Pré-requisitos {#prerequisites}

  * Você precisa ter o aplicativo Podman que deseja reiniciar no SafeKit instalado em 2 nós (máquinas virtuais ou servidores físicos).



{{%  insert-safekit-installation-package-linux-pt-br app="" mod="mirror"  %}}
 

### Exemplo com uma imagem de contêiner simples {#example-with-a-simple-container-image}

Neste exemplo, mostraremos como SafeKit pode gerenciar um contêiner nginx (servidor web), ou seja: a replicação de um diretório acessado no contêiner e a reinicialização do contêiner em outro nó em caso de falha.

#### Pré-requisitos {#prerequisites-1}

  * Crie um diretório replicado **em ambos os nós**  
Crie um diretório **/replicated_dir_path** que será replicado pelo SafeKit e que conterá páginas HTML servidas pelo nginx
  * Preencha este diretório com um arquivo HTML inicial **em ambos os nós**
        
        cp index.html /replicated_dir_path

  * Crie um contêiner **em ambos os nós**  
Crie um contêiner nginx em ambos os nós que vincule o diretório **/replicated_dir_path** a **/usr/share/nginx/html** : 
        
        podman container create --name mynginx -v /replicated_dir_path:/usr/share/nginx/html -p 9011:80 nginx


#### Configuração SafeKit {#safekit-configuration}

  * Acesse a seção **de configuração passo a passo**
  * Crie e configure um módulo **mirror.safe**
  * Defina um **endereço IP virtual** que será alternado em caso de falha
  * Defina **/replicated_dir_path** como um diretório replicado
  * Coloque, respectivamente, nos scripts start_prim e stop_prim: **podman start mynginx** e **podman stop mynginx**  
Observação: pode ser necessário usar "podman start --security-opt label=disable mynginx" com o SE Linux.
  * Implemente e inicie o módulo mirror SafeKit


#### Testes {#tests}

  * Teste o acesso ao nginx em **http://vitual-ip:9011/index.html**
  * Replicação de teste:  
No nó no estado PRIM SafeKit, adicione alguns outros arquivos HTML ao diretório replicado: 
        
        cp page.html /replicated_dir_path

  * Pare o módulo mirror no nó no estado PRIM SafeKit
  * Verifique se o contêiner foi reiniciado no nó secundário
  * Teste o acesso a **http://vitual-ip:9011/index.html** e a** http://vitual-ip:9011/page.html**


## Configuração passo a passo da solução SafeKit/Podman {#step-by-step-configuration-of-the-safekit--podman-solution}


{{%  insert-safekit-82-configuration-pt-br app="Podman" mod="mirror"  %}}
 

## Demonstração da solução mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-pt-br  %}}

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}