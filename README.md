<div align="center">

# 🔐 SolveSecret (Secret Master)
**Python 3와 PyQt4로 제작한 GUI 기반 문자열 치환 암호화·복호화 프로그램**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![PyQt4](https://img.shields.io/badge/GUI-PyQt4-41CD52?style=flat-square&logo=qt&logoColor=white)

<p><strong>📅 <code>2019.02.11</code></strong></p>

</div>

---

## 📸 실행 화면

| 초기 메인 화면 | 평문 암호화 실행 |
| :---: | :---: |
| ![메인 화면](screenshots/main.png) | ![평문 암호화 실행](screenshots/encrypt.png) |

---

## 📌 프로젝트 소개

사용자 정의 치환(Substitution) 키 테이블을 직접 등록·관리하면서 평문을 암호화하거나 암호문을 복호화할 수 있는 **PyQt4 데스크톱 GUI 프로그램**입니다.

---

## 🛠 기술 스택

| 구분 | 기술 | 사용 목적 |
| :--- | :--- | :--- |
| **Language** | Python 3.x | 문자열 치환 매핑 및 GUI 이벤트 로직 구현 |
| **GUI Framework** | PyQt4 (`QtGui`, `QtCore`) | `QMainWindow` 화면 전환, `QListWidget` 키 목록, `subKey` 입력 창 |

---

## ⚙️ 작동 흐름

1. **모드 선택 (`MyDialog` 메인 화면)**
   - 실행 시 배경 이미지(`images/BackGround.jpg`)와 잠금 아이콘(`images/MainLock.png`)이 배치된 메인 화면이 열립니다.
   - **`암호문 복호화`** (`MainWindowState = 'Lock'`) 또는 **`평문 암호화`** (`MainWindowState = 'Solve'`) 버튼을 눌러 작업 화면으로 전환하며, 좌측 상단 뒤로가기 버튼(`MainBackClicked`)으로 이전 단계로 돌아갈 수 있습니다.
2. **치환 키 리스트 관리 (`KeyArrayList` / `SolveKeyArrayList`)**
   - 기본으로 시저 암호 방식의 알파벳 1칸 이동 키(`a:b, b:c, ...` / 역방향 `b:a, c:b, ...`)가 내장되어 있습니다.
   - **`Modify key list`** 를 누르면 키 관리 화면으로 전환되며, **`addKey`** · **`delete key`** · **`delete All`** 버튼으로 여러 개의 치환 키를 등록하거나 삭제할 수 있습니다.
3. **사용자 정의 키 등록 (`subKey` 서브 윈도우)**
   - `a:b,c:h,j:q` 형식으로 `원본문자:치환문자` 쌍을 입력해 **`OK`** 를 누르면 파싱·검증 후 현재 모드(암호화 또는 복호화)의 키 리스트에 즉시 추가됩니다. (형식 오류 시 `QMessageBox` 경고 출력)
4. **변환 실행 (`Start`)**
   - 상단 입력창(`QTextEdit`)에 문자열을 넣고 **`Start`** 를 누르면 등록된 모든 키 테이블을 순회하며 문자별 치환을 수행하고, 키별 변환 결과를 하단 `QListWidget`에 나열합니다.

---

## 📂 프로젝트 구조

```text
├── SolveSecret.py     # PyQt4 메인 윈도우(MyDialog), 키 등록 서브 창(subKey) 및 변환 로직
├── images/            # 프로그램 아이콘(Lock.png, Key.png) 및 UI 배경·버튼 리소스
└── screenshots/       # 메인 화면 · 평문 암호화 실행 화면 캡처
```

---

## 🚀 실행 및 사용 방법

> 본 프로젝트는 제작 당시 환경인 **Python 3.x + PyQt4** 를 기준으로 작성되었습니다.

```bash
python SolveSecret.py
```

1. 메인 화면에서 **`평문 암호화`** 또는 **`암호문 복호화`** 를 선택합니다.
2. 필요 시 **`Modify key list`** → **`addKey`** 를 눌러 `a:b,c:d` 형태로 나만의 치환 키를 추가합니다.
3. 상단 입력창에 변환할 문장을 입력한 뒤 **`Start`** 버튼을 클릭해 결과를 확인합니다.
