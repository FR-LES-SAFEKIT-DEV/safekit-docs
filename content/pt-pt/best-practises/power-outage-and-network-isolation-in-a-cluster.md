---
title: "Falhas de energia e isolamento de rede num cluster"
canonical: "https://safekit.eviden.com/pt-pt/best-practises/power-outage-and-network-isolation-in-a-cluster/"
description: "Como um cluster de alta disponibilidade lida com falhas de energia e isolamento de rede: o checker split-brain SafeKit protege os seus dados."
category: "best-practises"
lang: "pt-pt"
topics: "Quais são os diferentes cenários em caso de isolamento de rede num cluster?, Quais são os diferentes cenários em caso de falha de energia num cluster?"
hashpart: "isolation, what-are-the-different-scenarios-in-case-of-power-outage-in-a-cluster"
translation: "translate_md 2026-11-20.2 | glossaire 2026-11-20.6 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-power-outage-and-network-isolation-in-a-cluster.jpg"
display_image: "/images/en/safekit-power-outage-and-network-isolation-in-a-cluster.webp"
image_alt: "Falha de energia numa sala de servidores e ligação de rede interrompida entre dois servidores do cluster; o segundo servidor continua a funcionar"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Falhas de energia e isolamento de rede num cluster {#power-outages-and-network-isolation-in-a-cluster}

<div class="hero">

<div class="hero-copy">

Como um cluster de alta disponibilidade gere cortes de energia e isolamento de rede: o checker split-brain e a ressincronização automática do SafeKit protegem os dados.

</div>

![Falha de energia numa sala de servidores e ligação de rede interrompida entre dois servidores do cluster; o segundo servidor continua a funcionar](/images/en/safekit-power-outage-and-network-isolation-in-a-cluster.webp)

</div>

![Cluster SafeKit: failover após falha de energia e proteção split-brain em caso de isolamento de rede](/images/pt-pt/cluster-power-outage-network-isolation.svg "w:512")

{{%  insert-safekit-network-isolation-pt-pt  %}}
 

## Quais são os diferentes cenários em caso de falha de energia num cluster? {#what-are-the-different-scenarios-in-case-of-power-outage-in-a-cluster}

Nos cenários seguintes, o nó 1 é inicialmente o nó primário. O nó 2 é inicialmente o nó secundário.

### Corte de energia no nó principal {#primary-node-power-outage}

Quando uma falha de energia afeta apenas o nó principal:

  * SafeKit transfere automaticamente o controlo para o nó secundário. O nó 2 fica ALONE e reinicia a aplicação.
  * Quando o nó 1 reinicia, ele ressincroniza os dados replicados. Em seguida, torna-se SECOND.
  * Se necessário, um administrador pode trocar as funções principal e secundária.


### Corte de energia no nó secundário {#secondary-node-power-outage}

Quando uma falha de energia afeta apenas o nó secundário:

  * Não ocorre failover. O nó 1 fica ALONE. A aplicação continua a ser executada no nó 1.
  * Quando o nó 2 reinicia, ele ressincroniza os dados replicados. Em seguida, torna-se SECOND.


### Falta de energia em ambos os nós - caso 1 {#general-power-outage---case-1}

Quando uma falha de energia interrompe ambos os nós, o comportamento predefinido é o seguinte:

  * Ambos os nós entram no estado STOP.
  * Quando o nó 1 reinicia, não entra no estado ALONE. Não reinicia a aplicação. Não consegue saber se os seus dados estão atualizados. Por isso, entra no estado WAIT e aguarda que o outro nó reinicie.
  * Quando o nó 2 reinicia, ambos os nós retornam aos seus estados anteriores: PRIM e SECOND.


### Falta de energia em ambos os nós - caso 2 {#general-power-outage---case-2}

Quando uma falha de energia interrompe ambos os nós, o comportamento com o parâmetro `syncdelta` é o seguinte:

  * Neste exemplo, `syncdelta` está definido para 10 minutos na configuração. Um nó pode então iniciar mesmo que os seus dados estejam até 10 minutos atrasados em relação à última sincronização.
  * Quando o nó 1 reinicia dentro de 10 minutos após a falha de energia, ele entra no estado ALONE. Ele reinicia a aplicação.
  * Quando o nó 2 reinicia, ele ressincroniza os dados replicados. Em seguida, torna-se SECOND.
  * Nota: se o nó 2 reiniciar primeiro, ele fica ALONE. O nó 1 torna-se então SECOND quando inicia.



{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}