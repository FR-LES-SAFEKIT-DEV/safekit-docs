---
title: "Replicação síncrona vs. assíncrona: qual escolher?"
canonical: "https://safekit.eviden.com/pt-br/best-practises/synchronous-replication-vs-asynchronous-replication/"
description: "A replicação síncrona não perde dados no failover; a assíncrona pode perder as últimas gravações. Como cada uma funciona, semissíncrona e tabela comparativa."
category: "best-practises"
lang: "pt-br"
topics: "Os dados são perdidos no failover de aplicação com replicação síncrona ou assíncrona?, Índice, Como funciona a replicação assíncrona?, Como funciona a replicação síncrona?, Como funciona a replicação semissíncrona?, Veredito final: Escolhendo a replicação certa para alta disponibilidade, Tabela Comparativa: Síncrono vs. Assíncrono vs. Semissíncrono, Guia em vídeo: Configurando a replicação síncrona em tempo real e a alta disponibilidade, Perguntas Frequentes: Estratégias de Replicação em Clusters de Alta Disponibilidade"
hashpart: "data-loss-risk-synchronous-vs-asynchronous-failover, table-of-contents, how-asynchronous-replication-works, how-synchronous-replication-works, how-semi-synchronous-replication-works, best-practices-synchronous-vs-asynchronous-replication, comparison-synchronous-asynchronous-replication, videoguide-synchronous-real-time-replication-ha, faq-replication-high-availability"
translation: "translate_md 2026-11-20.8 | glossaire 2026-11-20.17 | Translation LLM | 52 expressions"
image: "/images/en/safekit-synchronous-vs-asynchronous-replication.jpg"
display_image: "/images/en/safekit-synchronous-vs-asynchronous-replication.webp"
image_alt: "Replicação síncrona sem perda de dados versus replicação assíncrona com dados ausentes entre dois servidores"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "SafeKit envia o arquivo completo pela rede toda vez que ele é modificado?", "answer": "**Não.** SafeKit utiliza **replicação em nível de byte**. Ele intercepta modificações de E/S específicas dentro dos arquivos e replica apenas os bytes alterados, minimizando o tráfego de rede."}, {"question": "A replicação é acionada sempre que o aplicativo grava em seus arquivos?", "answer": "**Não.** A replicação ocorre apenas quando o aplicativo solicita um **commit de E/S** para o disco local. SafeKit garante que esses dados sejam reconhecidos pelo servidor secundário antes de concluir a gravação."}, {"question": "A replicação síncrona torna a minha aplicação mais lenta?", "answer": "A latência está ligada ao **Tempo de Ida e Volta da Rede (RTT)**. Em uma LAN, o impacto é insignificante (semelhante ao armazenamento NAS/SAN). Em WANs de alta latência, os modos assíncronos são frequentemente preferidos para evitar gargalos de desempenho e uma solução de backup (não SafeKit) é necessária."}, {"question": "Quando devo escolher entre replicação síncrona e assíncrona?", "answer": "Escolha **Síncrono** para Alta Disponibilidade (failover automático, perda de dados zero). Escolha **Assíncrono** para Backup/DR, onde a distância impede a sincronização em tempo real e failover automático não é necessário."}, {"question": "SafeKit suporta replicação assíncrona?", "answer": "**Não.** SafeKit é uma solução de alta disponibilidade que exige zero perda de dados para **failover automático**. Para necessidades puramente assíncronas, procure soluções de backup."}, {"question": "A alta disponibilidade elimina a necessidade de uma solução de backup?", "answer": "**Não, a alta disponibilidade não elimina a necessidade de uma solução de backup abrangente.**\r\n\r\nAs soluções de replicação em tempo real, como SafeKit, garantem a continuidade dos negócios. No entanto, elas servem a um propósito diferente das cópias de segurança. A replicação em tempo real foi projetada para proteger contra falhas de hardware e tempo de inatividade do servidor, mas não pode proteger contra ameaças cibernéticas, como o ransomware que criptografa ambos os nós simultaneamente. Somente uma solução de backup com uma política de retenção pode resolver esse problema."}, {"question": "Como posso combinar replicação síncrona e assíncrona?", "answer": "Você pode usar uma **arquitetura híbrida de 3 nós**: um cluster local de 2 nós com replicação síncrona para HA e uma terceira cópia remota por meio de uma solução de backup com replicação assíncrona para recuperação de desastres.\r\n\r\n**Para mais informações, consulte:** [SafeKit Alta Disponibilidade e Recuperação de Desastres (HADR)](</pt-br/best-practises/high-availability-disaster-recovery-hadr/>)"}, {"question": "Quais soluções de backup complementam o SafeKit?", "answer": "**Os produtos de backup e replicação que mantêm pontos de restauração de acordo com uma política de retenção**, como o Veeam Backup & Replication, o Commvault Cloud e o Zerto. O Veeam Backup & Replication mantém um número configurável de pontos de restauração para os backups e para as réplicas assíncronas de VM. O Commvault Cloud aplica regras de retenção baseadas em dias e ciclos de backup. O Zerto replica as máquinas virtuais de forma assíncrona e contínua, com um histórico de diário de até 30 dias. Esses produtos permitem recuperar os dados em um momento anterior a uma exclusão, uma corrupção ou um ataque de ransomware, mas os dados gravados desde o último ponto de restauração são perdidos. O SafeKit acrescenta a replicação síncrona e o failover automático sem perda de dados. As duas abordagens são complementares porque protegem contra riscos diferentes: o SafeKit mantém o aplicativo em funcionamento após uma falha de servidor sem perda de dados, mas também replica imediatamente no segundo servidor uma exclusão ou uma criptografia por ransomware, enquanto uma solução de backup não faz failover automático e perde os dados mais recentes, mas pode restaurar uma cópia limpa anterior ao incidente, muitas vezes mantida em um site remoto."}]
schemaMentions: [{"name": "Veeam Backup & Replication", "maker": "Veeam Software"}, {"name": "Commvault Cloud", "maker": "Commvault"}, {"name": "Zerto", "maker": "Hewlett Packard Enterprise"}]
---

