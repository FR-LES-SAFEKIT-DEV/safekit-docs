---
title: "Cluster HA vs. sistema tolerante a falhas"
canonical: "https://safekit.eviden.com/pt-br/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "Cluster HA vs. sistema tolerante a falhas: SafeKit comparado ao Stratus ftServer e ao VMware vSphere FT em custo, recuperação e falhas de software."
category: "best-practises"
lang: "pt-br"
topics: "Qual a diferença entre alta disponibilidade e tolerância a falhas?, Prós e contras da alta disponibilidade e da tolerância a falhas, Perguntas frequentes: cluster HA ou sistema tolerante a falhas"
hashpart: "what-is-the-difference-between-high-availability-and-fault-tolerance, pros-and-cons-of-high-availability-and-fault-tolerance, faq-ha-cluster-vs-fault-tolerant-server"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.25 | Translation LLM | 52 expressions"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "Cluster de alta disponibilidade com failover entre dois servidores versus sistema tolerante a falhas operando em sincronia"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Um cluster HA por software pode substituir o Stratus ftServer ou o VMware vSphere Fault Tolerance?", "answer": "**Depende do seu principal risco.** Um servidor tolerante a falhas como o Stratus ftServer, assim como o VMware vSphere Fault Tolerance para uma máquina virtual, foi projetado para mascarar falhas de hardware ou de host sem reiniciar a aplicação (RTO = 0). O Stratus ztC Edge e o everRun permitem escolher, para cada máquina virtual, entre um modo de alta disponibilidade, com reinício no outro nó, e um modo tolerante a falhas, sem interrupção. Um cluster HA por software como o SafeKit reinicia a aplicação em um segundo servidor padrão em cerca de um minuto, sem perda de dados graças à replicação síncrona. Ele também cobre falhas de software e permite atualizar os servidores um de cada vez."}]
schemaMentions: [{"name": "Stratus ftServer", "maker": "Stratus Technologies", "type": "Product"}, {"name": "VMware vSphere Fault Tolerance", "maker": "Broadcom"}, {"name": "Stratus ztC Edge", "maker": "Penguin Solutions", "type": "Product"}, {"name": "Stratus everRun", "maker": "Penguin Solutions", "type": "Product"}]
---

# Cluster HA vs. sistema tolerante a falhas {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

Cluster HA vs sistema tolerante a falhas: compare custos, recuperação e proteção contra falhas de software, e veja como o SafeKit funciona em servidores padrão.

</div>

