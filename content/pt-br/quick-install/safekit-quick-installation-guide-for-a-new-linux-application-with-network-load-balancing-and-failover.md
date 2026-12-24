---
title: "Instalar SafeKit para balanceamento de carga de Linux (farm.safe)"
canonical: "https://safekit.eviden.com/pt-br/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-network-load-balancing-and-failover/"
description: "Guia passo a passo: instale o módulo SafeKit farm.safe no Linux para balanceamento de carga de rede e failover da sua aplicação em um IP virtual."
category: "quick-install"
lang: "pt-br"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para Linux, Limitações SafeKit de Alta Disponibilidade, Visão geral da solução SafeKit/Linux, Instalação da solução SafeKit/Linux (farm.safe), Configuração passo a passo da solução SafeKit/Linux, Demonstração da solução farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--linux-solution, installation-of-the-safekit--linux-solution-farmsafe, step-by-step-configuration-of-the-safekit--linux-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 30 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Alta disponibilidade Linux com SafeKit: dois servidores executam aplicativos de linha de comando com replicação em tempo real e usuários conectados por um IP virtual"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Deploying High-Availability Farm Clusters"
    description: "In this demonstration, we will show how SafeKit implements a farm cluster with network load balancing and automatic failover.0:00 Deploy and manage a farm cl..."
    uploadDate: "2026-02-26"
    duration: 304
---

# Instalar SafeKit para balanceamento de carga de Linux (farm.safe) {#install-safekit-for-linux-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Guia passo a passo: instale o módulo SafeKit farm.safe no Linux para balanceamento de carga de rede e failover da sua aplicação em um IP virtual.

</div>

![Alta disponibilidade Linux com SafeKit: dois servidores executam aplicativos de linha de comando com replicação em tempo real e usuários conectados por um IP virtual](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![Instalar SafeKit para balanceamento de carga de Linux (farm.safe)](/images/pt-br/safekit-farm-linux-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-pt-br app="Linux" mod="farm"  %}}
 

## Visão geral da solução SafeKit/Linux {#overview-of-the-safekit--linux-solution}

A solução é descrita aqui: **💡 [SafeKit: Software tudo-em-um para balanceamento de carga e alta disponibilidade Linux](</pt-br/solutions/linux-load-balancing-failover/>)**.

## Instalação da solução SafeKit/Linux (farm.safe) {#installation-of-the-safekit--linux-solution-farmsafe}

### Pré-requisitos {#prerequisites}

  * Você precisa que o aplicativo que deseja instalar em um <span class="notranslate farm-term" translate="no">farm</span> esteja instalado em 2 ou mais nós (máquinas virtuais ou servidores físicos).



{{%  insert-safekit-installation-package-linux-pt-br app="" mod="farm"  %}}
 

Observação: o módulo genérico **farm.safe** que você vai configurar é entregue dentro do pacote.

## Configuração passo a passo da solução SafeKit/Linux {#step-by-step-configuration-of-the-safekit--linux-solution}


{{%  insert-safekit-82-farm-configuration-pt-br app="Linux" mod="farm"  %}}
 

## Demonstração da solução <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-pt-br  %}}

{{%  insert-safekit-hub-pt-br app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}