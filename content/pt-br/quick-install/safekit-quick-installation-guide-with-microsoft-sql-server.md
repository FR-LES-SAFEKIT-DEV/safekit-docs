---
title: "Instalar SafeKit para alta disponibilidade de SQL Server (sqlserver.safe)"
canonical: "https://safekit.eviden.com/pt-br/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/"
description: "Guia passo a passo: instale o módulo SafeKit sqlserver.safe para replicação em tempo real e failover automático do Microsoft SQL Server em dois servidores."
category: "quick-install"
lang: "pt-br"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para Microsoft SQL Server, Limitações SafeKit de Alta Disponibilidade, Visão geral da solução SafeKit/Microsoft SQL Server, Instalação da solução SafeKit/Microsoft SQL Server no Windows (sqlserver.safe), Configuração passo a passo da solução SafeKit/Microsoft SQL Server, Demonstração da solução mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--microsoft-sql-server-solution, installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe, step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution, demonstration-of-the-safekit-mirror-solution"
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

# Instalar SafeKit para alta disponibilidade de SQL Server (sqlserver.safe) {#install-safekit-for-sql-server-high-availability-sqlserversafe}

<div class="hero">

<div class="hero-copy">

Este guia explica como instalar e configurar o módulo SafeKit sqlserver.safe para proteger o Microsoft SQL Server com replicação síncrona e failover automático.

Siga as etapas abaixo para configurar um cluster Mirror de dois servidores sem armazenamento compartilhado.

</div>

![Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Instalar SafeKit para alta disponibilidade de SQL Server (sqlserver.safe)](/images/pt-br/safekit-sql-server-6-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-pt-br app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Visão geral da solução SafeKit/Microsoft SQL Server {#overview-of-the-safekit--microsoft-sql-server-solution}

Para uma visão geral detalhada da solução, consulte **💡 [A mais simples alta disponibilidade Microsoft SQL Server: replicação síncrona e failover de 2 nós](</pt-br/solutions/sql-server-high-availability-synchronous-replication-failover/>)**.

## Instalação da solução SafeKit/Microsoft SQL Server no Windows (sqlserver.safe) {#installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe}

### Pré-requisitos {#prerequisites}

  * Você precisa ter Microsoft SQL Server instalado em 2 nós (máquinas virtuais ou servidores físicos).
  * SafeKit funciona com todas as versões do SQL, incluindo o SQL Express.


  * Os [bancos de dados do sistema SQL](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/system-databases>) (como master.mdf e mastlog.ldf) devem estar localizados nos mesmos diretórios em ambos os nós. Os diretórios serão configurados como replicados na etapa 4 da configuração passo a passo.
  * O SQL também deve ser instalado no mesmo local no sistema de arquivos em ambos os nós, porque o [banco de dados de recursos SQL](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/resource-database>) somente leitura está localizado no binário e é necessário para o failover. Este banco de dados não precisa ser replicado.
  * Os bancos de dados de usuários SQL (.mdf e .ldf) devem estar localizados nos mesmos diretórios em ambos os nós. Os diretórios serão configurados como replicados na etapa 4 da configuração passo a passo.



{{%  insert-safekit-installation-package-windows-pt-br app="Microsoft SQL Server" mod="sqlserver"  %}}

{{%  insert-safekit-82-installation-module-windows-pt-br app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Configuração passo a passo da solução SafeKit/Microsoft SQL Server {#step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution}


{{%  insert-safekit-82-configuration-pt-br app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Demonstração da solução mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-pt-br  %}}

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}