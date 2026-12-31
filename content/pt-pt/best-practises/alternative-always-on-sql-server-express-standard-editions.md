---
title: "Alternativa ao Always On para SQL Server Standard"
canonical: "https://safekit.eviden.com/pt-pt/best-practises/alternative-always-on-sql-server-express-standard-editions/"
description: "Alternativa ao SQL Server Always On para Express e Standard: SafeKit comparado com grupos de disponibilidade básicos e FCI, sem cluster de failover."
category: "best-practises"
lang: "pt-pt"
topics: "Alternativa ao Always On SQL Server para as edições Express e Standard, SafeKit comparado com o SQL Server Always On, Como funciona o cluster mirror SafeKit para Microsoft SQL Server?, Guia em Vídeo: Configuração de um cluster mirror de alta disponibilidade SafeKit para SQL Server, FAQ: SafeKit ou SQL Server Always On"
hashpart: "alternative-to-always-on-sql-server-for-express-and-standard-editions, safekit-vs-sql-server-always-on, safekit-mirror-cluster, videoguide-safekit-mirror-cluster, faq-safekit-or-sql-server-always-on"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.3 | Translation LLM | 50 expressions"
image: "/images/en/safekit-alternative-always-on-sql-server-express-standard.jpg"
display_image: "/images/en/safekit-alternative-always-on-sql-server-express-standard.webp"
image_alt: "Alternativa simples ao SQL Server Always On com SafeKit: dois servidores de base de dados com replicação em tempo real e failover automático"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Quando é que o SQL Server Always On é uma escolha melhor do que o SafeKit?", "answer": "**Quando precisa de réplicas secundárias legíveis, de mais de duas cópias das bases de dados ou do failover de base de dados mais rápido.** Os grupos de disponibilidade Always On da edição Enterprise suportam réplicas secundárias legíveis e várias réplicas secundárias, e um failover apenas altera a função de uma base de dados secundária já sincronizada, enquanto o SafeKit reinicia o SQL Server no servidor secundário. O SafeKit é mais adequado às edições Express e Standard, quando é necessário proteger toda a instância e outras pastas da aplicação, ou quando pretende evitar um cluster de failover do Windows, uma dependência de domínio e uma testemunha de quórum."}]
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
---

# Alternativa ao Always On para SQL Server Standard {#always-on-alternative-for-sql-server-standard}

<div class="hero">

<div class="hero-copy">

Uma alternativa ao SQL Server Always On para as edições Express e Standard: o SafeKit adiciona replicação síncrona e failover, sem SAN nem Active Directory.

</div>

![Alternativa simples ao SQL Server Always On com SafeKit: dois servidores de base de dados com replicação em tempo real e failover automático](/images/en/safekit-alternative-always-on-sql-server-express-standard.webp)

</div>

![Alta disponibilidade SafeKit para SQL Server Express e Standard com replicação síncrona, IP virtual e comutação automática](/images/pt-pt/sql-server-always-on-safekit-alternative.svg "w:728")

## Alternativa ao Always On SQL Server para as edições Express e Standard {#alternative-to-always-on-sql-server-for-express-and-standard-editions}

### A solução para o Microsoft SQL Server {#the-solution-for-microsoft-sql-server}

SafeKit oferece alta disponibilidade ao Microsoft SQL Server entre dois nós redundantes. Fornece replicação de dados síncrona em tempo real e failover automático.

A solução não depende da edição Microsoft SQL Server. Funciona com as edições Express e Standard.

### Um produto genérico {#a-generic-product}

SafeKit é um produto genérico. Pode replicar mais do que dados e registos SQL Server. A sua aplicação SQL Server pode ter pastas específicas para a sua configuração ou outros ficheiros. Pode replicá-los da mesma forma. Também pode reiniciar os seus próprios serviços, além dos serviços do SQL Server.

[Guia de instalação SafeKit para as edições Microsoft SQL Server Express e Standard](</pt-pt/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/>)

### Replicação de toda a instância do SQL Server {#replication-of-the-whole-sql-server-instance}

Os grupos de disponibilidade Always On replicam bases de dados de utilizador. Os objetos de nível de servidor armazenados nas bases de dados do sistema master e msdb, como inícios de sessão, permissões e tarefas do SQL Server Agent, têm de ser mantidos consistentes manualmente em cada réplica, exceto com os grupos de disponibilidade independentes (contained availability groups) introduzidos no SQL Server 2022. O SafeKit pode replicar as pastas de toda a instância do SQL Server, incluindo as bases de dados do sistema, para que os inícios de sessão e as tarefas estejam disponíveis após um failover.

### Sem um cluster de redundância Microsoft {#without-microsoft-failover-cluster}

Ao contrário do Always On SQL Server, o SafeKit não precisa de um cluster de failover da Microsoft. O SafeKit é uma solução tudo-em-um. Fornece um endereço IP virtual, replicação síncrona em tempo real de pastas e failover e failback automáticos. O SafeKit não precisa de disco partilhado, ao contrário de uma instância de cluster de failover do SQL Server (FCI), e protege toda a instância com a edição Express ou Standard. Com a edição Standard, o Always On está limitado aos grupos de disponibilidade básicos: 2 réplicas, 1 base de dados por grupo e nenhum acesso de leitura na réplica secundária.

