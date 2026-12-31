---
title: "Cluster ativo-ativo com replicação em tempo real"
canonical: "https://safekit.eviden.com/pt-pt/architectures/active-active-cluster-real-time-replication/"
description: "Cluster SafeKit ativo-ativo: dois servidores fazem cópias de segurança um do outro com vários módulos mirror, replicação síncrona e failover mútuo."
category: "architectures"
lang: "pt-pt"
topics: "Como funciona um cluster ativo-ativo com replicação em tempo real?"
hashpart: "how-the-active-active-cluster-with-real-time-replication-works"
translation: "translate_md 2026-11-21.1 | glossaire 2026-11-21.9 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-active-active-cluster-real-time-replication.jpg"
display_image: "/images/en/safekit-active-active-cluster-real-time-replication.webp"
image_alt: "Cluster ativo-ativo com SafeKit: dois servidores executam cada um a sua própria aplicação, com replicação em tempo real e failover mútuo"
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

Cluster SafeKit ativo-ativo: dois servidores protegem-se mutuamente com vários módulos mirror, replicação síncrona e failover mútuo em Windows e Linux.

</div>

![Cluster ativo-ativo com SafeKit: dois servidores executam cada um a sua própria aplicação, com replicação em tempo real e failover mútuo](/images/en/safekit-active-active-cluster-real-time-replication.webp)

</div>

## Como funciona um cluster ativo-ativo com replicação em tempo real? {#how-the-active-active-cluster-with-real-time-replication-works}

### Cluster Ativo-Ativo com Replicação em Tempo Real {#active--active-cluster-with-real-time-replication}

Dois servidores executam aplicações e fazem cópias de segurança um do outro. Isto chama-se failover mútuo: cada servidor é a cópia de segurança do outro servidor. Cada aplicação utiliza os seus próprios diretórios de ficheiros replicados.


![Cluster ativo-ativo SafeKit com replicação em tempo real](/images/en/safekit-mirror-mirror-300-1.png "w:300")


Se um servidor falhar num cluster ativo-ativo, todas as aplicações são executadas no servidor restante. Quando o servidor que falhou é reiniciado, cada aplicação regressa ao seu servidor primário predefinido.

### Como funciona? {#how-it-works}

Para configurar um cluster ativo-ativo com SafeKit, basta implementar dois módulos mirror com replicação em tempo real. Cada módulo mirror tem a sua própria configuração: um endereço IP virtual, diretórios replicados em tempo real e scripts de reinicialização.

Notas:

  * Ambas as aplicações (Appli1 e Appli2) devem ser instaladas em cada servidor para failover da aplicação.
  * Esta arquitetura não se limita a duas aplicações. É possível implementar até 25 módulos de aplicação nos mesmos dois servidores.
  * Cada módulo mirror tem o seu próprio endereço IP virtual, os seus próprios diretórios de ficheiros replicados e os seus próprios scripts de recuperação.


### Porque é que um cluster ativo-ativo é particularmente adequado para máquinas virtuais e contentores? {#why-active-active-suits-virtual-machines-and-containers}

Um cluster ativo-ativo é particularmente adequado para aplicações executadas em máquinas virtuais Hyper-V ou KVM, ou em contentores Docker ou Podman. Após um failover, todas as aplicações são executadas no mesmo servidor. Isolada na sua própria máquina virtual ou no seu próprio contentor, cada aplicação não pode interferir com as outras: nenhum conflito de portas, ficheiros, bibliotecas, versões ou definições do sistema.

Soluções SafeKit para estes ambientes:

  * [Alta disponibilidade do Hyper-V](</pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilidade do KVM](</pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilidade do Docker](</pt-pt/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Alta disponibilidade do Podman](</pt-pt/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


### Exemplo de um Cluster Ativo-Ativo {#example-of-an-active-active-cluster}

A solução [Hyper-V](</pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/>) ou [KVM](</pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>) é um exemplo de um cluster ativo-ativo. Esta solução oferece replicação, failover automático e balanceamento de carga de máquinas virtuais. Neste cluster, N módulos mirror replicam N máquinas virtuais entre dois servidores físicos.

Nesta configuração, cada módulo mirror replica uma máquina virtual completa e reinicia-a caso ocorra uma falha.

Este tipo de módulo não necessita de um endereço IP virtual. Quando a máquina virtual é reiniciada no outro servidor, o seu próprio endereço IP é transferido automaticamente com ela.

Nesta arquitetura, a aplicação crítica é instalada dentro de uma máquina virtual.


{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}