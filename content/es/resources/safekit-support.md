---
title: "Soporte de SafeKit y asistente de IA"
canonical: "https://safekit.eviden.com/es/resources/safekit-support/"
description: "Obtenga ayuda SafeKit de un asistente de IA o del servidor SafeKit MCP. Obtenga información sobre soporte, informes de incidentes, capacitación y certificación."
category: "resources"
lang: "es"
topics: "Usar SafeKit con un asistente de IA, Usar el servidor MCP de SafeKit, Soporte y mantenimiento estándar, Programa gratuito de formación y certificación"
hashpart: "ai-support, mcp-server, standard-support, training"
image: "/images/en/safekit-support.jpg"
display_image: "/images/en/safekit-support.webp"
image_alt: "Soporte SafeKit asistido por IA: un asistente de IA analiza una instantánea del clúster, junto con el soporte y mantenimiento estándar"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "WebPage"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
---

# Soporte de SafeKit y asistente de IA {#safekit-support-and-ai-assistant}

<div class="hero">

<div class="hero-copy">

Obtenga ayuda para SafeKit mediante un asistente de IA o el servidor MCP de SafeKit. Información sobre soporte, notificación de incidencias, formación en línea gratuita y certificación.

</div>

![Soporte SafeKit asistido por IA: un asistente de IA analiza una instantánea del clúster, junto con el soporte y mantenimiento estándar](/images/en/safekit-support.webp)

</div>

## 🤖 Usar SafeKit con un asistente de IA {#ai-support}

  1. Abra un asistente de IA como Claude, ChatGPT o GitHub Copilot.
  2. Pegue el contenido de [llms.txt](</llms.txt>) en el chat. Si copiar y pegar no funciona bien, guarde el archivo en su PC y luego cárguelo en el chatbot.
  3. Para comprobar que el asistente puede utilizar la base de conocimientos de SafeKit, pregunte: `What is the default value of maxloop in SafeKit?`
  4. La respuesta debe ser `3`.
  5. También puede preguntar sobre:
     * Ventas y preventa
     * Pasos de instalación
     * Configuración
     * Resolución de problemas
     * Análisis de registros

## 🔌 Usar el servidor MCP de SafeKit {#mcp-server}

El servidor MCP de SafeKit conecta los asistentes de IA con la documentación de SafeKit. También puede analizar snapshots de SafeKit.

Hay guías de configuración para VS Code, Claude Desktop y GitHub Copilot Desktop.

Instalación:

  1. Descargue y descomprima [safekit-mcpserver.zip](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-ai/releases/download/v1.0.0/safekit-mcpserver.zip>).
  2. Siga las instrucciones del archivo `INSTALL.md` incluido.

Uso:

  1. Haga preguntas sobre SafeKit al asistente. El servidor MCP busca en la documentación técnica y de preventa almacenada en ChromaDB.
  2. Para revisar un clúster, proporcione los snapshots de ambos servidores. Pida al asistente que explique el estado del clúster.

Los snapshots de SafeKit pueden contener datos personales, como direcciones IP. Consulte la [Guía del usuario de SafeKit 8.2](<https://safekit.eviden.com/resources/safekit-user-guide-82/#_Anonymised_snapshot>) para saber cómo anonimizar un snapshot. La anonimización elimina muchos archivos, por lo que el análisis de un snapshot anonimizado puede ser menos detallado.

Más información: [versión 1.0.0 del servidor MCP de SafeKit](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-ai/releases/tag/v1.0.0>)

## Soporte y mantenimiento estándar {#standard-support}

Tras pagar las tarifas de soporte y mantenimiento aplicables, el usuario final tiene derecho a los siguientes servicios remotos:

  * Hasta cuatro contactos técnicos designados pueden utilizar el sitio web del Centro de Soporte Europeo para notificar una incidencia o solicitar ayuda. El sitio web está disponible las 24 horas del día, los 7 días de la semana y los 365 días del año.
  * El soporte en línea está disponible de lunes a viernes, de 9:00 a 17:00, según la zona horaria local del Centro de Llamadas Europeo.
  * Estos contactos también pueden acceder a una base de conocimientos, preguntas frecuentes y otros recursos en línea.
  * Eviden confirma la recepción de cada incidencia notificada en un plazo de cuatro horas laborables del Centro de Soporte.
  * Los Service Packs, las actualizaciones y las mejoras del Producto con licencia se proporcionan sin coste adicional.
  * El usuario final puede obtener nuevas claves de licencia sin coste adicional si cambian los nombres de host de los servidores con licencia.
  * Es necesario iniciar sesión.

[Centro de atención](<https://customercare.evidian.com/>)

## Programa gratuito de formación y certificación {#training}

SafeKit ofrece formación y certificación en línea gratuitas. El programa abarca alta disponibilidad, arquitectura de clúster, instalación, configuración y administración. Incluye los módulos `mirror` y `farm`.

  * Estudie en línea a su propio ritmo y en cualquier momento.
  * El programa es gratuito.
  * Recibirá un certificado al completarlo.
  * 12 vídeos (aproximadamente 3 horas y 40 minutos) cubren una introducción, demostraciones, instalación, configuración avanzada y resolución de problemas.

[Formación y certificación gratuitas](</es/training/>)


{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}
