# MFILERENAMER (Kivy/Android)

안드로이드에서 동작하는 Python(Kivy) 기반 일괄 파일명 변경 앱입니다.

## 주요 기능
- 여러 파일 선택 후 접두어/접미어/일련번호({OrderNo})로 이름 일괄 변경
- 기존 파일명 유지 여부 선택
- 변경 결과 미리보기 및 상태 표시

## 실행 및 빌드
1. Python 3.x, Kivy 설치 (PC 테스트)
2. buildozer 설치 및 환경설정 (Android 빌드)
3. PC에서: `python main.py`
4. Android APK: `buildozer -v android debug`

## 파일 구성
- main.py : Kivy 기반 메인 앱
- README.md : 설명서

## 참고
- {OrderNo}는 파일 개수에 맞춰 01, 02, ...처럼 0으로 자리수를 맞춰 변경됩니다.
- buildozer.spec 파일은 buildozer 명령 실행 시 자동 생성됩니다.
