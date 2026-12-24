---
title: "Instalar SafeKit para alta disponibilidade de MariaDB (mysql.safe)"
canonical: "https://safekit.eviden.com/pt-br/quick-install/safekit-quick-installation-guide-with-mariadb/"
description: "Guia passo a passo: instale o módulo SafeKit mysql.safe para replicação em tempo real e failover automático do MariaDB no Windows ou Linux."
category: "quick-install"
lang: "pt-br"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para MariaDB, Limitações SafeKit de Alta Disponibilidade, Visão geral da solução SafeKit/MariaDB, Instalação da solução SafeKit/MariaDB no Windows e Linux (mysql.safe), Configuração passo a passo da solução SafeKit/MariaDB, Demonstração da solução mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--mariadb-solution, installation-of-the-safekit--mariadb-solution-on-windows-and-linux-mysqlsafe, step-by-step-configuration-of-the-safekit--mariadb-solution, demonstration-of-the-safekit-mirror-solution"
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

# Instalar SafeKit para alta disponibilidade de MariaDB (mysql.safe) {#install-safekit-for-mariadb-high-availability-mysqlsafe}

<div class="hero">

<div class="hero-copy">

Este guia explica como instalar e configurar o módulo SafeKit mysql.safe para proteger o MariaDB com replicação síncrona e failover automático.

Siga as etapas abaixo para configurar um cluster Mirror de dois servidores sem armazenamento compartilhado.

</div>

![Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Instalar SafeKit para alta disponibilidade de MariaDB (mysql.safe)](/images/pt-br/safekit-mariadb-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-pt-br app="MariaDB" mod="mysql"  %}}
 

## Visão geral da solução SafeKit/MariaDB {#overview-of-the-safekit--mariadb-solution}

A solução é descrita aqui: **💡 [A mais simples alta disponibilidade MariaDB: replicação síncrona e failover de 2 nós](</pt-br/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/>)**.

## Instalação da solução SafeKit/MariaDB no Windows e Linux (mysql.safe) {#installation-of-the-safekit--mariadb-solution-on-windows-and-linux-mysqlsafe}

### Pré-requisitos {#prerequisites}

  * Você precisa ter MariaDB instalado em 2 nós (máquinas virtuais ou servidores físicos).



{{%  insert-safekit-installation-package-windows-pt-br app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-windows-pt-br app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-installation-package-linux-pt-br app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-linux-pt-br app="MariaDB" mod="mysql"  %}}
 

## Configuração passo a passo da solução SafeKit/MariaDB {#step-by-step-configuration-of-the-safekit--mariadb-solution}


{{%  insert-safekit-82-configuration-pt-br app="MariaDB" mod="mysql"  %}}
 

## Demonstração da solução mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-pt-br  %}}

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}