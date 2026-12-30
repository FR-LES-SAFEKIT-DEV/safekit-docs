---
title: "SafeKit 설치: Podman 고가용성 (mirror.safe)"
canonical: "https://safekit.eviden.com/ko/quick-install/safekit-quick-installation-guide-with-podman/"
description: "단계별 가이드: Linux에서 Podman용 SafeKit mirror.safe 모듈을 설치하고 실시간 컨테이너 데이터 복제 및 장애 조치를 구현하는 방법."
category: "quick-install"
lang: "ko"
topics: "Podman 고가용성 빠른 설치 가이드, SafeKit 고가용성 제한 사항, SafeKit/Podman 솔루션 개요, Linux에 SafeKit/Podman 솔루션 설치 (mirror.safe), SafeKit/Podman 솔루션의 단계별 구성, SafeKit mirror 솔루션 시연"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--podman-solution, installation-of-the-safekit--podman-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--podman-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "SafeKit 컨테이너 고가용성: 두 서버 간 컨테이너를 실시간 복제하고 자동 장애 조치 수행"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# SafeKit 설치: Podman 고가용성 (mirror.safe) {#install-safekit-for-podman-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

단계별 가이드: 컨테이너 데이터의 실시간 복제 및 자동 장애 조치를 위한 Linux 기반 Podman용 SafeKit mirror.safe 모듈 설치.

</div>

![SafeKit 컨테이너 고가용성: 두 서버 간 컨테이너를 실시간 복제하고 자동 장애 조치 수행](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit 설치: Podman 고가용성 (mirror.safe)](/images/ko/safekit-podman-5-1024-install.svg "w:512")

![SafeKit Podman 액티브/액티브 클러스터: 컨테이너 1은 서버 1에서, 컨테이너 2는 서버 2에서 기본으로 실행되며 각각 다른 서버로 실시간 복제됩니다](/images/ko/safekit-podman-active-active-720-720.svg "w:512")

액티브/액티브 클러스터에서 여러 컨테이너를 실행하려면 **mirror.safe** 모듈을 서로 다른 이름으로 여러 번 배포하여 컨테이너마다 모듈 하나를 사용합니다. 이 설치 가이드를 모듈마다 한 번씩 적용하고 컨테이너 이름, 복제 디렉터리 및 자체 가상 IP 주소를 설정합니다. 그런 다음 각 모듈의 기본 서버를 선택하여 두 서버 간에 부하를 분산할 수 있습니다.


{{%  insert-safekit-mirror-guide-ko app="Podman" mod="mirror"  %}}
 

## SafeKit/Podman 솔루션 개요 {#overview-of-the-safekit--podman-solution}

솔루션은 다음에서 설명합니다. **💡 [SafeKit: Podman 고가용성 및 실시간 데이터 복제 소프트웨어](</ko/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)**.

## Linux에 SafeKit/Podman 솔루션 설치 (mirror.safe) {#installation-of-the-safekit--podman-solution-on-linux-mirrorsafe}

### 사전 요구 사항 {#prerequisites}

  * SafeKit에서 다시 시작하려는 Podman 애플리케이션을 2개의 노드(가상 머신 또는 물리적 서버)에 설치해야 합니다.



{{%  insert-safekit-installation-package-linux-ko app="" mod="mirror"  %}}
 

### 간단한 컨테이너 이미지를 사용한 예시 {#example-with-a-simple-container-image}

이 예시에서는 SafeKit이 nginx(웹 서버) 컨테이너를 관리하는 방법을 보여드리겠습니다. 즉, 컨테이너에서 액세스하는 디렉터리를 복제하고 장애 발생 시 다른 노드에서 컨테이너를 다시 시작하는 방법입니다.

#### 사전 요구 사항 {#prerequisites-1}

  * **두 노드 모두에** 복제된 디렉터리를 만듭니다  
SafeKit에 의해 복제되고 nginx에서 제공하는 html 페이지를 포함할 디렉터리 **/replicated_dir_path**를 생성합니다
  * **두 노드 모두에** 초기 HTML 파일로 이 디렉터리를 채우세요
        
        cp index.html /replicated_dir_path

  * **두 노드 모두에** 컨테이너를 생성합니다  
두 노드 모두에서 **/replicated_dir_path** 디렉터리를 **/usr/share/nginx/html**에 바인딩하는 nginx 컨테이너를 생성합니다 
        
        podman container create --name mynginx -v /replicated_dir_path:/usr/share/nginx/html -p 9011:80 nginx


#### SafeKit은 구성 {#safekit-configuration}

  * **단계별 구성** 섹션으로 이동
  * **mirror.safe** 모듈을 생성하고 구성합니다
  * 장애 발생 시 전환될 **가상 IP 주소**를 설정합니다
  * **/replicated_dir_path**를 복제 디렉터리로 설정합니다
  * start_prim 및 stop_prim 스크립트에 각각 **podman start mynginx** 및 **podman stop mynginx**를 입력합니다  
참고: SE Linux를 사용하는 경우 "podman start --security-opt label=disable mynginx"를 사용해야 할 수 있습니다.
  * SafeKit mirror 모듈을 배포하고 시작합니다


#### 테스트 {#tests}

  * **http://vitual-ip:9011/index.html**에서 nginx에 대한 액세스를 테스트합니다
  * 테스트 복제:  
SafeKit PRIM 상태의 노드에서 복제된 디렉터리에 다른 HTML 파일을 추가합니다 
        
        cp page.html /replicated_dir_path

  * SafeKit PRIM 상태의 노드에서 mirror 모듈을 중지합니다
  * 보조 노드에서 컨테이너가 다시 시작되었는지 테스트합니다
  * **http://vitual-ip:9011/index.html** 및<strong> http://vitual-ip:9011/page.html</strong>에 대한 액세스를 테스트합니다


## SafeKit/Podman 솔루션의 단계별 구성 {#step-by-step-configuration-of-the-safekit--podman-solution}


{{%  insert-safekit-82-configuration-ko app="Podman" mod="mirror"  %}}
 

## SafeKit mirror 솔루션 시연 {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ko  %}}

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}