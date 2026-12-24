---
title: "Instalar SafeKit: alta disponibilidade de MariaDB (mysql.safe)"
canonical: "https://safekit.eviden.com/pt-pt/quick-install/safekit-quick-installation-guide-with-mariadb/"
description: "Guia passo a passo: instale o módulo SafeKit mysql.safe para replicação em tempo real e failover automático do MariaDB em Windows ou Linux."
category: "quick-install"
lang: "pt-pt"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para MariaDB, Limitações de Alta Disponibilidade SafeKit, Visão geral da solução SafeKit/MariaDB, Instalação da solução SafeKit/MariaDB no Windows e Linux (mysql.safe), Configuração passo a passo da solução SafeKit/MariaDB, Demonstração da solução mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--mariadb-solution, installation-of-the-safekit--mariadb-solution-on-windows-and-linux-mysqlsafe, step-by-step-configuration-of-the-safekit--mariadb-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 30 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo"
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

# Instalar SafeKit: alta disponibilidade de MariaDB (mysql.safe) {#install-safekit-for-mariadb-high-availability-mysqlsafe}

<div class="hero">

<div class="hero-copy">

Este guia explica como instalar e configurar o módulo SafeKit mysql.safe para proteger o MariaDB com replicação síncrona e failover automático.

Siga os passos abaixo para configurar um cluster Mirror de dois servidores sem armazenamento partilhado.

</div>

![Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Instalar SafeKit: alta disponibilidade de MariaDB (mysql.safe)](/images/pt-pt/safekit-mariadb-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-pt-pt app="MariaDB" mod="mysql"  %}}
 

## Visão geral da solução SafeKit/MariaDB {#overview-of-the-safekit--mariadb-solution}

A solução é descrita aqui: **💡 [A Mais Simples Alta Disponibilidade MariaDB: Replicação Síncrona e Failover de 2 Nós](</pt-pt/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/>)**.

## Instalação da solução SafeKit/MariaDB no Windows e Linux (mysql.safe) {#installation-of-the-safekit--mariadb-solution-on-windows-and-linux-mysqlsafe}

### Pré-requisitos {#prerequisites}

  * É necessário ter MariaDB instalado em 2 nós (máquinas virtuais ou servidores físicos).



{{%  insert-safekit-installation-package-windows-pt-pt app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-windows-pt-pt app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-installation-package-linux-pt-pt app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-linux-pt-pt app="MariaDB" mod="mysql"  %}}
 

## Configuração passo a passo da solução SafeKit/MariaDB {#step-by-step-configuration-of-the-safekit--mariadb-solution}


{{%  insert-safekit-82-configuration-pt-pt app="MariaDB" mod="mysql"  %}}
 

## Demonstração da solução mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-pt-pt  %}}

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}