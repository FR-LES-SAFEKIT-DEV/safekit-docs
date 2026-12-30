---
title: "Balanceamento de carga Microsoft NLB e alternativa SafeKit"
canonical: "https://safekit.eviden.com/pt-br/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "O Microsoft NLB está preterido: SafeKit comparado ao SLB, HAProxy, NGINX, Keepalived e balanceadores de carga de hardware, sem ajustes nos switches."
category: "best-practises"
lang: "pt-br"
topics: "Modo multicast do Microsoft NLB, Multicast do Microsoft NLB com IGMP, Modo unicast do Microsoft NLB, Alternativa com SafeKit, Comparação de soluções de balanceamento de carga, Como funciona o cluster farm SafeKit para Windows?, FAQ: alternativas ao Microsoft NLB"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, load-balancing-solutions-compared, safekit-farm-cluster, faq-microsoft-nlb-alternatives"
image: "/images/en/safekit-microsoft-nlb-alternative.jpg"
display_image: "/images/en/safekit-microsoft-nlb-alternative.webp"
image_alt: "O Microsoft NLB exige que um administrador de rede configure o roteador, enquanto o cluster farm SafeKit distribui o tráfego entre três servidores sem configuração de rede"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "O Microsoft NLB está preterido: quais são as alternativas?", "answer": "**A Microsoft sugere o Software Load Balancer (SLB), que exige uma infraestrutura Software Defined Networking (SDN).** O NLB está preterido no Windows Server: ele continua incluído e com suporte, mas não é mais desenvolvido e pode ser removido em uma versão futura. Outras alternativas colocam uma camada de balanceamento de carga dedicada na frente dos servidores: proxies reversos HAProxy ou NGINX ou Linux Virtual Server, com Keepalived para o endereço IP virtual, balanceadores de carga de hardware ou balanceadores de carga na nuvem. O SafeKit mantém a arquitetura do NLB: filtros de rede nos servidores de aplicativos compartilham o tráfego de um endereço IP virtual, sem servidor de balanceamento de carga adicional e sem configuração especial de switches ou roteadores na mesma rede de camada 2 e sub-rede IP. O SafeKit funciona no Windows e no Linux e também reinicia o aplicativo quando detecta uma falha."}]
schemaMentions: [{"name": "Microsoft Network Load Balancing", "maker": "Microsoft"}, {"name": "Microsoft Software Load Balancer", "maker": "Microsoft"}, {"name": "HAProxy", "maker": "HAProxy Technologies"}, {"name": "Keepalived", "maker": "Keepalived project"}, {"name": "NGINX", "maker": "F5"}, {"name": "F5 BIG-IP", "maker": "F5", "type": "Product"}, {"name": "NetScaler ADC", "maker": "Cloud Software Group", "type": "Product"}, {"name": "Progress Kemp LoadMaster", "maker": "Progress Software", "type": "Product"}, {"name": "Azure Load Balancer", "maker": "Microsoft"}, {"name": "AWS Network Load Balancer", "maker": "Amazon Web Services"}]
---

# Balanceamento de carga Microsoft NLB e alternativa SafeKit {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

O balanceamento Microsoft NLB pode exigir ajustes especiais de switches ou roteadores. O SafeKit dispensa esses ajustes na mesma rede de camada 2 e sub-rede IP. Com o SafeKit, assim como com o Microsoft NLB, são os próprios servidores de aplicativos que compartilham o tráfego do endereço IP virtual: nenhum servidor de balanceamento de carga adicional é necessário.

</div>

