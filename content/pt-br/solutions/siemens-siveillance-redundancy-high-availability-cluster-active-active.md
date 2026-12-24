---
title: "Siemens Siveillance Suite: redundância com failover automático"
canonical: "https://safekit.eviden.com/pt-br/solutions/siemens-siveillance-redundancy-high-availability-cluster-active-active/"
description: "Alta disponibilidade para a suíte Siemens Siveillance: o SafeKit replica máquinas virtuais Hyper-V entre dois servidores ativos com failover automático."
category: "solutions"
lang: "pt-br"
topics: "SafeKit: cluster Hyper-V de 2 nós sem SAN, Como funciona o cluster Hyper-V do SafeKit?, Limitações SafeKit de Alta Disponibilidade, Comparação: SafeKit e o clustering nativo do Hyper-V, Guia em vídeo: configurar um cluster Hyper-V do SafeKit, Como o SafeKit implementa um cluster de alta disponibilidade para Siemens Siveillance sem SAN?, SafeKit uma solução reconhecida no mercado de segurança"
hashpart: "safekit-hyperv-tco, safekit-hyperv-ha-how-it-works, safekit-ha-limitations, safekit-hyperv-ha-comparison, videoguide-safekit-hyperv-cluster, safekit-hyperv-ha-cluster, safekit-a-recognized-solution-on-the-security-market"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "Sala de controle de videomonitoramento protegida pelo SafeKit: painel de vídeo e câmeras conectados a dois servidores redundantes com replicação em tempo real"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Siemens Siveillance"]
videos:
  - id: "foo6YKg5Dmw"
    name: "SafeKit HA: 5-Minute Hyper-V Cluster Deployment"
    description: "SafeKit demonstration. Deploy and manage a Hyper-V cluster with real-time replication of entire virtual machines and automatic failover.0:00 Deploy and manag..."
    uploadDate: "2026-02-26"
    duration: 315
---

# Siemens Siveillance Suite: redundância com failover automático {#siemens-siveillance-suite-redundancy-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

Alta disponibilidade para a suíte Siemens Siveillance: o SafeKit replica máquinas virtuais Hyper-V entre dois servidores ativos com failover automático.

Explore a solução e os detalhes de configuração abaixo.

</div>

![Sala de controle de videomonitoramento protegida pelo SafeKit: painel de vídeo e câmeras conectados a dois servidores redundantes com replicação em tempo real](/images/en/safekit-high-availability-solutions-vms.webp)

</div>


{{%  insert-safekit-hyperv-solution-mirror-pt-br app="Siemens Siveillance"  %}}
 

### Notas {#notes}

  * Para Siveillance VMS e os servidores de gravação, use o mecanismo de failover integrado e não SafeKit. Os gravadores podem ser executados no nível do host em ambos os servidores físicos ou em 2 máquinas virtuais em ambos os servidores físicos (não replicados pelo SafeKit).
  * Existe outra solução para o **💡 [Siemens Siveillance VMS](</pt-br/solutions/siemens-siveillance-vms-the-simplest-high-availability-cluster-between-two-redundant-servers/>)** no nível do aplicativo que pode funcionar em qualquer infraestrutura (servidores físicos, qualquer hipervisor, incluindo **VMware**...).



{{%  insert-safekit-siemens-license-pt-br app="Siemens Desigo CC"  %}}

{{%  insert-safekit-security-case-pt-br  %}}

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}