---
title: "Cluster HA vs. sistema tolerante a falhas"
canonical: "https://safekit.eviden.com/pt-pt/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "Cluster HA vs. sistema tolerante a falhas: SafeKit comparado com o Stratus ftServer e o VMware vSphere FT em custo, recuperação e falhas de software."
category: "best-practises"
lang: "pt-pt"
topics: "Qual é a diferença entre alta disponibilidade e tolerância a falhas?, Vantagens e desvantagens da alta disponibilidade e da tolerância a falhas, Perguntas frequentes: cluster HA ou sistema tolerante a falhas"
hashpart: "what-is-the-difference-between-high-availability-and-fault-tolerance, pros-and-cons-of-high-availability-and-fault-tolerance, faq-ha-cluster-vs-fault-tolerant-server"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.25 | Translation LLM | 52 expressions"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "Cluster de alta disponibilidade com failover entre dois servidores versus sistema tolerante a falhas a funcionar em sincronia"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Um cluster HA por software pode substituir o Stratus ftServer ou o VMware vSphere Fault Tolerance?", "answer": "**Depende do seu principal risco.** Um servidor tolerante a falhas como o Stratus ftServer, tal como o VMware vSphere Fault Tolerance para uma máquina virtual, foi concebido para mascarar falhas de hardware ou do anfitrião sem reiniciar a aplicação (RTO = 0). O Stratus ztC Edge e o everRun permitem escolher, para cada máquina virtual, entre um modo de alta disponibilidade, com reinício no outro nó, e um modo tolerante a falhas, sem interrupção. Um cluster HA por software como o SafeKit reinicia a aplicação num segundo servidor padrão em cerca de um minuto, sem perda de dados graças à replicação síncrona. Também cobre falhas de software e permite atualizar os servidores um de cada vez."}]
schemaMentions: [{"name": "Stratus ftServer", "maker": "Stratus Technologies", "type": "Product"}, {"name": "VMware vSphere Fault Tolerance", "maker": "Broadcom"}, {"name": "Stratus ztC Edge", "maker": "Penguin Solutions", "type": "Product"}, {"name": "Stratus everRun", "maker": "Penguin Solutions", "type": "Product"}]
---

# Cluster HA vs. sistema tolerante a falhas {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

Cluster HA vs sistema tolerante a falhas: compare custos, recuperação e proteção contra falhas de software, e veja como o SafeKit funciona em servidores padrão.

</div>

