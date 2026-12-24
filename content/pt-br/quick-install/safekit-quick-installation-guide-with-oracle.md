---
title: "Instalar SafeKit para alta disponibilidade de Oracle (oracle.safe)"
canonical: "https://safekit.eviden.com/pt-br/quick-install/safekit-quick-installation-guide-with-oracle/"
description: "Guia passo a passo: instale o módulo SafeKit oracle.safe para replicação em tempo real e failover automático de bancos de dados Oracle no Windows ou Linux."
category: "quick-install"
lang: "pt-br"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para Oracle, Limitações SafeKit de Alta Disponibilidade, Visão geral da solução SafeKit/Oracle, Instalação da solução SafeKit/Oracle no Windows e Linux (oracle.safe), Configuração passo a passo da solução SafeKit/Oracle, Demonstração da solução mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--oracle-solution, installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe, step-by-step-configuration-of-the-safekit--oracle-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 30 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo"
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

# Instalar SafeKit para alta disponibilidade de Oracle (oracle.safe) {#install-safekit-for-oracle-high-availability-oraclesafe}

<div class="hero">

<div class="hero-copy">

Este guia explica como instalar e configurar o módulo SafeKit oracle.safe para proteger o Oracle com replicação síncrona e failover automático.

Siga as etapas abaixo para configurar um cluster Mirror de dois servidores sem armazenamento compartilhado.

</div>

![Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Instalar SafeKit para alta disponibilidade de Oracle (oracle.safe)](/images/pt-br/safekit-oracle-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-pt-br app="Oracle" mod="oracle"  %}}
 

## Visão geral da solução SafeKit/Oracle {#overview-of-the-safekit--oracle-solution}

A solução é descrita aqui: **💡 [A mais simples alta disponibilidade Oracle: replicação síncrona e failover de 2 nós](</pt-br/solutions/oracle-high-availability-synchronous-replication-failover/>)**.

## Instalação da solução SafeKit/Oracle no Windows e Linux (oracle.safe) {#installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe}

### Pré-requisitos {#prerequisites}

  * Você precisa ter Oracle instalado em 2 nós (máquinas virtuais ou servidores físicos).



{{%  insert-safekit-installation-package-windows-pt-br app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-windows-pt-br app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-installation-package-linux-pt-br app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-linux-pt-br app="Oracle" mod="oracle"  %}}
 

## Configuração passo a passo da solução SafeKit/Oracle {#step-by-step-configuration-of-the-safekit--oracle-solution}


{{%  insert-safekit-82-configuration-pt-br app="Oracle" mod="oracle"  %}}
 

## Demonstração da solução mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-pt-br  %}}

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}