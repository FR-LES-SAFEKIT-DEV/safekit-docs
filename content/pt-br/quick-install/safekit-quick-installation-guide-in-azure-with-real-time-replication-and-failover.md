---
title: "Instalar SafeKit para alta disponibilidade de Azure (mirror.safe)"
canonical: "https://safekit.eviden.com/pt-br/quick-install/safekit-quick-installation-guide-in-azure-with-real-time-replication-and-failover/"
description: "Guia passo a passo: instale o módulo SafeKit mirror.safe no Azure para replicação em tempo real e failover entre duas máquinas virtuais Windows ou Linux."
category: "quick-install"
lang: "pt-br"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para Azure, Limitações SafeKit de Alta Disponibilidade, Visão geral da solução mirror SafeKit/Azure, Instalação da solução mirror SafeKit/Azure no Windows e Linux (mirror.safe), Configuração passo a passo da solução mirror SafeKit/Azure, Demonstração da solução mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-mirror-solution, installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--azure-mirror-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 30 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Alta disponibilidade em nuvem com SafeKit: dois servidores em duas zonas de disponibilidade de nuvem com replicação em tempo real e failover"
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

# Instalar SafeKit para alta disponibilidade de Azure (mirror.safe) {#install-safekit-for-azure-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guia passo a passo: instale o módulo SafeKit mirror.safe no Azure para replicação em tempo real e failover entre duas máquinas virtuais Windows ou Linux.

Siga as etapas abaixo para configurar o SafeKit no seu ambiente de nuvem.

</div>

![Alta disponibilidade em nuvem com SafeKit: dois servidores em duas zonas de disponibilidade de nuvem com replicação em tempo real e failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![Instalar SafeKit para alta disponibilidade de Azure (mirror.safe)](/images/pt-br/safekit-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-pt-br app="Azure" mod="mirror"  %}}
 

## Visão geral da solução mirror SafeKit/Azure {#overview-of-the-safekit--azure-mirror-solution}

A solução é descrita aqui: **💡 [Alta Disponibilidade Microsoft Azure: Replicação Síncrona e Failover SafeKit](</pt-br/solutions/azure-high-availability-cluster-synchronous-replication-failover/>)**.

## Instalação da solução mirror SafeKit/Azure no Windows e Linux (mirror.safe) {#installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe}

### Configuração do balanceador de carga Microsoft Azure {#configuration-of-the-microsoft-azure-load-balancer}

O balanceador de carga deve ser configurado se você quiser implementar um endereço IP virtual.  
E o balanceador de carga deve ser configurado para enviar pacotes de verificação de integridade periodicamente para os nós.  
Para isso, SafeKit oferece uma verificação de integridade que é executada dentro dos nós e que

  * retorna OK quando o estado do módulo mirror é PRIM (verde) ou ALONE (verde)
  * retorna NÃO ENCONTRADO em todos os outros estados


Você deve configurar o balanceador de carga Microsoft Azure com:

  * Protocolo HTTP
  * porta 9010, a porta do servidor web SafeKit
  * URL /var/modules/mirror/ready.txt (se mirror for o nome do módulo que você implantará mais tarde)


Para obter mais informações, consulte [a configuração do balanceador de carga Microsoft Azure](<https://learn.microsoft.com/en-us/azure/load-balancer/>). 


⚠️ Não configure um endereço IP virtual na etapa 4 da configuração passo a passo abaixo. O endereço IP virtual já está definido no balanceador de carga Microsoft Azure. A configuração de um IP virtual na etapa 4 é útil apenas para configuração local.

### Configuração da segurança da rede Microsoft Azure {#configuration-of-the-microsoft-azure-network-security}

A segurança da rede deve ser configurada para permitir comunicações para os seguintes protocolos e portas:

  * UDP - 4800 para o serviço safeadmin (entre os nós SafeKit)
  * UDP - 8888 para o heartbeat do módulo (entre os nós SafeKit)
  * TCP – 5600 para o módulo de replicação de arquivos em tempo real (entre os nós SafeKit)
  * TCP – 9010 para a verificação de integridade do balanceador de carga e para o console da web SafeKit em execução no modo http
  * TCP – 9001 para configurar o modo https para o console
  * TCP – 9453 para o console web SafeKit em execução no modo https



{{%  insert-safekit-installation-package-windows-pt-br app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-pt-br app="" mod="mirror"  %}}
 

Observação: o módulo genérico **mirror.safe** que você vai configurar é entregue dentro do pacote.

## Configuração passo a passo da solução mirror SafeKit/Azure {#step-by-step-configuration-of-the-safekit--azure-mirror-solution}


{{%  insert-safekit-82-configuration-pt-br app="Windows" mod="mirror"  %}}
 

## Demonstração da solução mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-pt-br  %}}

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}