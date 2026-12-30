---
title: "Balanceamento de carga Microsoft NLB e alternativa SafeKit"
canonical: "https://safekit.eviden.com/pt-pt/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "O Microsoft NLB está preterido: SafeKit comparado com SLB, HAProxy, NGINX, Keepalived e balanceadores de carga de hardware, sem ajustes nos switches."
category: "best-practises"
lang: "pt-pt"
topics: "Modo multicast do Microsoft NLB, Multicast do Microsoft NLB com IGMP, Modo unicast do Microsoft NLB, Alternativa com SafeKit, Comparação de soluções de balanceamento de carga, Como funciona o cluster farm SafeKit para Windows?, FAQ: alternativas ao Microsoft NLB"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, load-balancing-solutions-compared, safekit-farm-cluster, faq-microsoft-nlb-alternatives"
image: "/images/en/safekit-microsoft-nlb-alternative.jpg"
display_image: "/images/en/safekit-microsoft-nlb-alternative.webp"
image_alt: "O Microsoft NLB exige que um administrador de rede configure o router, enquanto o cluster farm SafeKit distribui o tráfego por três servidores sem configuração de rede"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "O Microsoft NLB está preterido: quais são as alternativas?", "answer": "**A Microsoft sugere o Software Load Balancer (SLB), que requer uma infraestrutura Software Defined Networking (SDN).** O NLB está preterido no Windows Server: continua incluído e suportado, mas já não é desenvolvido e poderá ser removido numa versão futura. Outras alternativas colocam uma camada de balanceamento de carga dedicada à frente dos servidores: proxies inversos HAProxy ou NGINX ou Linux Virtual Server, com Keepalived para o endereço IP virtual, balanceadores de carga de hardware ou balanceadores de carga na nuvem. O SafeKit mantém a arquitetura do NLB: filtros de rede nos servidores de aplicações partilham o tráfego de um endereço IP virtual, sem servidor de balanceamento de carga adicional e sem configuração especial de switches ou routers na mesma rede de camada 2 e sub-rede IP. O SafeKit funciona em Windows e Linux e também reinicia a aplicação quando deteta uma falha."}]
schemaMentions: [{"name": "Microsoft Network Load Balancing", "maker": "Microsoft"}, {"name": "Microsoft Software Load Balancer", "maker": "Microsoft"}, {"name": "HAProxy", "maker": "HAProxy Technologies"}, {"name": "Keepalived", "maker": "Keepalived project"}, {"name": "NGINX", "maker": "F5"}, {"name": "F5 BIG-IP", "maker": "F5", "type": "Product"}, {"name": "NetScaler ADC", "maker": "Cloud Software Group", "type": "Product"}, {"name": "Progress Kemp LoadMaster", "maker": "Progress Software", "type": "Product"}, {"name": "Azure Load Balancer", "maker": "Microsoft"}, {"name": "AWS Network Load Balancer", "maker": "Amazon Web Services"}]
---

# Balanceamento de carga Microsoft NLB e alternativa SafeKit {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

O balanceamento Microsoft NLB pode exigir ajustes especiais de switches ou routers. O SafeKit dispensa-os na mesma rede de camada 2 e sub-rede IP. Com o SafeKit, tal como com o Microsoft NLB, são os próprios servidores de aplicações que partilham o tráfego do endereço IP virtual: não é necessário qualquer servidor de balanceamento de carga adicional.

</div>

