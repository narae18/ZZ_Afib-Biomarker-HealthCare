<div align="center">

# 💚 지피지기

### 다유전자 위험 점수(PRS)와 바이오마커 데이터를 활용한 심방세동 예측·관리 서비스

<img src="https://img.shields.io/badge/Health-Atrial%20Fibrillation-2E7D32?style=for-the-badge" alt="Atrial fibrillation health service" />
<img src="https://img.shields.io/badge/Backend-Spring%20Boot-43A047?style=for-the-badge&logo=springboot&logoColor=white" alt="Spring Boot" />
<img src="https://img.shields.io/badge/Chatbot-Flask-66BB6A?style=for-the-badge&logo=flask&logoColor=white" alt="Flask chatbot" />
<img src="https://img.shields.io/badge/ML-PRS%20%2B%20ONNX-81C784?style=for-the-badge" alt="PRS and ONNX" />

<br />

**나의 건강 데이터를 이해하고, 심방세동 예방 관리를 시작하도록 돕는 서비스**<br />
예측 결과와 건강 콘텐츠, 질의응답을 한 흐름으로 연결합니다.

</div>

---

## 🎬 서비스 작동 화면

아래 영상에서 사용자가 서비스를 이용하는 화면 흐름을 확인할 수 있습니다.

https://github.com/user-attachments/assets/3fe84909-9fcf-49f2-b06c-838205944181

## 🌿 어떤 서비스인가요?

**지피지기**는 사용자의 유전체 기반 다유전자 위험 점수(PRS)와 건강 정보를 활용해 심방세동 관련 예측 결과를 제공하고, 결과에 맞는 건강 콘텐츠와 챗봇 상담을 연결하는 심혈관 건강 관리 서비스입니다.

사용자는 연령, 성별, 수축기 혈압, 흡연 여부, 검사 시점의 나이, PRS 등의 정보를 제출합니다. 백엔드는 별도의 예측 API에 분석을 요청하고, 받은 결과를 계정별 기록으로 저장합니다. 예측 결과와 흡연 여부를 바탕으로 건강 매거진을 추천하며, 별도의 챗봇 서비스에 심혈관 건강 관련 질문을 전달합니다.

> **의료 안내:** 이 프로젝트는 건강 정보 제공과 관리 보조를 위한 서비스입니다. 예측 결과는 의사의 진단이나 치료를 대신하지 않으며, 실제 건강 판단은 의료 전문가와 상담해야 합니다.

## ✨ 사용자에게 제공하는 기능

| 기능 | 사용자가 할 수 있는 일 |
| --- | --- |
| 🧬 심방세동 예측 | PRS와 건강 입력값을 바탕으로 모델 예측 결과와 확률을 확인합니다. |
| 📈 결과 기록 | 로그인한 사용자의 예측 결과를 저장하고 날짜별 기록을 조회합니다. |
| 📚 건강 콘텐츠 추천 | 예측 결과 구간과 흡연 여부를 고려한 건강 매거진을 확인합니다. |
| 💬 건강 챗봇 | 질문과 의도를 보내 심혈관·유전체 관련 안내를 받습니다. |
| 👤 계정 관리 | 회원가입, 로그인, 토큰 재발급, 비밀번호 변경과 마이페이지 기능을 이용합니다. |
| 🏆 랭킹 조회 | 서비스에서 제공하는 사용자 랭킹 정보를 조회합니다. |

## 🧭 서비스 이용 흐름

1. 사용자가 계정을 만들고 로그인합니다.
2. 예측 화면에서 나이, 성별, 수축기 혈압, 검사 시점의 나이, 흡연 여부, PRS 값을 입력합니다.
3. Spring Boot 백엔드가 예측 API에 입력값을 전달하고, 응답받은 결과를 사용자 계정과 날짜에 연결해 저장합니다.
4. 사용자는 예측 결과와 이전 기록을 확인합니다.
5. 결과 구간과 흡연 여부를 기준으로 건강 매거진 콘텐츠를 추천받습니다.
6. 필요하면 챗봇에 질문을 보내 심혈관 건강 관련 답변을 확인합니다.

