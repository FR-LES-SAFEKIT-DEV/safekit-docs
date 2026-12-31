---
title: "Cluster ativo-ativo com replicação em tempo real"
canonical: "https://safekit.eviden.com/pt-br/architectures/active-active-cluster-real-time-replication/"
description: "Cluster SafeKit ativo-ativo: dois servidores fazem backup um do outro com vários módulos mirror, replicação síncrona e failover mútuo."
category: "architectures"
lang: "pt-br"
topics: "Como funciona um cluster ativo-ativo com replicação em tempo real?"
hashpart: "how-the-active-active-cluster-with-real-time-replication-works"
translation: "translate_md 2026-11-21.1 | glossaire 2026-11-21.9 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-active-active-cluster-real-time-replication.jpg"
display_image: "/images/en/safekit-active-active-cluster-real-time-replication.webp"
image_alt: "Cluster ativo-ativo com SafeKit: dois servidores executam cada um seu próprio aplicativo, com replicação em tempo real e failover mútuo"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Cluster ativo-ativo com replicação em tempo real {#active-active-cluster-with-real-time-replication}

<div class="hero">

<div class="hero-copy">

Cluster SafeKit ativo-ativo: dois servidores se protegem mutuamente com vários módulos mirror, replicação síncrona e failover mútuo no Windows e Linux.

</div>

![Cluster ativo-ativo com SafeKit: dois servidores executam cada um seu próprio aplicativo, com replicação em tempo real e failover mútuo](/images/en/safekit-active-active-cluster-real-time-replication.webp)

</div>

## Como funciona um cluster ativo-ativo com replicação em tempo real? {#how-the-active-active-cluster-with-real-time-replication-works}

### Cluster Ativo-Ativo com Replicação em Tempo Real {#active--active-cluster-with-real-time-replication}

Dois servidores executam aplicativos e fazem backup um do outro. Isso é chamado de failover mútuo: cada servidor é o backup do outro servidor. Cada aplicativo usa seus próprios diretórios de arquivos replicados.


![Cluster ativo-ativo SafeKit com replicação em tempo real](/images/en/safekit-mirror-mirror-300-1.png "w:300")


Se um servidor falhar em um cluster ativo-ativo, todos os aplicativos serão executados no servidor restante. Quando o servidor com falha for reiniciado, cada aplicativo retornará ao seu servidor primário padrão.

### Como funciona? {#how-it-works}

Para configurar um cluster ativo-ativo com SafeKit, basta implantar dois módulos mirror com replicação em tempo real. Cada módulo mirror tem sua própria configuração: um endereço IP virtual, diretórios replicados em tempo real e scripts de reinicialização.

Observações:

  * Ambas as aplicações (Appli1 e Appli2) devem ser instaladas em cada servidor para failover da aplicação.
  * Essa arquitetura não se limita a dois aplicativos. Você pode implantar até 25 módulos de aplicativos nos mesmos dois servidores.
  * Cada módulo mirror tem seu próprio endereço IP virtual, seus próprios diretórios de arquivos replicados e seus próprios scripts de recuperação.


### Por que um cluster ativo-ativo é especialmente adequado para máquinas virtuais e contêineres? {#why-active-active-suits-virtual-machines-and-containers}

Um cluster ativo-ativo é especialmente adequado para aplicações executadas em máquinas virtuais Hyper-V ou KVM, ou em contêineres Docker ou Podman. Após um failover, todas as aplicações são executadas no mesmo servidor. Isolada em sua própria máquina virtual ou em seu próprio contêiner, cada aplicação não pode interferir nas outras: nenhum conflito de portas, arquivos, bibliotecas, versões ou configurações do sistema.

Soluções SafeKit para esses ambientes:

  * [Alta disponibilidade do Hyper-V](</pt-br/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilidade do KVM](</pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilidade do Docker](</pt-br/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Alta disponibilidade do Podman](</pt-br/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


### Exemplo de um cluster ativo-ativo {#example-of-an-active-active-cluster}

A solução [Hyper-V](</pt-br/solutions/hyper-v-replication-automatic-failover-load-balancing/>) ou [KVM](</pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>) é um exemplo de um cluster ativo-ativo. Essa solução fornece replicação, failover automático e balanceamento de carga de máquinas virtuais. Neste cluster, N módulos mirror replicam N máquinas virtuais entre dois servidores físicos.

Nesta configuração, cada módulo mirror replica uma máquina virtual completa e a reinicia caso ocorra uma falha.

Este tipo de módulo não precisa de um endereço IP virtual. Quando a máquina virtual é reiniciada no outro servidor, o seu próprio endereço IP é movido automaticamente com ela.

Nessa arquitetura, o aplicativo crítico é instalado dentro de uma máquina virtual.


{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}