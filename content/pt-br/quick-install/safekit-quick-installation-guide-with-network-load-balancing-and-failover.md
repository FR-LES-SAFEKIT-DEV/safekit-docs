---
title: "Instalar SafeKit para balanceamento de carga de Apache (apachefarm.safe)"
canonical: "https://safekit.eviden.com/pt-br/quick-install/safekit-quick-installation-guide-with-network-load-balancing-and-failover/"
description: "Guia passo a passo: instale o módulo SafeKit apache_farm.safe no Windows ou Linux para balanceamento de carga de rede e failover de servidores web Apache."
category: "quick-install"
lang: "pt-br"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para Apache, Limitações SafeKit de Alta Disponibilidade, Visão geral da solução SafeKit/Apache, Instalação da solução SafeKit/Apache no Windows e Linux (apachefarm.safe), Configuração passo a passo da solução SafeKit/Apache, Demonstração da solução farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--apache-solution, installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe, step-by-step-configuration-of-the-safekit--apache-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 30 expressions"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "Farm de servidores web com SafeKit: tráfego da internet distribuído entre quatro servidores web que atendem usuários em todos os dispositivos"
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

# Instalar SafeKit para balanceamento de carga de Apache (apache_farm.safe) {#install-safekit-for-apache-load-balancing-apache_farmsafe}

<div class="hero">

<div class="hero-copy">

Guia passo a passo: instale o módulo SafeKit apache_farm.safe no Windows ou Linux para balanceamento de carga de rede e failover de servidores web Apache.

</div>

![Farm de servidores web com SafeKit: tráfego da internet distribuído entre quatro servidores web que atendem usuários em todos os dispositivos](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![Instalar SafeKit para balanceamento de carga de Apache (apachefarm.safe)](/images/pt-br/safekit-farm-apache-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-pt-br app="Apache" mod="apache_farm"  %}}
 

## Visão geral da solução SafeKit/Apache {#overview-of-the-safekit--apache-solution}

A solução é descrita aqui: **💡 [SafeKit: Software tudo-em-um para balanceamento de carga e alta disponibilidade Apache](</pt-br/solutions/apache-load-balancing-failover-2/>)**.

## Instalação da solução SafeKit/Apache no Windows e Linux (apache_farm.safe) {#installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe}

### Pré-requisitos {#prerequisites}

  * Você precisa ter Apache instalado em 2 ou mais nós (máquinas virtuais ou servidores físicos).



{{%  insert-safekit-installation-package-windows-pt-br app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-pt-br app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-installation-package-linux-pt-br app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-linux-pt-br app="Apache" mod="apache_farm"  %}}
 

## Configuração passo a passo da solução SafeKit/Apache {#step-by-step-configuration-of-the-safekit--apache-solution}


{{%  insert-safekit-82-farm-configuration-pt-br app="Apache" mod="apache_farm"  %}}
 

## Demonstração da solução <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-pt-br  %}}

{{%  insert-safekit-hub-pt-br app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}