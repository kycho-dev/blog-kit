# 오조팸의 일과 일상 · OhCho Family

[네이버 블로그](https://blog.naver.com/ohchofamily)의 다음 글을 쓸 때 꺼내 보는 편집 노트입니다. 기존 글 50편에서 장르별 말투와 글을 여는 방식을 살폈습니다. [문체 가이드](writing-style.md)에서 내 글과 가까운 예시를 고르고, [발행 글 목록](published/index.md)에서 원문을 찾아보세요.

## ChatGPT Work에서 이어 쓰기

ChatGPT의 **블로그** 프로젝트에서 Work를 열고 평소처럼 소재를 건네세요. 새 프로젝트로 옮길 때는 프로젝트 설정의 **지침**에 아래 문단을 한 번 저장하세요. GitHub 플러그인을 사용하는 경우 `kycho-dev/blog-kit`에 읽기 권한을 부여하세요. 공개 파일은 아래 지침의 주소로도 열 수 있습니다. [ChatGPT의 GitHub 연결 안내](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt)

> OhCho Family 블로그 글을 새로 쓰거나 고칠 때마다 https://github.com/kycho-dev/blog-kit 의 main 브랜치에서 AGENTS.md와 writing-style.md의 최신 내용을 먼저 읽고, 주제에 맞는 templates/ 파일을 적용하세요. 제목·검색어는 seo-guide.md, 발행이나 수정 발행은 publishing-guide.md를 참조하세요. 파일을 열 수 없으면 사용자에게 알리고 해당 지침을 요청하세요. 사용자가 제공한 경험과 확인한 사실만 글에 쓰세요.

예를 들어 “점심에 다시 간 가게 이야기야. 기다린 시간, 주문한 메뉴, 지난번과 달랐던 점은 아래에 적었어. 일상 기록 초안으로 써 줘.”처럼 부탁하면 됩니다.

## 글 한 편의 작업 순서

1. [전체 작업 지침](AGENTS.md)과 [문체 가이드](writing-style.md)를 읽고 양식을 고릅니다.
2. 양식을 복사해 `drafts/`에서 씁니다. 로컬에서는 `python3 scripts/new_draft.py daily-life "다시 간 점심집"`으로 초안을 만들 수 있습니다. 대괄호 안 메모와 쓰지 않은 단락은 발행 전에 지웁니다.
3. [검색 편집 가이드](seo-guide.md)로 제목과 소제목을 다듬고, [발행 절차](publishing-guide.md)에 따라 네이버 미리보기를 확인합니다. 발행한 뒤 주소는 [발행 글 목록](published/index.md)에 남깁니다.

| 네이버 카테고리 | 이 양식이 어울리는 글 |
| --- | --- |
| [일상 기록](templates/daily-life.md) | 한 메뉴를 다시 고르는 이유, 직장 점심, 가족 나들이 |
| [미국 간호사 취업·이민](templates/us-nursing.md) | 문호, 인터뷰, 면허 신청에서 내 조건 확인하기 |
| [육아](templates/parenting.md) | 아이와 해 본 일, 보호자가 지금 결정해야 할 일 |
| [스포츠](templates/sports.md) | 경기 결과의 의미, 순위 경우의 수, 다음 경기 시간 |
| [일 기록](templates/work-log.md) | 개발 중 막힌 지점, 실제로 한 시도와 그 결과 |
| [기타](templates/explainers.md) | 생활·문화·경제 소식에서 생긴 질문 하나 풀기 |

`assets/`에는 공개할 썸네일과 이미지, `published/`에는 발행본 또는 발행 주소, `scripts/`에는 편집 보조 도구를 둡니다. 이 저장소는 공개되어 있으므로 개인 사진 원본이나 미공개 초안을 로컬에서 쓰는 동안에는 해당 파일을 커밋하지 마세요.
