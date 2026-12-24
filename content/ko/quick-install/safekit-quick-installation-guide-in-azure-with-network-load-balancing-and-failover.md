---
title: "SafeKit 설치: Azure 부하 분산 (farm.safe)"
canonical: "https://safekit.eviden.com/ko/quick-install/safekit-quick-installation-guide-in-azure-with-network-load-balancing-and-failover/"
description: "단계별 가이드: Azure용 SafeKit farm.safe 모듈 설치. Azure 부하 분산 장치를 위해 애플리케이션 상태를 확인하고 장애 조치를 처리합니다."
category: "quick-install"
lang: "ko"
topics: "Azure 고가용성 빠른 설치 가이드, SafeKit 고가용성 제한 사항, SafeKit/Azure 솔루션 개요, Windows 및 Linux에 SafeKit/Azure 솔루션 설치 (farm.safe), SafeKit/Azure 솔루션 단계별 구성, SafeKit farm 솔루션 시연"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-solution, installation-of-the-safekit--azure-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--azure-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "SafeKit 클라우드 고가용성: 두 클라우드 가용 영역에 있는 두 서버 간 실시간 복제와 장애 조치"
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

# SafeKit 설치: Azure 부하 분산 (farm.safe) {#install-safekit-for-azure-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

단계별 가이드: Azure용 SafeKit farm.safe 모듈 설치. Azure 부하 분산 장치를 위해 애플리케이션 상태를 확인하고 장애 조치를 처리합니다.

아래 단계에 따라 클라우드 환경에 맞게 SafeKit을 구성하세요.

</div>

![SafeKit 클라우드 고가용성: 두 클라우드 가용 영역에 있는 두 서버 간 실시간 복제와 장애 조치](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![SafeKit 설치: Azure 부하 분산 (farm.safe)](/images/ko/safekit-farm-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-ko app="Azure" mod="farm"  %}}
 

## SafeKit/Azure 솔루션 개요 {#overview-of-the-safekit--azure-solution}

솔루션은 여기에서 설명합니다: **💡 [SafeKit: Microsoft Azure 로드 밸런싱 및 애플리케이션 고가용성 <span class="notranslate farm-term" translate="no">farm</span> 클러스터](</ko/solutions/azure-load-balancing-cluster-failover/>)**.

## Windows 및 Linux에 SafeKit/Azure 솔루션 설치 (farm.safe) {#installation-of-the-safekit--azure-solution-on-windows-and-linux-farmsafe}

### Microsoft Azure 부하 분산 장치 구성 {#configuration-of-the-microsoft-azure-load-balancer}

로드 밸런서는 가상 IP 주소로 구성되어야 합니다.  
그리고 로드 밸런서는 노드에 주기적으로 상태 패킷을 보내도록 구성되어야 합니다.  
이를 위해 SafeKit 노드 내에서 실행되는 상태 점검 기능을 제공하며,

  * <span class="notranslate farm-term" translate="no">farm</span> 모듈 상태가 UP (녹색)일 때 OK를 반환합니다
  * 다른 모든 상태에서는 NOT FOUND를 반환합니다


다음과 같이 Microsoft Azure 부하 분산 장치를 구성해야 합니다

  * HTTP 프로토콜
  * 포트 9010, SafeKit 웹 서버 포트
  * URL /var/modules/farm/ready.txt (<span class="notranslate farm-term" translate="no">farm</span>은 나중에 배포할 모듈 이름입니다)


자세한 내용은 [Microsoft Azure 부하 분산 장치 구성](<https://learn.microsoft.com/en-us/azure/load-balancer/>)을 참조하세요. 


⚠️ 아래 단계별 구성의 4단계에서 가상 IP 주소와 부하 분산 규칙을 구성하지 마십시오. 가상 IP 주소와 부하 분산 규칙은 Microsoft Azure 부하 분산 장치에 이미 설정되어 있습니다. 4단계에서 가상 IP와 부하 분산 규칙을 설정하는 것은 온프레미스 구성에만 유용합니다.

### Microsoft Azure 네트워크 보안 구성 {#configuration-of-the-microsoft-azure-network-security}

네트워크 보안은 다음 프로토콜 및 포트에 대한 통신을 허용하도록 구성해야 합니다

  * UDP - 4800 (SafeKit 노드 간의 safeadmin 서비스용)
  * UDP - 4803은 <span class="notranslate farm-term" translate="no">farm</span> 모듈(SafeKit 노드 간) 내의 하트비트 위한 것입니다
  * TCP – 9010은 로드 밸런서 상태 확인 및 http 모드에서 실행되는 SafeKit 웹 콘솔용입니다
  * TCP – 9001은 콘솔의 https 모드를 구성합니다
  * TCP – 9453은 https 모드에서 실행되는 SafeKit 웹 콘솔용입니다



{{%  insert-safekit-installation-package-windows-ko app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-ko app="" mod="mirror"  %}}
 

참고: 구성할 일반 **farm.safe** 모듈은 패키지 내에 포함되어 있습니다.

## SafeKit/Azure 솔루션 단계별 구성 {#step-by-step-configuration-of-the-safekit--azure-solution}


{{%  insert-safekit-82-farm-configuration-ko app="" mod="farm"  %}}
 

## SafeKit <span class="notranslate farm-term" translate="no">farm</span> 솔루션 시연 {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-ko  %}}

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}