# Replicação síncrona vs. assíncrona: qual escolher? {#synchronous-vs-asynchronous-replication}

<div class="hero">

<div class="hero-copy">

Replicação síncrona vs assíncrona: por que a síncrona garante zero perda de dados (RPO 0) em um cluster SafeKit e quando a assíncrona é mais adequada.

</div>

![Replicação síncrona sem perda de dados versus replicação assíncrona com dados ausentes entre dois servidores](/images/en/safekit-synchronous-vs-asynchronous-replication.webp)

</div>

![Diagrama comparativo de replicação síncrona versus assíncrona, mostrando o risco de perda de dados durante failover](/images/pt-br/synchronous-asynchronous-replication-3-1024.svg "w:512")

## Os dados são perdidos no failover de aplicação com replicação síncrona ou assíncrona? {#data-loss-risk-synchronous-vs-asynchronous-failover}

Existe uma diferença significativa entre **a replicação síncrona e a replicação assíncrona**. Dependendo da escolha, você pode sofrer perda de dados durante um failover de aplicativo. 

  * **A replicação síncrona**, conforme implementada pelo SafeKit, é essencial para **a Alta Disponibilidade (HA)**. Ela garante o failover de aplicações transacionais sem perder um único byte: todos os dados confirmados no disco do servidor primário também estão presentes no disco do servidor secundário.
  * **A replicação assíncrona** é normalmente usada para **backup e recuperação de desastres (DR)**. Com a replicação assíncrona, os dados confirmados no disco do servidor primário podem ser perdidos em caso de falha. Esses dados ainda não foram copiados para o local remoto.
  * **A replicação semissíncrona** é uma solução alternativa em que os dados confirmados chegam ao servidor secundário, mas não são necessariamente gravados em seu disco.


