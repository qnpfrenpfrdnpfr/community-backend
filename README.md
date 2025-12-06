# 🚀 Community Backend (FastAPI)

이 프로젝트는 **FastAPI 기반 커뮤니티 서비스 백엔드**입니다.  
회원가입, 로그인, 프로필 이미지 업로드, 게시글 CRUD, 댓글 CRUD 기능을 제공합니다.  
프론트엔드는 별도 저장소(frontend)에서 제공되며 이 API와 통신하여 작동합니다.

---

## 📌 주요 기능 (Features)

### 🔐 인증 & 회원 관리
- 이메일 기반 회원가입
- 닉네임, 비밀번호 저장
- 프로필 이미지 업로드
- 로그인 기능
- 회원 정보 수정

### 📝 게시글 기능
- 게시글 작성 (이미지 업로드 포함)
- 게시글 목록 조회
- 게시글 상세 조회
- 게시글 수정
- 게시글 삭제
- 본인 게시글만 수정/삭제 가능

### 💬 댓글 기능
- 댓글 작성
- 댓글 조회
- 댓글 삭제 (본인만 삭제 가능)

---

## 📂 프로젝트 구조
backend/
├── app/
│ ├── init.py
│ ├── main.py
│ ├── database.py
│ ├── models.py
│ ├── schemas.py
│ ├── crud.py
│ ├── auth_utils.py
│ └── routes/
│ ├── auth_route.py
│ ├── user_route.py
│ ├── post_route.py
│ └── comment_route.py
│
├── uploads/ # 업로드된 이미지 저장 폴더
├── community.db # SQLite DB 파일
└── README.md



---

