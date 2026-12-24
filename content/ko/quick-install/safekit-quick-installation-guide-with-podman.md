---
title: "SafeKit 설치: Podman 고가용성 (mirror.safe)"
canonical: "https://safekit.eviden.com/ko/quick-install/safekit-quick-installation-guide-with-podman/"
description: "단계별 가이드: 컨테이너 데이터의 실시간 복제 및 자동 장애 조치를 위한 Linux 기반 Podman용 SafeKit mirror.safe 모듈 설치."
category: "quick-install"
lang: "ko"
topics: "Podman 고가용성 빠른 설치 가이드, SafeKit 고가용성 제한 사항, SafeKit/Podman 솔루션 개요, Linux에 SafeKit/Podman 솔루션 설치 (mirror.safe), SafeKit/Podman 솔루션의 단계별 구성, SafeKit mirror 솔루션 시연"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--podman-solution, installation-of-the-safekit--podman-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--podman-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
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
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# SafeKit 설치: Podman 고가용성 (mirror.safe) {#install-safekit-for-podman-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

단계별 가이드: 컨테이너 데이터의 실시간 복제 및 자동 장애 조치를 위한 Linux 기반 Podman용 SafeKit mirror.safe 모듈 설치.

</div>

![SafeKit 컨테이너 고가용성: 두 서버 간 컨테이너를 실시간 복제하고 자동 장애 조치 수행](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit 설치: Podman 고가용성 (mirror.safe)](/images/ko/safekit-podman-5-1024-install.svg "w:512")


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
  * **http://vitual-ip:9011/index.html** 및** http://vitual-ip:9011/page.html**에 대한 액세스를 테스트합니다


## SafeKit/Podman 솔루션의 단계별 구성 {#step-by-step-configuration-of-the-safekit--podman-solution}


{{%  insert-safekit-82-configuration-ko app="Podman" mod="mirror"  %}}
 

## SafeKit mirror 솔루션 시연 {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ko  %}}

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}