![O Microsoft NLB exige que um administrador de rede configure o roteador, enquanto o cluster farm SafeKit distribui o tráfego entre três servidores sem configuração de rede](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Requisitos de configuração de rede do Microsoft NLB comparados ao balanceamento de carga SafeKit na mesma rede de camada 2](/images/pt-br/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

O Microsoft Network Load Balancing (NLB) distribui o tráfego de entrada entre servidores Windows por meio de um endereço IP virtual compartilhado. Ele oferece três modos de operação: **unicast**, **multicast** e **multicast com IGMP**. Cada modo tem requisitos de rede diferentes, tanto em servidores físicos quanto virtuais. Dependendo do modo e da infraestrutura de rede, o NLB exige uma configuração especial dos switches ou roteadores. Em contrapartida, o SafeKit não exige configuração especial dos switches ou roteadores, desde que todos os servidores do cluster compartilhem a mesma rede de camada 2 e sub-rede IP.

A Microsoft não desenvolve mais o NLB: o recurso aparece como preterido em [Recursos removidos ou não mais desenvolvidos no Windows Server](<https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server>), com o Software Load Balancer (SLB) para Software Defined Networking (SDN) como alternativa sugerida. Um recurso preterido continua incluído no Windows Server e continua com suporte, mas pode ser removido em uma versão futura.

## Modo multicast do Microsoft NLB {#microsoft-nlb-multicast-mode}

No modo multicast, o NLB associa o endereço IP virtual do cluster a um endereço MAC multicast. Cada servidor mantém o endereço MAC de seu próprio adaptador de rede.

A infraestrutura de rede deve ser configurada para entregar o tráfego a todos os nós do cluster:

  * **Entrada ARP estática:** no roteador ou switch de camada 3 que encaminha o tráfego ao endereço IP virtual, associe esse endereço IP ao endereço MAC multicast do NLB.
  * **Entradas estáticas de encaminhamento MAC:** nos switches, associe o endereço MAC multicast às portas que levam aos nós do cluster. Para servidores virtuais, inclua os uplinks dos hipervisores correspondentes.

As entradas ARP associam endereços IP a endereços MAC; as entradas de encaminhamento MAC associam endereços MAC às portas dos switches. São configurações diferentes. Sem a configuração adequada, os switches podem inundar portas desnecessárias com tráfego ou descartar pacotes.

## Multicast do Microsoft NLB com IGMP {#microsoft-nlb-igmp-multicast-mode}

No modo multicast com IGMP, os nós NLB anunciam sua participação em um grupo multicast. Switches com **IGMP snooping** podem usar esses anúncios para identificar as portas que precisam receber o tráfego do cluster, em vez de depender de entradas estáticas de encaminhamento MAC configuradas manualmente.

Esse modo exige equipamentos de rede compatíveis e um ambiente IGMP configurado corretamente. Ele não elimina automaticamente todos os requisitos de ARP ou roteamento: consulte as orientações do fabricante dos switches e roteadores.

## Modo unicast do Microsoft NLB {#microsoft-nlb-unicast-mode}

No modo unicast, o NLB substitui o endereço MAC de cada adaptador de rede voltado ao cluster por um endereço MAC comum ao cluster.

Esse modo é simples de configurar, mas os switches não conseguem aprender uma única porta de destino para o tráfego do cluster da maneira habitual. Por isso, podem encaminhar esse tráfego a várias portas. Essa **inundação unicast (unicast flooding)** pode consumir largura de banda fora do cluster. Uma VLAN dedicada pode limitar seu impacto.

Em ambientes virtuais, o switch virtual também deve oferecer suporte ao comportamento dos endereços MAC exigido pelo NLB. As configurações adicionais dependem do hipervisor; por exemplo, o Hyper-V exige falsificação de endereço MAC para essa configuração.

Para conhecer os requisitos dos três modos, consulte a documentação da Microsoft [Configurar a infraestrutura de rede para dar suporte ao modo de operação do NLB](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-network-to-support-nlb-operation-mode>).

## Alternativa com SafeKit {#alternative-with-safekit}

O SafeKit oferece balanceamento de carga de rede por software e failover automático por meio de um [endereço IP virtual](</pt-br/best-practises/how-a-virtual-ip-address-works/>). A aplicação é executada em vários servidores, e os filtros de rede desses servidores distribuem as conexões de entrada.

Ao contrário do modo multicast do Microsoft NLB, o SafeKit não exige configuração multicast nem entradas ARP estáticas para o cluster. Isso simplifica a implantação nas infraestruturas físicas e virtuais compatíveis.

O SafeKit exige que todos os servidores do cluster estejam na mesma rede de camada 2 e sub-rede IP: uma LAN ou uma VLAN estendida entre locais remotos. Ele não exige configuração especial dos switches ou roteadores.

Consulte [Testar o endereço IP virtual de um cluster farm SafeKit](</pt-br/best-practises/test-load-balancing-vip-farm/>) para verificar a distribuição das conexões e o redirecionamento do IP virtual quando o servidor distribuidor muda.

## Comparação de soluções de balanceamento de carga {#load-balancing-solutions-compared}

O Microsoft NLB e o SafeKit distribuem a carga nos próprios servidores de aplicativos. As demais soluções usam uma camada de balanceamento de carga dedicada na frente dos servidores de aplicativos:

| Solução | Arquitetura | Principais requisitos |
|---|---|---|
| Microsoft Network Load Balancing (NLB) | Filtro de rede em cada servidor de aplicativos, somente Windows | Ajustes de switches ou roteadores conforme o modo: entradas ARP e de encaminhamento MAC estáticas, IGMP snooping ou inundação unicast. Preterido no Windows Server |
| Cluster farm do SafeKit | Filtro de rede em cada servidor de aplicativos, Windows e Linux | Servidores na mesma rede de camada 2 e sub-rede IP, sem configuração especial de switches ou roteadores |
| Microsoft Software Load Balancer (SLB) | Máquinas virtuais multiplexadoras (MUX) recebem o tráfego do endereço IP virtual | Infraestrutura SDN com Network Controller e roteadores que aprendem os endereços IP virtuais dos MUX por BGP |
| HAProxy ou NGINX com Keepalived | Servidores de proxy reverso na frente dos servidores de aplicativos | Geralmente dois servidores de balanceamento de carga adicionais. O Keepalived (VRRP) move o endereço IP virtual entre eles |
| Linux Virtual Server (LVS/IPVS) com Keepalived | Balanceamento de carga de camada 4 no kernel Linux de servidores diretores | Geralmente dois servidores diretores, com Keepalived (VRRP) para o endereço IP virtual |
| Balanceadores de carga de hardware como F5 BIG-IP, NetScaler ADC ou Kemp LoadMaster | Appliances dedicados, geralmente implantados em pares redundantes | Consulte [Clustering de software vs. clustering de hardware](</pt-br/best-practises/clustering-software-vs-hardware-clustering/>) |
| Balanceadores de carga na nuvem como Azure Load Balancer ou AWS Network Load Balancer | Serviço gerenciado do provedor de nuvem | Disponíveis somente na plataforma de nuvem correspondente |


{{%  insert-safekit-farm-pt-br app="Windows"  %}}

## FAQ: alternativas ao Microsoft NLB {#faq-microsoft-nlb-alternatives}

### O Microsoft NLB está preterido: quais são as alternativas? {#microsoft-nlb-is-deprecated-what-are-the-alternatives}

**A Microsoft sugere o Software Load Balancer (SLB), que exige uma infraestrutura Software Defined Networking (SDN).** O NLB está preterido no Windows Server: ele continua incluído e com suporte, mas não é mais desenvolvido e pode ser removido em uma versão futura. Outras alternativas colocam uma camada de balanceamento de carga dedicada na frente dos servidores: proxies reversos HAProxy ou NGINX ou Linux Virtual Server, com Keepalived para o endereço IP virtual, balanceadores de carga de hardware ou balanceadores de carga na nuvem. O SafeKit mantém a arquitetura do NLB: filtros de rede nos servidores de aplicativos compartilham o tráfego de um endereço IP virtual, sem servidor de balanceamento de carga adicional e sem configuração especial de switches ou roteadores na mesma rede de camada 2 e sub-rede IP. O SafeKit funciona no Windows e no Linux e também reinicia o aplicativo quando detecta uma falha.

Microsoft, Windows Server e Azure são marcas comerciais da Microsoft Corporation. HAProxy é uma marca comercial da HAProxy Technologies, LLC. F5, BIG-IP e NGINX são marcas comerciais da F5, Inc. NetScaler é uma marca comercial da Cloud Software Group, Inc. Progress, Kemp e LoadMaster são marcas comerciais da Progress Software Corporation. AWS é uma marca comercial da Amazon.com, Inc. ou de suas afiliadas.

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}