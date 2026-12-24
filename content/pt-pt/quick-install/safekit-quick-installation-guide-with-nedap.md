---
title: "Instalar SafeKit: alta disponibilidade de Nedap AEOS (nedap.safe)"
canonical: "https://safekit.eviden.com/pt-pt/quick-install/safekit-quick-installation-guide-with-nedap/"
description: "Guia passo a passo: instale o módulo SafeKit nedap.safe para replicação em tempo real e failover automático do controlo de acessos Nedap AEOS em Windows."
category: "quick-install"
lang: "pt-pt"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para Nedap, Limitações de Alta Disponibilidade SafeKit, Visão geral da solução SafeKit/Nedap, Instalação da solução SafeKit/Nedap no Windows (nedap.safe), Configuração passo a passo da solução SafeKit/Nedap, Demonstração da solução mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nedap-solution, installation-of-the-safekit--nedap-solution-on-windows-nedapsafe, step-by-step-configuration-of-the-safekit--nedap-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 30 expressions"
image: "/images/en/safekit-high-availability-solutions-eacs.jpg"
display_image: "/images/en/safekit-high-availability-solutions-eacs.webp"
image_alt: "Controlo de acesso eletrónico protegido pelo SafeKit: leitor de cartões e torniquete ligados a dois servidores redundantes com replicação em tempo real"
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

# Instalar SafeKit: alta disponibilidade de Nedap AEOS (nedap.safe) {#install-safekit-for-nedap-aeos-high-availability-nedapsafe}

<div class="hero">

<div class="hero-copy">

Guia passo a passo: instale o módulo SafeKit nedap.safe para replicação em tempo real e failover automático do controlo de acessos Nedap AEOS em Windows.

Consulte as informações abaixo para mais detalhes.

</div>

![Controlo de acesso eletrónico protegido pelo SafeKit: leitor de cartões e torniquete ligados a dois servidores redundantes com replicação em tempo real](/images/en/safekit-high-availability-solutions-eacs.webp)

</div>

![Instalar SafeKit: alta disponibilidade de Nedap AEOS (nedap.safe)](/images/pt-pt/safekit-nedap-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-pt-pt app="Nedap" mod="nedap"  %}}
 

**📘 [Configuração do Nedap AOES com SafeKit (PDF)](</downloads/docs/NEDAP_AEOS_CLUSTER_SAFEKIT.pdf>)** : todos os detalhes estão neste documento.

## Visão geral da solução SafeKit/Nedap {#overview-of-the-safekit--nedap-solution}

A solução é descrita aqui: **💡 [A mais simples alta disponibilidade Nedap: replicação síncrona e failover de 2 nós](</pt-pt/solutions/nedap-high-availability-synchronous-replication-failover/>)**.

## Instalação da solução SafeKit/Nedap no Windows (nedap.safe) {#installation-of-the-safekit--nedap-solution-on-windows-nedapsafe}

### Pré-requisitos {#prerequisites}

  * É necessário ter Nedap AEOS e o SQL instalados em 2 nós (máquinas virtuais ou servidores físicos).
  * Com SQL Server no mesmo nó que o Nedap AEOS, configure a ligação do Nedap AEOS ao SQL com o endereço IP virtual e não com o endereço IP físico do servidor. Caso contrário, a comutação por falha não funcionará. SQL Server pode ser externo, consulte a nota abaixo.


ℹ️ Nota: SQL Server pode ser externo. Neste caso, no passo 4, durante a configuração passo a passo:

  * remover a replicação das pastas de dados e de registos do SQL,
  * Remova o verificador de processos em sqlservr.exe,
  * remover o MSSQLServer da macro SERVIÇOS.


Pode implementar a redundância do SQL Server externo com 💡 [SafeKit e o módulo sqlserver.safe](</pt-pt/solutions/sql-server-high-availability-synchronous-replication-failover/>). Neste caso, configure a ligação do Nedap AEOS ao SQL com o endereço IP virtual do módulo sqlserver.safe.


{{%  insert-safekit-installation-package-windows-pt-pt app="Nedap AEOS and SQL" mod="nedap"  %}}

{{%  insert-safekit-82-installation-module-windows-pt-pt app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## Configuração passo a passo da solução SafeKit/Nedap {#step-by-step-configuration-of-the-safekit--nedap-solution}


{{%  insert-safekit-82-configuration-pt-pt app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## Demonstração da solução mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-pt-pt  %}}

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}