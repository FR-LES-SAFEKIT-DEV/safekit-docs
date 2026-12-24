---
title: "Instalar SafeKit: alta disponibilidade de SQL Server (sqlserver.safe)"
canonical: "https://safekit.eviden.com/pt-pt/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/"
description: "Guia passo a passo: instale o módulo SafeKit sqlserver.safe para replicação em tempo real e failover automático do Microsoft SQL Server em dois servidores."
category: "quick-install"
lang: "pt-pt"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para Microsoft SQL Server, Limitações de Alta Disponibilidade SafeKit, Visão geral da solução SafeKit/Microsoft SQL Server, Instalação da solução SafeKit/Microsoft SQL Server no Windows (sqlserver.safe), Configuração passo a passo da solução SafeKit/Microsoft SQL Server, Demonstração da solução mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--microsoft-sql-server-solution, installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe, step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution, demonstration-of-the-safekit-mirror-solution"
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

# Instalar SafeKit: alta disponibilidade de SQL Server (sqlserver.safe) {#install-safekit-for-sql-server-high-availability-sqlserversafe}

<div class="hero">

<div class="hero-copy">

Este guia explica como instalar e configurar o módulo SafeKit sqlserver.safe para proteger o Microsoft SQL Server com replicação síncrona e failover automático.

Siga os passos abaixo para configurar um cluster Mirror de dois servidores sem armazenamento partilhado.

</div>

![Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Instalar SafeKit: alta disponibilidade de SQL Server (sqlserver.safe)](/images/pt-pt/safekit-sql-server-6-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-pt-pt app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Visão geral da solução SafeKit/Microsoft SQL Server {#overview-of-the-safekit--microsoft-sql-server-solution}

Para uma visão geral detalhada da solução, consulte **💡 [A Mais Simples Alta Disponibilidade Microsoft SQL Server: Replicação Síncrona e Failover de 2 Nós](</pt-pt/solutions/sql-server-high-availability-synchronous-replication-failover/>)**.

## Instalação da solução SafeKit/Microsoft SQL Server no Windows (sqlserver.safe) {#installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe}

### Pré-requisitos {#prerequisites}

  * É necessário ter Microsoft SQL Server instalado em 2 nós (máquinas virtuais ou servidores físicos).
  * SafeKit funciona com todas as versões do SQL, incluindo o SQL Express.


  * As [bases de dados do sistema SQL](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/system-databases>) (como master.mdf e mastlog.ldf) devem estar localizadas nos mesmos diretórios em ambos os nós. Os diretórios serão configurados como replicados no passo 4 da configuração passo a passo.
  * O SQL também deve ser instalado no mesmo local no sistema de ficheiros em ambos os nós, porque a [base de dados de recursos SQL](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/resource-database>) de apenas leitura está localizada no binário e é necessária para a comutação de falha. Esta base de dados não precisa de ser replicada.
  * As bases de dados de utilizador SQL (.mdf e .ldf) devem estar localizadas nos mesmos diretórios em ambos os nós. Os diretórios serão configurados como replicados no passo 4 da configuração passo a passo.



{{%  insert-safekit-installation-package-windows-pt-pt app="Microsoft SQL Server" mod="sqlserver"  %}}

{{%  insert-safekit-82-installation-module-windows-pt-pt app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Configuração passo a passo da solução SafeKit/Microsoft SQL Server {#step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution}


{{%  insert-safekit-82-configuration-pt-pt app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Demonstração da solução mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-pt-pt  %}}

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}