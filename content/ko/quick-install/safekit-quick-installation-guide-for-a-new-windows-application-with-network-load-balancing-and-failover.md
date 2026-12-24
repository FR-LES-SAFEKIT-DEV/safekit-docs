---
title: "SafeKit 설치: Windows 부하 분산 (farm.safe)"
canonical: "https://safekit.eviden.com/ko/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-network-load-balancing-and-failover/"
description: "단계별 가이드: 가상 IP 기반 애플리케이션의 네트워크 부하 분산 및 장애 조치를 위한 Windows용 SafeKit farm.safe 모듈 설치."
category: "quick-install"
lang: "ko"
topics: "Windows 고가용성 빠른 설치 가이드, SafeKit 고가용성 제한 사항, SafeKit/Windows 솔루션 개요, SafeKit/Windows 솔루션(farm.safe) 설치, SafeKit/Windows 솔루션 단계별 구성, SafeKit farm 솔루션 시연"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-of-the-safekit--windows-solution-farmsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "SafeKit을 이용한 Windows 고가용성: 데스크톱 애플리케이션을 실행하는 두 서버가 실시간 복제하며 사용자는 가상 IP로 연결"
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

# SafeKit 설치: Windows 부하 분산 (farm.safe) {#install-safekit-for-windows-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

단계별 가이드: 가상 IP 기반 애플리케이션의 네트워크 부하 분산 및 장애 조치를 위한 Windows용 SafeKit farm.safe 모듈 설치.

</div>

![SafeKit을 이용한 Windows 고가용성: 데스크톱 애플리케이션을 실행하는 두 서버가 실시간 복제하며 사용자는 가상 IP로 연결](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![SafeKit 설치: Windows 부하 분산 (farm.safe)](/images/ko/safekit-farm-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-ko app="Windows" mod="farm"  %}}
 

## SafeKit/Windows 솔루션 개요 {#overview-of-the-safekit--windows-solution}

솔루션은 여기에서 설명합니다: **💡 [SafeKit: 올인원 Windows 로드 밸런싱 및 고가용성 소프트웨어](</ko/solutions/windows-load-balancing-failover/>)**.

## SafeKit/Windows 솔루션(farm.safe) 설치 {#installation-of-the-safekit--windows-solution-farmsafe}

### 사전 요구 사항 {#prerequisites}

  * <span class="notranslate farm-term" translate="no">farm</span>에 설치하려는 애플리케이션이 2개 이상의 노드(가상 머신 또는 물리적 서버)에 설치되어 있어야 합니다.



{{%  insert-safekit-installation-package-windows-ko app="" mod="farm"  %}}
 

참고: 구성할 일반 **farm.safe** 모듈은 패키지 내에 포함되어 있습니다.

## SafeKit/Windows 솔루션 단계별 구성 {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-farm-configuration-ko app="Windows" mod="farm"  %}}
 

## SafeKit <span class="notranslate farm-term" translate="no">farm</span> 솔루션 시연 {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-ko  %}}

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}