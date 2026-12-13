# Exam Study Guide · 시험 대비 참고서 제작 스킬

강의자료를 그대로 나열하지 않고 **개념 이해 → 핵심 키워드·순서 암기 → 실전 문제 → 정답 및 해설**의 단일 PDF 참고서로 만드는 범용 Agent Skill입니다. 한국어 강의에 최적화했으며 다른 과목과 언어에도 적용할 수 있습니다.

## 구성

- `SKILL.md`: 호출 조건과 제작 절차
- `references/design-system.md`: A4 그리드, 타이포그래피, 색상, 정렬, 페이지 유형
- `references/editorial-workflow.md`: 원본·녹음 대조, 설명과 관계 중심 집필, 출처 관리
- `references/quality-checklist.md`: 내용·디자인·PDF 검수 기준
- `assets/textbook.css`: 실제 조판에 사용하는 CSS
- `examples/sample.html`: 표지, 목차, 개념, 암기, 문제, 정답, 출처를 보여 주는 가상 교재
- `scripts/render.py`: HTML → PDF 렌더러
- `scripts/check_pdf.py`: 페이지 크기, 텍스트, 글자 크기·경계 검사

## Codex에서 설치

이 폴더 전체를 `~/.agents/skills/exam-study-guide/` (사용자 범위) 또는 프로젝트의 `.agents/skills/exam-study-guide/`에 복사합니다. Windows PowerShell 예시 (압축을 푼 상위 폴더에서):

```powershell
New-Item -ItemType Directory -Force "$HOME/.agents/skills" | Out-Null
Copy-Item -Recurse -Force ./exam-study-guide "$HOME/.agents/skills/"
```

새 에이전트 세션에서 `$exam-study-guide`를 명시해 실행하거나, 시험 대비 PDF 참고서 제작을 요청합니다. 다른 Agent Skills 호환 환경에서는 해당 환경의 스킬 설치 경로를 사용합니다. 스킬을 설치한다고 PDF 렌더러 의존성이 자동 설치되는 것은 아닙니다.

### 사용 프롬프트 예시

> $exam-study-guide 첨부한 유인물과 녹음 전사본을 비교해 하나의 시험 대비 참고서 PDF를 만들어 줘. 원본 순서보다 개념 관계를 중심으로 구성하고, 본문 핵심어를 강조해. 교수님 설명을 누락하지 말고 출처와 불명확한 부분을 표시해. 먼저 원고를 점검한 뒤 렌더링해서 페이지 전체를 검사해.

## PDF 렌더링

Python 3.10+ 환경에서 다음을 실행합니다. WeasyPrint의 시스템 라이브러리(Pango 등)가 필요할 수 있으며, Windows 설치는 [공식 안내](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html)를 참고하세요. NanumGothic 또는 Noto Sans CJK KR을 별도로 설치하면 한글 디자인이 안정적으로 재현됩니다. 글꼴 파일은 포함하지 않습니다.

```bash
python -m pip install -r requirements.txt
python scripts/render.py examples/sample.html sample.pdf
python scripts/check_pdf.py sample.pdf
```

실제 제작 시 `examples/sample.html`을 복사해 원고를 작성합니다. 기본 스타일은 렌더러가 자동으로 불러옵니다. 긴 표, 다중 페이지 원고, 다양한 글꼴·플랫폼에 대해서는 실제 렌더 결과를 반드시 검수하세요. 검수 스크립트는 시각적 품질이나 사실 정확성을 보증하지 않습니다.

## GitHub에 저장

GitHub CLI가 설치되고 인증된 환경에서 새 비공개 저장소를 만들 수 있습니다. 아래는 새 저장소 전용 예시로, 동일 이름의 저장소가 존재하면 중단하고 경로를 확인하세요. 공개 저장소로 바꾸기 전에는 라이선스와 공개 범위를 직접 결정하세요.

```bash
cd exam-study-guide
git init -b main
git add .
git commit -m "Add exam study guide skill v1.0.0"
gh auth login
gh repo create exam-study-guide --private --source=. --remote=origin --push
```

실제 강의자료와 학생 개인 정보는 패키지에 넣지 않았습니다. 이 저장소에 해당 자료를 추가하지 마세요.

## 버전과 검증

v1.0.0 — 3장 구조, 흐름 중심 편집, 키워드 강조, 주제별 컬러, 자동 목차 및 북마크, PDF 렌더링과 기초 프리플라이트. 7페이지 가상 교재로 렌더링 및 기본 점검을 수행했습니다. 실제 장문 교재와 모든 에이전트 플랫폼에 대한 종단 간 검증은 수행하지 않았습니다.

표준 구조 참고: [OpenAI Skills](https://developers.openai.com/plugins/build/skills), [Codex skill examples](https://developers.openai.com/blog/eval-skills).