É importante entender que essas soluções são **complementares**. A replicação síncrona com SafeKit protege seu ambiente contra falhas de hardware ou software e mantém o tempo de atividade 24 horas por dia, 7 dias por semana. Uma solução de backup protege seus dados históricos contra erros lógicos e ameaças cibernéticas, como ransomware. Entre elas estão o Veeam Backup & Replication, o Commvault Cloud e o Zerto, que usam replicação assíncrona ou backups agendados com políticas de retenção para manter pontos de restauração por dias ou semanas.

Para ajudar você a escolher a melhor arquitetura para suas necessidades, este artigo explica os mecanismos técnicos e seu impacto no failover de aplicativos.




{{%  insert-safekit-4-buttons-pt-br  %}}
 

## Índice {#table-of-contents}

  * [Os dados são perdidos no failover de aplicação com replicação síncrona ou assíncrona?](#data-loss-risk-synchronous-vs-asynchronous-failover)
  * [Como funciona a replicação assíncrona?](#how-asynchronous-replication-works)
  * [Como funciona a replicação síncrona?](#how-synchronous-replication-works)
  * [Como funciona a replicação semissíncrona?](#how-semi-synchronous-replication-works)
  * [Veredito final: Escolhendo a replicação certa para alta disponibilidade](#best-practices-synchronous-vs-asynchronous-replication)
  * [Tabela Comparativa: Síncrono vs. Assíncrono vs. Semissíncrono](#comparison-synchronous-asynchronous-replication)
  * [Guia em vídeo: Configurando a replicação síncrona em tempo real e a alta disponibilidade](#videoguide-synchronous-real-time-replication-ha)
  * [Perguntas Frequentes: Estratégias de Replicação em Clusters de Alta Disponibilidade](#faq-replication-high-availability)
  * [Centro de navegação de alta disponibilidade do SafeKit](#hub)


## Como funciona a replicação assíncrona? {#how-asynchronous-replication-works}

Na **replicação assíncrona**, o servidor primário reconhece as operações de gravação imediatamente, atualizando as réplicas posteriormente em **lotes programados** com atraso. Esse desacoplamento supera os problemas de latência da **replicação de longa distância**, tornando-a uma estratégia preferencial para **backups e recuperação de desastres** em locais remotos.

No entanto, essa eficiência introduz o desafio da **consistência**, em que o servidor secundário pode conter informações desatualizadas. Como a atualização secundária ocorre após a finalização da gravação primária, qualquer falha do servidor primário resultará na perda de **dados em trânsito**.

## Como funciona a replicação síncrona? {#how-synchronous-replication-works}

Com **a replicação síncrona** implementada pelo SafeKit, quando uma operação de E/S de disco é realizada pelo aplicativo ou pelo cache do sistema de arquivos no servidor primário, o sistema garante a consistência dos dados por meio de um processo de duplo reconhecimento.

SafeKit aguarda a **confirmação de E/S** do disco local e do servidor secundário antes de enviar a confirmação final de volta para o aplicativo ou para o cache do sistema de arquivos. Esse mecanismo síncrono é essencial para o **failover de aplicativos transacionais**, garantindo que as transações sejam totalmente protegidas em ambos os nós antes de serem consideradas confirmadas.

## Como funciona a replicação semissíncrona? {#how-semi-synchronous-replication-works}

**A replicação semissíncrona** serve como uma abordagem híbrida para a integridade dos dados. Assim como a replicação síncrona, SafeKit aguarda uma confirmação dos servidores primário e secundário antes de confirmar a operação de E/S para o aplicativo ou cache do sistema de arquivos.

A diferença crucial reside no **tempo de resposta do servidor secundário**. No caso semi-síncrono, o servidor secundário envia um reconhecimento ao primário imediatamente após **receber os dados na memória**, gravando-os no disco posteriormente. Em contraste, **a replicação síncrona** exige que o servidor secundário grave o I/O no disco físico antes de enviar o reconhecimento.

## Veredito final: Escolhendo a replicação certa para alta disponibilidade {#best-practices-synchronous-vs-asynchronous-replication}

A escolha entre **replicação síncrona e assíncrona** é uma compensação entre a integridade absoluta dos dados e o desempenho da rede. Para infraestruturas de missão crítica, essa decisão determina diretamente o seu **Objetivo de Ponto de Recuperação (RPO)**.

**Em resumo:**

  * **Replicação assíncrona:** o padrão ouro para **backup**, mas não para **alta disponibilidade**. Ela suporta conectividade de longa distância. No entanto, há um risco inerente de perda de dados, porque os dados do nó secundário ficam atrás dos dados do nó primário.
  * **Replicação síncrona:** o padrão ouro para **alta disponibilidade**, mas não para **backup**. Garante que os arquivos do nó secundário sejam um clone em tempo real do primário, garantindo **failover perda zero de dados**. 
  * **Replicação semissíncrona:** fornece um meio-termo de alto desempenho para **alta disponibilidade**. Ao confirmar os dados no nível da memória antes da gravação no disco, minimiza a latência, mantendo a proteção de dados superior em comparação com os métodos assíncronos. 


**⭐ Recomendação SafeKit:** Para aplicações críticas, priorize sempre **a replicação síncrona ou semissíncrona** para garantir a continuidade dos negócios, maximizar o desempenho e eliminar os riscos associados o failover inconsistente.

## Tabela Comparativa: Síncrono vs. Assíncrono vs. Semissíncrono {#comparison-synchronous-asynchronous-replication}

Recurso | Síncrono | Semissíncrono | Assíncrono  
---|---|---|---  
RPO (Perda Potencial de Dados) | Zero | Zero | Não é zero (Perda de dados: depende da última cópia assíncrona)  
Confirmação de E/S Remota | Após a gravação remota do disco | Após a gravação remota na RAM | Não aguarda confirmação  
Impacto no Desempenho | Requer uma rede de baixa latência - Depende do tempo de ida e volta (normalmente RTT <5ms) | Requer uma rede de baixa latência - Depende do tempo de ida e volta (normalmente RTT <5ms) | Suporta redes de alta latência  
Limites de Distância | VLAN Local/Estendida | VLAN Local/Estendida | Rede de Longa Distância (WAN)  
Melhor para | Alta Disponibilidade (failover automático) | Alta Disponibilidade (failover automático) | Soluções de Backup (failover Manual)  
  
## Guia em vídeo: Configurando a replicação síncrona em tempo real e a alta disponibilidade {#videoguide-synchronous-real-time-replication-ha}


{{%  insert-safekit-mirror-video-pt-br  %}}
 

## Perguntas Frequentes: Estratégias de Replicação em Clusters de Alta Disponibilidade {#faq-replication-high-availability}

### Tecnologia e Mecânica de Replicação {#replication-technology--mechanics}

#### SafeKit envia o arquivo completo pela rede toda vez que ele é modificado? {#safekit-byte-level-replication-vs-full-file-transfer}

**Não.** SafeKit utiliza **replicação em nível de byte**. Ele intercepta modificações de E/S específicas dentro dos arquivos e replica apenas os bytes alterados, minimizando o tráfego de rede.

#### A replicação é acionada sempre que o aplicativo grava em seus arquivos? {#safekit-synchronous-replication-timing}

**Não.** A replicação ocorre apenas quando o aplicativo solicita um **commit de E/S** para o disco local. SafeKit garante que esses dados sejam reconhecidos pelo servidor secundário antes de concluir a gravação.

#### A replicação síncrona torna a minha aplicação mais lenta? {#synchronous-replication-performance-impact}

A latência está ligada ao **Tempo de Ida e Volta da Rede (RTT)**. Em uma LAN, o impacto é insignificante (semelhante ao armazenamento NAS/SAN). Em WANs de alta latência, os modos assíncronos são frequentemente preferidos para evitar gargalos de desempenho e uma solução de backup (não SafeKit) é necessária.

* * *

### Estratégia de Implantação: HA vs. Backup {#deployment-strategy-ha-vs-backup}

#### Quando devo escolher entre replicação síncrona e assíncrona? {#choosing-sync-vs-async}

Escolha **Síncrono** para Alta Disponibilidade (failover automático, perda de dados zero). Escolha **Assíncrono** para Backup/DR, onde a distância impede a sincronização em tempo real e failover automático não é necessário.

#### SafeKit suporta replicação assíncrona? {#safekit-support-asynchronous}

**Não.** SafeKit é uma solução de alta disponibilidade que exige zero perda de dados para **failover automático**. Para necessidades puramente assíncronas, procure soluções de backup.

#### A alta disponibilidade elimina a necessidade de uma solução de backup? {#high-availability-vs-backup}

**Não, a alta disponibilidade não elimina a necessidade de uma solução de backup abrangente.**

As soluções de replicação em tempo real, como SafeKit, garantem a continuidade dos negócios. No entanto, elas servem a um propósito diferente das cópias de segurança. A replicação em tempo real foi projetada para proteger contra falhas de hardware e tempo de inatividade do servidor, mas não pode proteger contra ameaças cibernéticas, como o ransomware que criptografa ambos os nós simultaneamente. Somente uma solução de backup com uma política de retenção pode resolver esse problema.

#### Quais soluções de backup complementam o SafeKit? {#which-backup-solutions-complement-safekit}

**Os produtos de backup e replicação que mantêm pontos de restauração de acordo com uma política de retenção**, como o Veeam Backup & Replication, o Commvault Cloud e o Zerto. O Veeam Backup & Replication mantém um número configurável de pontos de restauração para os backups e para as réplicas assíncronas de VM. O Commvault Cloud aplica regras de retenção baseadas em dias e ciclos de backup. O Zerto replica as máquinas virtuais de forma assíncrona e contínua, com um histórico de diário de até 30 dias. Esses produtos permitem recuperar os dados em um momento anterior a uma exclusão, uma corrupção ou um ataque de ransomware, mas os dados gravados desde o último ponto de restauração são perdidos. O SafeKit acrescenta a replicação síncrona e o failover automático sem perda de dados. As duas abordagens são complementares porque protegem contra riscos diferentes: o SafeKit mantém o aplicativo em funcionamento após uma falha de servidor sem perda de dados, mas também replica imediatamente no segundo servidor uma exclusão ou uma criptografia por ransomware, enquanto uma solução de backup não faz failover automático e perde os dados mais recentes, mas pode restaurar uma cópia limpa anterior ao incidente, muitas vezes mantida em um site remoto.

**Para mais informações, consulte:** [SafeKit Alta Disponibilidade e Recuperação de Desastres (HADR)](</pt-br/best-practises/high-availability-disaster-recovery-hadr/>)

Veeam é uma marca comercial da Veeam Software. Commvault e Commvault Cloud são marcas comerciais da Commvault Systems, Inc. Zerto é uma marca comercial da Hewlett Packard Enterprise.

#### Como posso combinar replicação síncrona e assíncrona? {#combining-synchronous-asynchronous-replication}

Você pode usar uma **arquitetura híbrida de 3 nós**: um cluster local de 2 nós com replicação síncrona para HA e uma terceira cópia remota por meio de uma solução de backup com replicação assíncrona para recuperação de desastres.

**Para mais informações, consulte:** [SafeKit Alta Disponibilidade e Recuperação de Desastres (HADR)](</pt-br/best-practises/high-availability-disaster-recovery-hadr/>)


{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}