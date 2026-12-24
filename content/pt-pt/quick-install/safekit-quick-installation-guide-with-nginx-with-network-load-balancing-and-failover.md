---
title: "Instalar SafeKit: balanceamento de carga de NGINX (farm.safe)"
canonical: "https://safekit.eviden.com/pt-pt/quick-install/safekit-quick-installation-guide-with-nginx-with-network-load-balancing-and-failover/"
description: "Guia passo a passo: instale o módulo SafeKit farm.safe em Windows ou Linux para balanceamento de carga de rede e failover de servidores NGINX."
category: "quick-install"
lang: "pt-pt"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para NGINX, Limitações de Alta Disponibilidade SafeKit, Visão geral da solução SafeKit/NGINX, Instalação da solução SafeKit/NGINX em Windows e Linux (farm.safe), Configuração passo a passo da solução SafeKit/NGINX, Demonstração da solução farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nginx-solution, installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--nginx-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 30 expressions"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "Farm de servidores web com SafeKit: tráfego da internet distribuído por quatro servidores web que servem utilizadores em todos os dispositivos"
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

# Instalar SafeKit: balanceamento de carga de NGINX (farm.safe) {#install-safekit-for-nginx-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Guia passo a passo: instale o módulo SafeKit farm.safe em Windows ou Linux para balanceamento de carga de rede e failover de servidores NGINX.

</div>

![Farm de servidores web com SafeKit: tráfego da internet distribuído por quatro servidores web que servem utilizadores em todos os dispositivos](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![Instalar SafeKit: balanceamento de carga de NGINX (farm.safe)](/images/pt-pt/safekit-farm-nginx-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-pt-pt app="NGINX" mod="farm"  %}}
 

## Visão geral da solução SafeKit/NGINX {#overview-of-the-safekit--nginx-solution}

A solução é descrita aqui: **💡 [SafeKit: Software tudo-em-um para balanceamento de carga e alta disponibilidade NGINX](</pt-pt/solutions/nginx-the-simplest-load-balancing-cluster-with-failover/>)**.

## Instalação da solução SafeKit/NGINX em Windows e Linux (farm.safe) {#installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe}

### Pré-requisitos {#prerequisites}

  * É necessário ter NGINX instalado em 2 ou mais nós (máquinas virtuais ou servidores físicos).



{{%  insert-safekit-installation-package-windows-pt-pt app="NGINX" mod="farm"  %}}

{{%  insert-safekit-installation-package-linux-pt-pt app="NGINX" mod="farm"  %}}
 

Nota: o módulo genérico **farm.safe** que vai configurar é fornecido dentro do pacote.

## Configuração passo a passo da solução SafeKit/NGINX {#step-by-step-configuration-of-the-safekit--nginx-solution}


{{%  insert-safekit-82-farm-configuration-pt-pt app="NGINX" mod="farm"  %}}
 

## Demonstração da solução <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-pt-pt  %}}

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}