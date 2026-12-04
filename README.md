# SolveSecret (Secret Master)

Python 3와 PyQt4로 제작한 GUI 기반 문자열 암호화·복호화 데스크톱 프로그램입니다.

## 주요 기능

- **평문 암호화 / 암호문 복호화**: 메인 화면에서 모드를 선택해 입력 문자열을 변환
- **치환 키 리스트 관리**: 기본 치환 키 외에 사용자 지정 키를 추가·조회·선택 삭제·전체 삭제 가능
- **커스텀 키 입력 창(`subKey`)**: 별도 서브 윈도우를 통해 새로운 치환 키를 등록해 암·복호화에 적용

## 기술 스택

- Python 3.x
- PyQt4 (`PyQt4.QtGui`, `PyQt4.QtCore`)

## 주요 구조

```text
├── SolveSecret.py     # PyQt4 메인 윈도우, 암복호화 및 키 관리 로직
└── images/            # 배경 및 아이콘 이미지 리소스
```

## 실행 방법

Python 3 및 PyQt4가 설치된 환경에서 실행합니다.

```bash
python SolveSecret.py
```