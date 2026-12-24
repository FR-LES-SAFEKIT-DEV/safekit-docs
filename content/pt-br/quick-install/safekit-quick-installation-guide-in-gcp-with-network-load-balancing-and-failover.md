---
title: "Instalar SafeKit para balanceamento de carga de Google Cloud (farm.safe)"
canonical: "https://safekit.eviden.com/pt-br/quick-install/safekit-quick-installation-guide-in-gcp-with-network-load-balancing-and-failover/"
description: "Guia passo a passo: instale o módulo SafeKit farm.safe no Google Cloud, onde ele verifica a integridade da aplicação para o balanceador de carga GCP e trata o failover."
category: "quick-install"
lang: "pt-br"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para GCP, Limitações SafeKit de Alta Disponibilidade, Visão geral da solução SafeKit/GCP, Instalação da solução SafeKit/GCP no Windows e Linux (farm.safe), Configuração passo a passo da solução SafeKit/GCP, Demonstração da solução farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--gcp-solution, installation-of-the-safekit--gcp-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--gcp-solution, demonstration-of-the-safekit-farm-solution"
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
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Deploying High-Availability Farm Clusters"
    description: "In this demonstration, we will show how SafeKit implements a farm cluster with network load balancing and automatic failover.0:00 Deploy and manage a farm cl..."
    uploadDate: "2026-02-26"
    duration: 304
---

# Instalar SafeKit para balanceamento de carga de Google Cloud (farm.safe) {#install-safekit-for-google-cloud-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Guia passo a passo: instale o módulo SafeKit farm.safe no Google Cloud, onde ele verifica a integridade da aplicação para o balanceador de carga GCP e trata o failover.

Siga as etapas abaixo para configurar o SafeKit no seu ambiente de nuvem.

</div>

![Alta disponibilidade em nuvem com SafeKit: dois servidores em duas zonas de disponibilidade de nuvem com replicação em tempo real e failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![Instalar SafeKit para balanceamento de carga de Google Cloud (farm.safe)](/images/pt-br/safekit-farm-gcp-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-pt-br app="GCP" mod="farm"  %}}
 

## Visão geral da solução SafeKit/GCP {#overview-of-the-safekit--gcp-solution}

A solução é descrita aqui: **💡 [SafeKit: Balanceamento de Carga e cluster <span class="notranslate farm-term" translate="no">farm</span> Alta Disponibilidade de Aplicações do Google GCP](</pt-br/solutions/gcp-load-balancing-cluster-failover/>)**.

## Instalação da solução SafeKit/GCP no Windows e Linux (farm.safe) {#installation-of-the-safekit--gcp-solution-on-windows-and-linux-farmsafe}

### Configuração do balanceador de carga do Google GCP {#configuration-of-the-google-gcp-load-balancer}

O balanceador de carga deve ser configurado com um endereço IP virtual.  
E o balanceador de carga deve ser configurado para enviar pacotes de verificação de integridade periodicamente para os nós.  
Para isso, SafeKit oferece uma verificação de integridade que é executada dentro dos nós e que

  * retorna OK quando o estado do módulo <span class="notranslate farm-term" translate="no">farm</span> é UP (verde)
  * retorna NÃO ENCONTRADO em todos os outros estados


Você deve configurar o balanceador de carga do Google GCP com:

  * Protocolo HTTP
  * porta 9010, a porta do servidor web SafeKit
  * URL /var/modules/farm/ready.txt (se <span class="notranslate farm-term" translate="no">farm</span> for o nome do módulo que você implantará mais tarde)


Para mais informações, consulte [a configuração do balanceador de carga do Google GCP](<https://docs.cloud.google.com/load-balancing/docs/>).


⚠️ Não configure um endereço IP virtual e regras de balanceamento de carga na etapa 4 da configuração passo a passo abaixo. O endereço IP virtual e as regras de balanceamento de carga já estão definidos no balanceador de carga do Google GCP. A configuração de um IP virtual e regras de balanceamento de carga na etapa 4 é útil apenas para configuração local.

### Configuração da segurança da rede Google GCP {#configuration-of-the-google-gcp-network-security}

A segurança da rede deve ser configurada para permitir comunicações para os seguintes protocolos e portas:

  * UDP - 4800 para o serviço safeadmin (entre os nós SafeKit)
  * UDP - 4803 para os heartbeats dentro do módulo <span class="notranslate farm-term" translate="no">farm</span> (entre os nós SafeKit)
  * TCP – 9010 para a verificação de integridade do balanceador de carga e para o console da web SafeKit em execução no modo http
  * TCP – 9001 para configurar o modo https para o console
  * TCP – 9453 para o console web SafeKit em execução no modo https



{{%  insert-safekit-installation-package-windows-pt-br app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-pt-br app="" mod="mirror"  %}}
 

Observação: o módulo genérico **farm.safe** que você vai configurar é entregue dentro do pacote.

## Configuração passo a passo da solução SafeKit/GCP {#step-by-step-configuration-of-the-safekit--gcp-solution}


{{%  insert-safekit-82-farm-configuration-pt-br app="" mod="farm"  %}}
 

## Demonstração da solução <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-pt-br  %}}

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}