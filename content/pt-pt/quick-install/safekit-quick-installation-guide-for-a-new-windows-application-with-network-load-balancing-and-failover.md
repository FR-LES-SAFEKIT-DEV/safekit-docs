---
title: "Instalar SafeKit: balanceamento de carga de Windows (farm.safe)"
canonical: "https://safekit.eviden.com/pt-pt/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-network-load-balancing-and-failover/"
description: "Guia passo a passo: instale o módulo SafeKit farm.safe em Windows para balanceamento de carga de rede e failover da sua aplicação num IP virtual."
category: "quick-install"
lang: "pt-pt"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para Windows, Limitações de Alta Disponibilidade SafeKit, Visão geral da solução SafeKit/Windows, Instalação da solução SafeKit/Windows (farm.safe), Configuração passo a passo da solução SafeKit/Windows, Demonstração da solução farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-of-the-safekit--windows-solution-farmsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 30 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Alta disponibilidade Windows com SafeKit: dois servidores executam aplicações de ambiente de trabalho com replicação em tempo real e utilizadores ligados através de um IP virtual"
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

# Instalar SafeKit: balanceamento de carga de Windows (farm.safe) {#install-safekit-for-windows-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Guia passo a passo: instale o módulo SafeKit farm.safe em Windows para balanceamento de carga de rede e failover da sua aplicação num IP virtual.

</div>

![Alta disponibilidade Windows com SafeKit: dois servidores executam aplicações de ambiente de trabalho com replicação em tempo real e utilizadores ligados através de um IP virtual](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![Instalar SafeKit: balanceamento de carga de Windows (farm.safe)](/images/pt-pt/safekit-farm-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-pt-pt app="Windows" mod="farm"  %}}
 

## Visão geral da solução SafeKit/Windows {#overview-of-the-safekit--windows-solution}

A solução é descrita aqui: **💡 [SafeKit: Software tudo-em-um para balanceamento de carga e alta disponibilidade Windows](</pt-pt/solutions/windows-load-balancing-failover/>)**.

## Instalação da solução SafeKit/Windows (farm.safe) {#installation-of-the-safekit--windows-solution-farmsafe}

### Pré-requisitos {#prerequisites}

  * É necessário que a aplicação que pretende instalar numa <span class="notranslate farm-term" translate="no">farm</span> instalada em 2 ou mais nós (máquinas virtuais ou servidores físicos).



{{%  insert-safekit-installation-package-windows-pt-pt app="" mod="farm"  %}}
 

Nota: o módulo genérico **farm.safe** que vai configurar é fornecido dentro do pacote.

## Configuração passo a passo da solução SafeKit/Windows {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-farm-configuration-pt-pt app="Windows" mod="farm"  %}}
 

## Demonstração da solução <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-pt-pt  %}}

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}