```mermaid
flowchart LR
    U[사용자] -->|건강 정보와 PRS 입력| B[Spring Boot 백엔드]
    B -->|예측 요청| M[별도 예측 API / ONNX 모델]
    M -->|예측 결과와 확률| B
    B -->|계정별 결과·이력 저장| DB[(MySQL)]
    B -->|결과·흡연 여부 기반 추천| C[건강 매거진]
    U -->|질문과 의도| B
    B -->|챗봇 요청| H[Flask + HyperCLOVA X 챗봇]
    H -->|응답| B
    B --> U
```

## 🧩 프로젝트 구성

이 저장소는 기존에 분리되어 있던 백엔드와 챗봇을 한 저장소에서 볼 수 있도록 합친 모노레포입니다.

| 폴더 | 역할 | 주요 기술 |
| --- | --- | --- |
| [`ZZ_Back/`](ZZ_Back/) | 회원·인증, 예측 요청과 결과 기록, 매거진, 챗봇 연동 API | Java 17, Spring Boot 3, Spring Security, Spring Data JPA, MySQL |
| [`ZZ_chatbot/`](ZZ_chatbot/) | 질문과 의도를 받아 생성형 답변을 반환하는 챗봇 API | Python, Flask, PyTorch, Transformers, HyperCLOVA X 모델 |

이 모노레포에는 **백엔드와 챗봇 코드가 포함**되어 있습니다. 영상에 보이는 전체 서비스 UI 코드는 이 저장소의 두 하위 프로젝트에 포함되어 있지 않습니다. 예측 모델 API도 백엔드와 별도로 운영됩니다.

## 🛠️ 기술 아키텍처

### 백엔드 — `ZZ_Back/`

- Spring Boot 기반 REST API
- Spring Security 및 JWT 기반 인증 흐름
- Spring Data JPA와 MySQL을 이용한 사용자·예측·매거진 데이터 관리
- 심방세동 예측 API 호출 및 결과 이력 저장
- 챗봇 API 호출과 매거진 추천 로직

### 챗봇 — `ZZ_chatbot/`

- Flask의 `/chat` 엔드포인트에서 `intent`, `question`을 전달받습니다.
- Hugging Face의 `naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B` 모델과 Transformers로 답변을 생성합니다.
- 첫 실행 시 모델과 토크나이저를 내려받아 로딩합니다. 모델 크기와 실행 환경에 따라 시작 시간과 자원 사용량이 달라질 수 있습니다.

### 예측 요청 데이터

현재 백엔드 요청 DTO에서 사용하는 입력 필드는 다음과 같습니다.

| 필드 | 설명 |
| --- | --- |
| `age` | 나이 |
| `sex` | 성별 코드 |
| `ASBP` | 수축기 혈압 입력값 |
| `exam1_age` | 검사 시점의 나이 |
| `smoke` | 흡연 여부 코드 |
| `PRSice2` | PRS 값 |

예측 API 응답은 `label`과 두 클래스의 `probabilities` 배열로 구성됩니다. 백엔드는 이 중 양성 클래스 확률을 결과값으로 저장하고, 현재 구현에서는 `0.5`를 기준으로 label을 계산합니다.

## 🚀 로컬 실행 준비

### 필요한 환경

- Java 17
- Python 환경 및 `pip`
- MySQL 데이터베이스
- 챗봇 모델을 내려받고 실행할 수 있는 메모리·연산 자원
- 백엔드가 호출하는 별도 예측 API 접근 환경

### 1. 챗봇 실행

```bash
cd ZZ_chatbot
pip install -r requirements.txt
python chat_api.py
```

챗봇 API는 기본적으로 `0.0.0.0:8000`에서 실행됩니다. 모델을 처음 실행할 때 Hugging Face 모델 다운로드가 발생합니다.

### 2. 백엔드 환경 변수 설정

DB 연결 정보와 JWT 서명 키는 환경 변수로 전달합니다. 실제 값이나 운영 비밀값은 저장소에 커밋하지 마세요.