![Cluster de alta disponibilidade com failover entre dois servidores versus sistema tolerante a falhas a funcionar em sincronia](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

![Cluster de alta disponibilidade SafeKit comparado com um sistema tolerante a falhas: reinício da aplicação ou comutação de hardware sem interrupção](/images/pt-pt/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

## Qual é a diferença entre alta disponibilidade e tolerância a falhas? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

### Visão Geral {#overview}

Este artigo explora os prós e os contras de um cluster de alta disponibilidade em comparação com um sistema tolerante a falhas, analisando as restrições de hardware, as falhas de software, RTO e RPO.

As tabelas comparativas seguintes explicam em detalhe a diferença entre um sistema tolerante a falhas e o software de alta disponibilidade SafeKit.

Entre os sistemas tolerantes a falhas encontram-se os servidores tolerantes a falhas como o Stratus ftServer, cujos componentes de hardware redundantes funcionam em sincronia (lockstep) num único sistema. O Stratus ztC Edge, uma plataforma de dois nós para locais edge e industriais, e o Stratus everRun, o seu equivalente em software para servidores x86 padrão, protegem máquinas virtuais no modo de alta disponibilidade, em que a VM é reiniciada no outro nó, ou no modo tolerante a falhas, em que a VM continua no outro nó sem interrupção. O VMware vSphere Fault Tolerance aplica o mesmo princípio a uma máquina virtual: uma VM secundária é executada noutro anfitrião e mantida continuamente sincronizada com a VM principal. O SafeKit é um cluster de alta disponibilidade por software que funciona em dois servidores padrão.

### O que é alta disponibilidade? {#what-is-high-availability}

Um cluster de alta disponibilidade baseia-se em dois servidores. A aplicação crítica é reiniciada em caso de falhas de hardware ou software. Existem 2 tipos de clusters: clusters de hardware e clusters de software.

Os clusters de hardware baseiam-se em discos partilhados, o que resulta em dependências entre os servidores e as suas ligações a matrizes de discos partilhados.

Os clusters de software como SafeKit baseiam-se na replicação de dados em tempo real e são independentes do hardware: podem ser implementados em servidores físicos ou virtuais ou na nuvem.

### O que é tolerância a falhas? {#what-is-fault-tolerance}

Um sistema tolerante a falhas depende de hardware especializado ou de um hipervisor especializado para detetar uma falha de hardware e alternar instantaneamente para um componente de hardware redundante sem reiniciar a aplicação.

Os sistemas tolerantes a falhas lidam apenas com falhas de hardware e não com falhas de software, que são de longe a causa mais comum de inatividade do sistema.

## Vantagens e desvantagens da alta disponibilidade e da tolerância a falhas {#pros-and-cons-of-high-availability-and-fault-tolerance}

Ao proteger aplicações críticas contra falhas, existem duas abordagens principais: **clustering de software** e **sistemas tolerantes a falhas**. Cada abordagem oferece diferentes compromissos em termos de custo, flexibilidade, tempo de recuperação e requisitos de hardware. Compreender estas diferenças ajuda a escolher a solução certa para as suas necessidades específicas.

**Comparação do clustering de software e dos sistemas tolerantes a falhas**

Critérios | Cluster de alta disponibilidade de software | Sistema tolerante a falhas  
---|---|---  
Produto | [SafeKit no Windows e Linux](</pt-pt/>) | Produtos tolerantes a falhas  
Hardware / hipervisor | Sem servidor dedicado, sem hipervisor dedicado. Funciona com o hipervisor padrão e gratuito do Windows, Hyper-V, incluído no kernel Windows para servidores e PCs. Funciona com o hipervisor padrão e gratuito KVM (Máquina Virtual baseada em Kernel) integrado no kernel principal Linux. Cada [servidor pode ser o servidor de failover do outro para múltiplas aplicações](</pt-pt/architectures/active-active-cluster-real-time-replication/>). | Hardware dedicado ou hipervisor dedicado. O servidor secundário é dedicado à execução da mesma aplicação, sincronizada ao nível das instruções.  
Falha de software | Suportado: a aplicação é reiniciada no outro servidor, noutro ambiente de sistema operativo. | Não suportado: a mesma exceção de software ocorre em ambos os servidores ao mesmo tempo, no mesmo sistema operativo.  
Atualização/correção fluida da aplicação e do sistema operativo | Sim — É possível uma atualização/correção suave da aplicação e do sistema operativo, servidor a servidor. As versões N e N+1 podem coexistir. | Não — A mesma aplicação e imagem do sistema operativo em ambos os servidores.  
RTO/RPO | Com SafeKit, o tempo de recuperação é de cerca de 1 minuto: é o tempo necessário para detetar a falha e reiniciar a aplicação. Consulte [RTO](</pt-pt/best-practises/what-is-rpo-and-rto-with-examples/>). Com SafeKit, não há perda de dados porque a replicação é síncrona. Consulte [RPO](</pt-pt/best-practises/what-is-rpo-and-rto-with-examples/>). | O tempo de recuperação (RTO) de um sistema tolerante a falhas é zero. A aplicação não é reiniciada em caso de falha e continua a sua execução no servidor secundário. A perda de dados (RPO) também é zero.  
Flexibilidade | Pode ser executado em qualquer tipo de servidor com sistemas operativos Windows e Linux padrão | Depende de hardware específico ou de hipervisores específicos  
Adequado para | [Fornecedores de software que desejam adicionar uma opção simples de alta disponibilidade às suas aplicações](</pt-pt/use-cases/application-clustering-software/>) | Ambiente onde a falha de hardware é a principal preocupação  
  
**Em resumo**, a alta disponibilidade de software com SafeKit oferece uma solução flexível e económica que funciona em hardware padrão e suporta atualizações contínuas, com tempo de inatividade quase nulo (RTO ~1 minuto) e perda de dados zero. Os sistemas tolerantes a falhas oferecem failover instantâneo (RTO = 0), mas exigem hardware dedicado e carecem de flexibilidade para atualizações de software independentes.

## Perguntas frequentes: cluster HA ou sistema tolerante a falhas {#faq-ha-cluster-vs-fault-tolerant-server}

### Um cluster HA por software pode substituir o Stratus ftServer ou o VMware vSphere Fault Tolerance? {#can-a-software-ha-cluster-replace-a-fault-tolerant-server}

**Depende do seu principal risco.** Um servidor tolerante a falhas como o Stratus ftServer, tal como o VMware vSphere Fault Tolerance para uma máquina virtual, foi concebido para mascarar falhas de hardware ou do anfitrião sem reiniciar a aplicação (RTO = 0). O Stratus ztC Edge e o everRun permitem escolher, para cada máquina virtual, entre um modo de alta disponibilidade, com reinício no outro nó, e um modo tolerante a falhas, sem interrupção. Um cluster HA por software como o SafeKit reinicia a aplicação num segundo servidor padrão em cerca de um minuto, sem perda de dados graças à replicação síncrona. Também cobre falhas de software e permite atualizar os servidores um de cada vez.

Stratus, ftServer, ztC Edge e everRun são marcas comerciais dos respetivos proprietários. VMware e vSphere são marcas comerciais da Broadcom Inc.


{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}