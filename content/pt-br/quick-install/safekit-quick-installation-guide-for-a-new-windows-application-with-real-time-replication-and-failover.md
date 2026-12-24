---
title: "Instalar SafeKit para alta disponibilidade de Windows (mirror.safe)"
canonical: "https://safekit.eviden.com/pt-br/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/"
description: "Guia passo a passo: instale o módulo SafeKit mirror.safe no Windows para replicação em tempo real e failover automático da sua aplicação em dois servidores."
category: "quick-install"
lang: "pt-br"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para Windows, Limitações SafeKit de Alta Disponibilidade, Visão geral da solução SafeKit/Windows, Instalação das soluções SafeKit/Windows (mirror.safe), Configuração passo a passo da solução SafeKit/Windows, Demonstração da solução mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-on-the-safekit--windows-solutions-mirrorsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 30 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Alta disponibilidade Windows com SafeKit: dois servidores executam aplicativos de desktop com replicação em tempo real e usuários conectados por um IP virtual"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# Instalar SafeKit para alta disponibilidade de Windows (mirror.safe) {#install-safekit-for-windows-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guia passo a passo: instale o módulo SafeKit mirror.safe no Windows para replicação em tempo real e failover automático da sua aplicação em dois servidores.

</div>

![Alta disponibilidade Windows com SafeKit: dois servidores executam aplicativos de desktop com replicação em tempo real e usuários conectados por um IP virtual](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![Instalar SafeKit para alta disponibilidade de Windows (mirror.safe)](/images/pt-br/safekit-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-pt-br app="Windows" mod="mirror"  %}}
 

## Visão geral da solução SafeKit/Windows {#overview-of-the-safekit--windows-solution}

A solução é descrita aqui: **💡 [A maneira mais simples de ter alta disponibilidade Windows: replicação síncrona e failover de 2 nós](</pt-br/solutions/windows-high-availability-software-synchronous-replication-failover/>)**

## Instalação das soluções SafeKit/Windows (mirror.safe) {#installation-on-the-safekit--windows-solutions-mirrorsafe}

### Pré-requisitos {#prerequisites}

  * Você precisa que o aplicativo que deseja reiniciar no SafeKit esteja instalado em 2 nós (máquinas virtuais ou servidores físicos).



{{%  insert-safekit-installation-package-windows-pt-br app="" mod="mirror"  %}}
 

Observação: o módulo genérico **mirror.safe** que você vai configurar é entregue dentro do pacote.

## Configuração passo a passo da solução SafeKit/Windows {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-configuration-pt-br app="Windows" mod="mirror"  %}}
 

## Demonstração da solução mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-pt-br  %}}

{{%  insert-safekit-hub-pt-br app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}