| 환경 변수 | 용도 | 예시 형식 |
| --- | --- | --- |
| `DB_URL` | MySQL JDBC 주소 | `jdbc:mysql://localhost:3306/your_database` |
| `DB_USERNAME` | DB 사용자명 | 로컬 DB 계정 |
| `DB_PASSWORD` | DB 비밀번호 | 로컬 DB 비밀번호 |
| `JWT_SECRET` | JWT 서명 키 | 충분히 긴 임의의 비밀값 |
| `CHATBOT_API_URL` | 설정 파일에 선언된 챗봇 API 주소 | `http://localhost:8000/chat` |

현재 `ChatbotService`에는 챗봇 주소 `http://localhost:8000/chat`가 직접 지정되어 있습니다. 다른 주소로 연결하려면 코드의 실제 호출 주소와 설정을 함께 확인해야 합니다. 예측 서비스 주소도 현재 `PredictService`에 직접 지정되어 있으며, 로컬 실행 시 해당 API에 접근할 수 있어야 합니다.

### 3. Spring Boot 백엔드 실행

저장소 루트에서 데이터베이스 및 필수 환경 변수를 설정한 다음 실행합니다.

```bash
cd ZZ_Back
./gradlew bootRun
```

Windows에서는 다음 명령을 사용할 수 있습니다.

```powershell
cd ZZ_Back
.\gradlew.bat bootRun
```

## 🔌 주요 API

| 경로 | 기능 |
| --- | --- |
| `POST /signup` | 회원가입 |
| `POST /login` | 로그인 및 토큰 발급 |
| `POST /reissue` | 토큰 재발급 |
| `PATCH /change-pw` | 비밀번호 변경 |
| `GET /mypage` | 마이페이지 정보 조회 |
| `POST /predict` | 심방세동 예측 요청 및 결과 저장 |
| `GET /get-logs` | 예측 이력 조회 |
| `GET /api/recommend/{userId}` | 사용자 예측 결과 기반 매거진 추천 |
| `POST /api/chat` | 백엔드를 통한 챗봇 질문 |
| `GET /rank` | 랭킹 조회 |
| `GET /magazine` | 매거진 목록 조회 |

보호된 API는 JWT 인증이 필요할 수 있습니다. 요청/응답 DTO와 보안 설정에서 각 엔드포인트의 상세 조건을 확인해 주세요.

## 🔐 설정 및 데이터 주의사항

- 비밀번호, JWT 키, DB 접속 정보 같은 비밀값은 환경 변수 또는 로컬 비밀 설정으로 관리하고 Git에 올리지 않습니다.
- 사용자 입력과 예측 결과는 서비스 운영 환경에서 민감한 건강 정보가 될 수 있습니다. 실제 배포 시 접근 제어, 암호화, 보관 기간, 동의 절차를 별도로 점검해야 합니다.
- 챗봇은 생성형 모델의 답변을 반환하므로 내용이 부정확하거나 일반적인 안내일 수 있습니다. 의료적 판단이나 응급 대응에 사용하지 마세요.
- 예측 결과는 모델과 데이터에 기반한 참고 정보이며, 개인의 확정 진단이나 미래 발병을 보장하지 않습니다.

## 🗂️ 저장소 구조

```text
ZZ_Afib-Biomarker-HealthCare/
├─ ZZ_Back/                   # Spring Boot 백엔드
│  ├─ src/main/java/          # API, 도메인, 서비스, 저장소
│  ├─ src/main/resources/     # 설정과 모델 리소스
│  ├─ build.gradle
│  └─ README.md
├─ ZZ_chatbot/                # Flask 챗봇 API
│  ├─ chat_api.py
│  ├─ requirements.txt
│  └─ README.md
└─ README.md                  # 프로젝트 소개와 실행 안내
```

## 🔗 원본 저장소

- Backend: [ZippyZiggyDGU/ZZ_Back](https://github.com/ZippyZiggyDGU/ZZ_Back)
- Chatbot: [ZippyZiggyDGU/ZZ_chatbot](https://github.com/ZippyZiggyDGU/ZZ_chatbot)

이 저장소는 두 프로젝트를 `ZZ_Back/`, `ZZ_chatbot/` 하위 디렉터리에 모은 개인 모노레포입니다. 원본 저장소를 직접 변경하지 않습니다.

## 📄 라이선스

현재 이 저장소에는 별도의 오픈소스 라이선스가 지정되어 있지 않습니다.

<div align="center">

---

**Know yourself, care for your heart.** 💚

</div>
