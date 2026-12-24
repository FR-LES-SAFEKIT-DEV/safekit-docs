---
title: "SafeKit 설치: Apache 부하 분산 (apachefarm.safe)"
canonical: "https://safekit.eviden.com/ko/quick-install/safekit-quick-installation-guide-with-network-load-balancing-and-failover/"
description: "단계별 가이드: Apache 웹 서버의 네트워크 부하 분산 및 장애 조치를 위한 Windows 또는 Linux용 SafeKit apache_farm.safe 모듈 설치."
category: "quick-install"
lang: "ko"
topics: "Apache 고가용성 빠른 설치 가이드, SafeKit 고가용성 제한 사항, SafeKit/Apache 솔루션 개요, Windows 및 Linux에 SafeKit/Apache 솔루션 설치 (apachefarm.safe), SafeKit/Apache 솔루션 단계별 구성, SafeKit farm 솔루션 시연"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--apache-solution, installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe, step-by-step-configuration-of-the-safekit--apache-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "SafeKit 웹 서버 팜: 인터넷 트래픽을 네 대의 웹 서버에 분산하여 다양한 장치의 사용자에게 서비스 제공"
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

# SafeKit 설치: Apache 부하 분산 (apache_farm.safe) {#install-safekit-for-apache-load-balancing-apache_farmsafe}

<div class="hero">

<div class="hero-copy">

단계별 가이드: Apache 웹 서버의 네트워크 부하 분산 및 장애 조치를 위한 Windows 또는 Linux용 SafeKit apache_farm.safe 모듈 설치.

</div>

![SafeKit 웹 서버 팜: 인터넷 트래픽을 네 대의 웹 서버에 분산하여 다양한 장치의 사용자에게 서비스 제공](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![SafeKit 설치: Apache 부하 분산 (apachefarm.safe)](/images/ko/safekit-farm-apache-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-ko app="Apache" mod="apache_farm"  %}}
 

## SafeKit/Apache 솔루션 개요 {#overview-of-the-safekit--apache-solution}

솔루션은 다음에서 설명합니다. **💡 [SafeKit: 올인원 Apache 로드 밸런싱 및 고가용성 소프트웨어](</ko/solutions/apache-load-balancing-failover-2/>)**.

## Windows 및 Linux에 SafeKit/Apache 솔루션 설치 (apache_farm.safe) {#installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe}

### 사전 요구 사항 {#prerequisites}

  * 2개 이상의 노드(가상 머신 또는 물리적 서버)에 Apache 설치되어 있어야 합니다.



{{%  insert-safekit-installation-package-windows-ko app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-ko app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-installation-package-linux-ko app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-linux-ko app="Apache" mod="apache_farm"  %}}
 

## SafeKit/Apache 솔루션 단계별 구성 {#step-by-step-configuration-of-the-safekit--apache-solution}


{{%  insert-safekit-82-farm-configuration-ko app="Apache" mod="apache_farm"  %}}
 

## SafeKit <span class="notranslate farm-term" translate="no">farm</span> 솔루션 시연 {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-ko  %}}

{{%  insert-safekit-hub-ko app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-ko  %}}