### Sem um controlador de domínio ou Active Directory {#without-domain-controller-and-active-directory}

O SafeKit não precisa de um controlador de domínio nem do Active Directory. Os grupos de disponibilidade Always On são normalmente executados num cluster Windows Server Failover Clustering associado a um domínio. Desde o Windows Server 2016, um cluster de grupo de trabalho pode alojar um grupo de disponibilidade independente do domínio, mas requer certificados para os pontos finais, um sufixo DNS comum em todos os nós e a autenticação do SQL Server para as aplicações, porque o serviço de escuta não suporta Kerberos. O SafeKit é fácil de implementar e não requer competências específicas.

### Sem testemunha de quórum {#without-3-nodes-for-quorum}

O cluster Windows Server Failover Clustering utilizado pelo Always On precisa de uma testemunha de quórum além dos dois nós: um disco, uma partilha de ficheiros ou uma testemunha na nuvem. Num cluster de grupo de trabalho, uma testemunha de partilha de ficheiros requer o Windows Server 2019 ou posterior e uma conta local na partilha. O SafeKit precisa apenas dos 2 nós. Em caso de isolamento de rede, o SafeKit utiliza um split-brain checker que faz ping a um router que atua como testemunha. Também é fácil configurar vários heartbeats.

### Outras soluções de redundância e alta disponibilidade {#other-redundancy-and-high-availability-solutions}

Com SafeKit, pode implementar replicação em tempo real e failover em Windows e Linux. Isto aplica-se a quaisquer pastas e serviços, bases de dados, máquinas virtuais Hyper-V ou KVM completas, Docker, Kubernetes e aplicações na nuvem.

### Uma solução completa {#a-complete-solution}

SafeKit resolve três tipos de problemas:

  * **Falhas de hardware**, até a falha completa de uma sala de computadores.
  * **Falhas de software**, com reinício automático dos processos críticos.
  * **Erros humanos**, reduzidos graças à facilidade de utilização e à consola web.

## SafeKit comparado com o SQL Server Always On {#safekit-vs-sql-server-always-on}

A tabela abaixo compara o SafeKit com as duas funcionalidades Always On do SQL Server: grupos de disponibilidade e instâncias de cluster de failover.

| Critério | SafeKit | Grupos de disponibilidade básicos Always On (Standard) | Grupos de disponibilidade Always On (Enterprise) | Instância de cluster de failover Always On (FCI) |
|---|---|---|---|---|
| Edições do SQL Server | Express, Standard e Enterprise | Standard | Enterprise | Standard (2 nós) e Enterprise |
| Dados protegidos | Toda a instância e outras pastas da aplicação | 1 base de dados de utilizador por grupo | Grupos de bases de dados de utilizador | Toda a instância |
| Armazenamento | Discos locais, replicação síncrona de ficheiros | Discos locais, replicação de base de dados | Discos locais, replicação de base de dados | Armazenamento partilhado (SAN, Storage Spaces Direct ou partilha de ficheiros SMB) |
| Infraestrutura de cluster | Apenas SafeKit | Windows Server Failover Clustering (Pacemaker em Linux) | Windows Server Failover Clustering (Pacemaker em Linux) | Windows Server Failover Clustering (Pacemaker em Linux) |
| Secundária legível | Não | Não | Sim | Não |
| Failover | O SQL Server reinicia no servidor secundário | A base de dados secundária sincronizada torna-se primária | A base de dados secundária sincronizada torna-se primária | O SQL Server reinicia no outro nó |


{{%  insert-safekit-mirror-pt-pt app="Microsoft SQL Server"  %}}
 

## Guia em Vídeo: Configuração de um cluster mirror de alta disponibilidade SafeKit para SQL Server {#videoguide-safekit-mirror-cluster}


{{%  insert-safekit-mirror-video-pt-pt  %}}

## FAQ: SafeKit ou SQL Server Always On {#faq-safekit-or-sql-server-always-on}

### Quando é que o SQL Server Always On é uma escolha melhor do que o SafeKit? {#when-is-sql-server-always-on-a-better-choice-than-safekit}

**Quando precisa de réplicas secundárias legíveis, de mais de duas cópias das bases de dados ou do failover de base de dados mais rápido.** Os grupos de disponibilidade Always On da edição Enterprise suportam réplicas secundárias legíveis e várias réplicas secundárias, e um failover apenas altera a função de uma base de dados secundária já sincronizada, enquanto o SafeKit reinicia o SQL Server no servidor secundário. O SafeKit é mais adequado às edições Express e Standard, quando é necessário proteger toda a instância e outras pastas da aplicação, ou quando pretende evitar um cluster de failover do Windows, uma dependência de domínio e uma testemunha de quórum.

Microsoft, SQL Server e Windows Server são marcas comerciais da Microsoft Corporation.

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}