---
title: "SafeKit 설치: Hyper-V 고가용성 (hyperv.safe)"
canonical: "https://safekit.eviden.com/ko/quick-install/safekit-quick-installation-guide-with-hyper-v/"
description: "단계별 가이드: Hyper-V VM 복제 및 장애 조치를 통해 VM 수준의 고가용성을 위한 SafeKit hyperv.safe 모듈을 설치합니다."
category: "quick-install"
lang: "ko"
topics: "Hyper-V 고가용성 빠른 설치 가이드, SafeKit 고가용성 제한 사항, SafeKit/Hyper-V 솔루션 개요, Windows에 SafeKit/Hyper-V 솔루션 설치 (hyperv.safe), SafeKit/Hyper-V 솔루션 단계별 구성, SafeKit/Hyper-V 솔루션 시연"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--hyper-v-solution, installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe, step-by-step-configuration-of-the-safekit--hyper-v-solution, demonstration-of-the-safekit--hyper-v-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "SafeKit 가상 머신 고가용성: 두 하이퍼바이저 호스트 간 가상 머신을 복제하고 장애 후 두 번째 호스트에서 재시작"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# SafeKit 설치: Hyper-V 고가용성 (hyperv.safe) {#install-safekit-for-hyper-v-high-availability-hypervsafe}

<div class="hero">

<div class="hero-copy">

단계별 가이드: 서버 2대 간 Hyper-V VM의 복제 및 장애 조치로 VM 수준 고가용성을 제공하는 SafeKit hyperv.safe 모듈 설치.

</div>

![SafeKit 가상 머신 고가용성: 두 하이퍼바이저 호스트 간 가상 머신을 복제하고 장애 후 두 번째 호스트에서 재시작](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit 설치: Hyper-V 고가용성 (hyperv.safe)](/images/ko/safekit-vm-repli-720-720-install.svg "w:512")

여러 가상 머신을 액티브-액티브 클러스터에서 실행하려면 **hyperv.safe** 모듈을 서로 다른 이름으로 여러 번 배포하여 가상 머신마다 모듈 하나를 사용합니다. 각 모듈에 대해 가상 머신 이름을 지정하여 이 설치 가이드를 한 번씩 적용합니다. 그런 다음 각 모듈의 기본 서버를 선택하여 두 서버 간에 부하를 분산할 수 있습니다.

![SafeKit Hyper-V 액티브-액티브 클러스터: VM 1은 서버 1에서, VM 2는 서버 2에서 기본으로 실행되며 각각 다른 서버로 실시간 복제됩니다](/images/ko/safekit-hyperv-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-ko app="Hyper-V" mod="hyperv"  %}}
 

## SafeKit/Hyper-V 솔루션 개요 {#overview-of-the-safekit--hyper-v-solution}

솔루션은 여기에서 설명합니다: **💡 [공유 스토리지(SAN) 없이 Hyper-V 고가용성을 구현하는 간단한 방법](</ko/solutions/hyper-v-replication-automatic-failover-load-balancing/>)**

## Windows에 SafeKit/Hyper-V 솔루션 설치 (hyperv.safe) {#installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe}

### 사전 요구 사항 {#prerequisites}

  * Hyper-V 역할은 2개의 Windows 노드에 설치됩니다(PC용 Windows 포함한 모든 Windows 버전에 무료로 포함).
  * 하나 이상의 가상 머신에 설치된 중요 애플리케이션.
  * Hyper-V 호스트당 최대 32개의 가상 머신.
  * 복제된 총 데이터는 몇 테라바이트로 제한됩니다. 이보다 많아지면 재동기화 시간이 상당히 길어집니다.
  * 노드 간 최소 1Gb/s의 상호 연결(더 빠른 재동기화를 위해 10Gb/s 권장).
  * IP 장애 조치에는 동일한 LAN 또는 확장 LAN (L2)의 두 노드가 모두 필요합니다. 라우팅된 L3 네트워크는 지원되지 않습니다(🛠️ [클라우드 로드 밸런서](</ko/resources/safekit-user-guide-82/#Cloud>) 제외).



{{%  insert-safekit-siemens-license-ko  %}}

{{%  insert-safekit-installation-package-windows-ko app="Hyper-V" mod="hyperv"  %}}

{{%  insert-safekit-82-installation-module-windows-ko app="Hyper-V" mod="hyperv"  %}}
 

## SafeKit/Hyper-V 솔루션 단계별 구성 {#step-by-step-configuration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-82-hyper-v-configuration-ko app="Hyper-V" mod="hyperv"  %}}
 

## SafeKit/Hyper-V 솔루션 시연 {#demonstration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-hyperv-video-ko  %}}

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}