<div align="center">

# 🔐 SolveSecret (Secret Master)
**Python 3와 PyQt4로 제작한 GUI 기반 문자열 암호화·복호화 프로그램**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![PyQt4](https://img.shields.io/badge/GUI-PyQt4-41CD52?style=flat-square&logo=qt&logoColor=white)


<p><strong>📅 최초 개발: <code>2019.07.22</code></strong></p>

</div>

---

## ✨ 주요 기능

| 기능 | 설명 |
| :--- | :--- |
| **평문 암호화 / 암호문 복호화** | 메인 화면에서 모드를 전환해 입력 문자열을 즉시 변환 |
| **치환 키 리스트 관리** | 등록된 치환 키 목록 조회, 선택 삭제, 전체 삭제 지원 |
| **커스텀 키 추가 (`subKey`)** | 별도 서브 윈도우를 열어 사용자 정의 치환 키 규칙 추가 |

---

## 📂 프로젝트 구조

```text
├── SolveSecret.py     # PyQt4 메인 윈도우(MyDialog), 서브 윈도우(subKey) 및 변환 로직
└── images/            # 배경 및 잠금 아이콘 리소스
```

---

## 🚀 실행 방법

Python 3 및 `PyQt4`가 설치된 환경에서 실행합니다.

```bash
python SolveSecret.py
```