![O Microsoft NLB exige que um administrador de rede configure o router, enquanto o cluster farm SafeKit distribui o tráfego por três servidores sem configuração de rede](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Requisitos de configuração de rede do Microsoft NLB comparados com o balanceamento de carga SafeKit na mesma rede de camada 2](/images/pt-pt/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

O Microsoft Network Load Balancing (NLB) distribui o tráfego de entrada entre servidores Windows através de um endereço IP virtual partilhado. Suporta três modos de funcionamento: **unicast**, **multicast** e **multicast com IGMP**. Cada modo tem requisitos de rede diferentes, quer os servidores sejam físicos ou virtuais. Consoante o modo e a infraestrutura de rede, o NLB exige uma configuração especial dos switches ou routers. Em contrapartida, o SafeKit não exige qualquer configuração especial dos switches ou routers, desde que todos os servidores do cluster partilhem a mesma rede de camada 2 e sub-rede IP.

A Microsoft já não desenvolve o NLB: a funcionalidade consta como preterida em [Funcionalidades removidas ou já não desenvolvidas no Windows Server](<https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server>), com o Software Load Balancer (SLB) para Software Defined Networking (SDN) como alternativa sugerida. Uma funcionalidade preterida continua incluída no Windows Server e continua suportada, mas poderá ser removida numa versão futura.

## Modo multicast do Microsoft NLB {#microsoft-nlb-multicast-mode}

No modo multicast, o NLB associa o endereço IP virtual do cluster a um endereço MAC multicast. Cada servidor mantém o endereço MAC do seu próprio adaptador de rede.

A infraestrutura de rede tem de ser configurada para entregar o tráfego a todos os nós do cluster:

  * **Entrada ARP estática:** no router ou switch de camada 3 que encaminha o tráfego para o endereço IP virtual, associe esse endereço IP ao endereço MAC multicast do NLB.
  * **Entradas estáticas de encaminhamento MAC:** nos switches, associe o endereço MAC multicast às portas que conduzem aos nós do cluster. Para servidores virtuais, inclua os uplinks dos hipervisores correspondentes.

As entradas ARP associam endereços IP a endereços MAC; as entradas de encaminhamento MAC associam endereços MAC às portas dos switches. São configurações diferentes. Sem a configuração adequada, os switches podem inundar portas desnecessárias com tráfego ou descartar pacotes.

## Multicast do Microsoft NLB com IGMP {#microsoft-nlb-igmp-multicast-mode}

No modo multicast com IGMP, os nós NLB anunciam a sua pertença a um grupo multicast. Os switches com **IGMP snooping** podem utilizar estes anúncios para identificar as portas que necessitam do tráfego do cluster, em vez de dependerem de entradas estáticas de encaminhamento MAC configuradas manualmente.

Este modo exige equipamentos de rede compatíveis e um ambiente IGMP corretamente configurado. Não elimina automaticamente todos os requisitos de ARP ou encaminhamento: consulte as orientações do fabricante dos switches e routers.

## Modo unicast do Microsoft NLB {#microsoft-nlb-unicast-mode}

No modo unicast, o NLB substitui o endereço MAC de cada adaptador de rede do lado do cluster por um endereço MAC comum ao cluster.

Este modo é simples de configurar, mas os switches não conseguem aprender uma única porta de destino para o tráfego do cluster da forma habitual. Podem, por isso, encaminhar esse tráfego para várias portas. Esta **inundação unicast (unicast flooding)** pode consumir largura de banda fora do cluster. Uma VLAN dedicada pode limitar o seu impacto.

Em ambientes virtuais, o switch virtual também tem de suportar o comportamento dos endereços MAC exigido pelo NLB. As configurações adicionais dependem do hipervisor; por exemplo, o Hyper-V exige a falsificação de endereços MAC para esta configuração.

Para conhecer os requisitos dos três modos, consulte a documentação da Microsoft [Configurar a infraestrutura de rede para suportar o modo de funcionamento do NLB](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-network-to-support-nlb-operation-mode>).

## Alternativa com SafeKit {#alternative-with-safekit}

O SafeKit fornece balanceamento de carga de rede por software e failover automático através de um [endereço IP virtual](</pt-pt/best-practises/how-a-virtual-ip-address-works/>). A aplicação é executada em vários servidores e os filtros de rede desses servidores distribuem as ligações de entrada.

Ao contrário do modo multicast do Microsoft NLB, o SafeKit não exige configuração multicast nem entradas ARP estáticas para o cluster. Isto simplifica a implementação nas infraestruturas físicas e virtuais suportadas.

O SafeKit exige que todos os servidores do cluster estejam na mesma rede de camada 2 e sub-rede IP: uma LAN ou uma VLAN estendida entre locais remotos. Não exige qualquer configuração especial dos switches ou routers.

Consulte [Testar o endereço IP virtual de um cluster farm SafeKit](</pt-pt/best-practises/test-load-balancing-vip-farm/>) para verificar a distribuição das ligações e o reencaminhamento do IP virtual quando muda o servidor de distribuição.

## Comparação de soluções de balanceamento de carga {#load-balancing-solutions-compared}

O Microsoft NLB e o SafeKit distribuem a carga nos próprios servidores de aplicações. As restantes soluções utilizam uma camada de balanceamento de carga dedicada à frente dos servidores de aplicações:

| Solução | Arquitetura | Principais requisitos |
|---|---|---|
| Microsoft Network Load Balancing (NLB) | Filtro de rede em cada servidor de aplicações, apenas Windows | Ajustes de switches ou routers consoante o modo: entradas ARP e de reencaminhamento MAC estáticas, IGMP snooping ou inundação unicast. Preterido no Windows Server |
| Cluster farm do SafeKit | Filtro de rede em cada servidor de aplicações, Windows e Linux | Servidores na mesma rede de camada 2 e sub-rede IP, sem configuração especial de switches ou routers |
| Microsoft Software Load Balancer (SLB) | Máquinas virtuais multiplexadoras (MUX) recebem o tráfego do endereço IP virtual | Infraestrutura SDN com Network Controller e routers que aprendem os endereços IP virtuais dos MUX através de BGP |
| HAProxy ou NGINX com Keepalived | Servidores de proxy inverso à frente dos servidores de aplicações | Geralmente dois servidores de balanceamento de carga adicionais. O Keepalived (VRRP) move o endereço IP virtual entre eles |
| Linux Virtual Server (LVS/IPVS) com Keepalived | Balanceamento de carga de camada 4 no kernel Linux de servidores diretores | Geralmente dois servidores diretores, com Keepalived (VRRP) para o endereço IP virtual |
| Balanceadores de carga de hardware como F5 BIG-IP, NetScaler ADC ou Kemp LoadMaster | Appliances dedicados, geralmente implementados em pares redundantes | Consulte [Clustering de software vs. clustering de hardware](</pt-pt/best-practises/clustering-software-vs-hardware-clustering/>) |
| Balanceadores de carga na nuvem como Azure Load Balancer ou AWS Network Load Balancer | Serviço gerido do fornecedor de nuvem | Disponíveis apenas na plataforma de nuvem correspondente |


{{%  insert-safekit-farm-pt-pt app="Windows"  %}}

## FAQ: alternativas ao Microsoft NLB {#faq-microsoft-nlb-alternatives}

### O Microsoft NLB está preterido: quais são as alternativas? {#microsoft-nlb-is-deprecated-what-are-the-alternatives}

**A Microsoft sugere o Software Load Balancer (SLB), que requer uma infraestrutura Software Defined Networking (SDN).** O NLB está preterido no Windows Server: continua incluído e suportado, mas já não é desenvolvido e poderá ser removido numa versão futura. Outras alternativas colocam uma camada de balanceamento de carga dedicada à frente dos servidores: proxies inversos HAProxy ou NGINX ou Linux Virtual Server, com Keepalived para o endereço IP virtual, balanceadores de carga de hardware ou balanceadores de carga na nuvem. O SafeKit mantém a arquitetura do NLB: filtros de rede nos servidores de aplicações partilham o tráfego de um endereço IP virtual, sem servidor de balanceamento de carga adicional e sem configuração especial de switches ou routers na mesma rede de camada 2 e sub-rede IP. O SafeKit funciona em Windows e Linux e também reinicia a aplicação quando deteta uma falha.

Microsoft, Windows Server e Azure são marcas comerciais da Microsoft Corporation. HAProxy é uma marca comercial da HAProxy Technologies, LLC. F5, BIG-IP e NGINX são marcas comerciais da F5, Inc. NetScaler é uma marca comercial da Cloud Software Group, Inc. Progress, Kemp e LoadMaster são marcas comerciais da Progress Software Corporation. AWS é uma marca comercial da Amazon.com, Inc. ou das suas afiliadas.

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}