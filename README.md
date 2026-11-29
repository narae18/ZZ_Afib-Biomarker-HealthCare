# ZZ_Afib-Biomarker-HealthCare

유전체데이터를 포함한 사용자의 바이오마커데이터를 기반으로한 심방세동 질환 예측 관리 서비스 "지피지기"

## 구성

- `ZZ_Back/`: Spring Boot 기반 백엔드 API
- `ZZ_chatbot/`: Python 챗봇 서비스

## 백엔드 설정

비밀값은 저장소에 두지 않습니다. 실행 환경에서 아래 환경변수를 설정해야 합니다.

- `DB_URL`
- `DB_USERNAME`
- `DB_PASSWORD`
- `JWT_SECRET`
- `CHATBOT_API_URL`

## 원본 저장소

- Backend: https://github.com/ZippyZiggyDGU/ZZ_Back
- Chatbot: https://github.com/ZippyZiggyDGU/ZZ_chatbot

각 원본 저장소는 `upstream-back`, `upstream-chatbot` 원격으로 참조합니다. 이 모노레포 변경은 개인 저장소 `origin`에만 올립니다.

## 라이선스

현재 별도의 오픈소스 라이선스는 지정하지 않았습니다.