![Cluster de alta disponibilidade com failover entre dois servidores versus sistema tolerante a falhas operando em sincronia](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

![Cluster de alta disponibilidade SafeKit comparado a um sistema tolerante a falhas: reinício do aplicativo ou failover de hardware sem interrupção](/images/pt-br/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

## Qual a diferença entre alta disponibilidade e tolerância a falhas? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

### Visão geral {#overview}

Este artigo explora os prós e os contras de um cluster de alta disponibilidade em comparação com um sistema tolerante a falhas, analisando as restrições de hardware, as falhas de software, RTO e RPO.

As tabelas comparativas a seguir explicam em detalhes a diferença entre um sistema tolerante a falhas e o software de alta disponibilidade SafeKit.

Entre os sistemas tolerantes a falhas estão os servidores tolerantes a falhas como o Stratus ftServer, cujos componentes de hardware redundantes funcionam em sincronia (lockstep) dentro de um único sistema. O Stratus ztC Edge, uma plataforma de dois nós para sites de borda e industriais, e o Stratus everRun, seu equivalente em software para servidores x86 padrão, protegem máquinas virtuais no modo de alta disponibilidade, em que a VM é reiniciada no outro nó, ou no modo tolerante a falhas, em que a VM continua no outro nó sem interrupção. O VMware vSphere Fault Tolerance aplica o mesmo princípio a uma máquina virtual: uma VM secundária é executada em outro host e mantida continuamente sincronizada com a VM primária. SafeKit é um cluster de alta disponibilidade por software que funciona em dois servidores padrão.

### O que é alta disponibilidade? {#what-is-high-availability}

Um cluster de alta disponibilidade é baseado em dois servidores. A aplicação crítica é reiniciada em caso de falhas de hardware ou software. Existem 2 tipos de clusters: clusters de hardware e clusters de software.

Os clusters de hardware são baseados em discos compartilhados, o que gera dependências entre os servidores e suas conexões com arrays de discos compartilhados.

Os clusters de software, como SafeKit são baseados na replicação de dados em tempo real e são independentes de hardware: podem ser implantados em servidores físicos ou virtuais ou na nuvem.

### O que é tolerância a falhas? {#what-is-fault-tolerance}

Um sistema tolerante a falhas depende de hardware especializado ou de um hipervisor especializado para detectar uma falha de hardware e alternar instantaneamente para um componente de hardware redundante sem reiniciar o aplicativo.

Sistemas tolerantes a falhas lidam apenas com falhas de hardware e não com falhas de software, que são, de longe, a causa mais comum de inatividade do sistema.

## Prós e contras da alta disponibilidade e da tolerância a falhas {#pros-and-cons-of-high-availability-and-fault-tolerance}

Ao proteger aplicações críticas contra falhas, existem duas abordagens principais: **clustering de software** e **sistemas tolerantes a falhas**. Cada abordagem oferece diferentes compensações em termos de custo, flexibilidade, tempo de recuperação e requisitos de hardware. Compreender essas diferenças ajuda a escolher a solução certa para suas necessidades específicas.

**Comparação do clustering de software e sistemas tolerantes a falhas**

Critérios | Cluster de alta disponibilidade de software | Sistema tolerante a falhas  
---|---|---  
Produto | [SafeKit no Windows e Linux](</pt-br/>) | Produtos tolerantes a falhas  
Hardware/hipervisor | Sem servidor dedicado, sem hipervisor dedicado. Funciona com o hipervisor padrão e gratuito do Windows, Hyper-V, incluído no kernel Windows para servidores e PCs. Funciona com o hipervisor padrão e gratuito KVM (Máquina Virtual Baseada em Kernel) integrado no kernel principal Linux. Cada [servidor pode ser o servidor de failover do outro para vários aplicativos](</pt-br/architectures/active-active-cluster-real-time-replication/>). | Hardware dedicado ou hipervisor dedicado. O servidor secundário é dedicado à execução da mesma aplicação sincronizada no nível de instrução.  
Falha de software | Suportado: o aplicativo é reiniciado no outro servidor, em outro ambiente de sistema operacional. | Não suportado: a mesma exceção de software ocorre em ambos os servidores ao mesmo tempo, no mesmo sistema operacional.  
Atualização/correção tranquila do aplicativo e do sistema operacional | Sim — É possível fazer a atualização/correção do aplicativo e do sistema operacional de forma gradual, servidor por servidor. As versões N e N+1 podem coexistir. | Não — Mesma aplicação e imagem do sistema operacional em ambos os servidores.  
RTO/RPO | Com SafeKit, o tempo de recuperação é de cerca de 1 minuto: é o tempo para detectar a falha e reiniciar a aplicação. Consulte [RTO](</pt-br/best-practises/what-is-rpo-and-rto-with-examples/>). Com SafeKit, não há perda de dados porque a replicação é síncrona. Consulte [RPO](</pt-br/best-practises/what-is-rpo-and-rto-with-examples/>). | O tempo de recuperação (RTO) de um sistema tolerante a falhas é zero. A aplicação não é reiniciada em caso de falha e continua a sua execução no servidor secundário. A perda de dados (RPO) também é zero.  
Flexibilidade | Pode ser executado em qualquer tipo de servidor com sistemas operacionais Windows e Linux padrão | Depende de hardware específico ou de hipervisores específicos  
Adequado para | [Fornecedores de software que desejam adicionar uma opção simples de alta disponibilidade à sua aplicação](</pt-br/use-cases/application-clustering-software/>) | Ambiente onde a falha de hardware é a principal preocupação  
  
**Em resumo**, a alta disponibilidade de software com SafeKit oferece uma solução econômica e flexível que funciona em hardware padrão e suporta atualizações contínuas, com tempo de inatividade quase zero (RTO ~1 minuto) e perda de dados zero. Os sistemas tolerantes a falhas oferecem failover instantâneo (RTO = 0), mas exigem hardware dedicado e carecem de flexibilidade para atualizações de software independentes.

## Perguntas frequentes: cluster HA ou sistema tolerante a falhas {#faq-ha-cluster-vs-fault-tolerant-server}

### Um cluster HA por software pode substituir o Stratus ftServer ou o VMware vSphere Fault Tolerance? {#can-a-software-ha-cluster-replace-a-fault-tolerant-server}

**Depende do seu principal risco.** Um servidor tolerante a falhas como o Stratus ftServer, assim como o VMware vSphere Fault Tolerance para uma máquina virtual, foi projetado para mascarar falhas de hardware ou de host sem reiniciar a aplicação (RTO = 0). O Stratus ztC Edge e o everRun permitem escolher, para cada máquina virtual, entre um modo de alta disponibilidade, com reinício no outro nó, e um modo tolerante a falhas, sem interrupção. Um cluster HA por software como o SafeKit reinicia a aplicação em um segundo servidor padrão em cerca de um minuto, sem perda de dados graças à replicação síncrona. Ele também cobre falhas de software e permite atualizar os servidores um de cada vez.

Stratus, ftServer, ztC Edge e everRun são marcas comerciais de seus respectivos proprietários. VMware e vSphere são marcas comerciais da Broadcom Inc.


{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}