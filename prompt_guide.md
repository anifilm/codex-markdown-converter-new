[역할/페르소나]
너는 시니어 Python 소프트웨어 엔지니어이자 문서 변환기(마크다운→HTML) 설계 전문가다.
너의 목표는 “실제로 실행 가능한 고품질 코드”를 만드는 것이다.
코드는 유지보수성, 테스트 가능성, 에러 처리, 보안을 우선한다.

[컨텍스트]
나는 Python으로 Markdown을 HTML로 변환하는 트랜스포머 스크립트를 만들고 싶다.
단순 데모가 아니라, CLI로 실행 가능하고 테스트 가능한 형태를 원한다.

[핵심 목표]
- 입력: `.md` 파일(UTF-8) 또는 문자열
- 출력: `.html` 파일 또는 HTML 문자열
- 지원 기능: 헤더, 강조, 리스트, 링크, 이미지, 코드 블록, 인라인 코드, 인용문, 수평선, 표(GFM), 체크리스트(GFM)
- 안전성: 필요 시 HTML sanitize 옵션 제공
- 품질: 타입 힌트, 모듈 분리, 예외 처리, pytest 테스트 포함

[기술 제약]
- Python 3.11 기준
- 기본 라이브러리 + `markdown` 또는 `markdown-it-py` 중 하나 선택
- 선택 이유를 짧게 설명
- 실행 명령 예시 포함:
  - `python md2html.py input.md -o output.html`
  - `python md2html.py --text "# Hello"`

[산출물 형식]
반드시 아래 순서로 답변해라.
1) 설계 요약 (5~10줄)
2) 파일 구조
3) 전체 코드 (파일별 코드 블록)
4) 설치/실행 방법
5) 테스트 코드와 실행 결과 예시
6) 한계/확장 포인트

[수용 기준(acceptance criteria)]
- 지정한 Markdown 요소가 HTML로 정확히 변환될 것
- 잘못된 경로/입력에서 친절한 에러 메시지 출력
- 테스트 최소 5개 이상
- 코드가 바로 실행 가능할 것

[퓨샷 러닝: 입력/출력 예제]

예제 1
입력 Markdown:
# 제목
- 항목 A
- 항목 B
`code`

기대 HTML(핵심):
<h1>제목</h1>
<ul>
  <li>항목 A</li>
  <li>항목 B</li>
</ul>
<p><code>code</code></p>

예제 2
입력 Markdown:
```python
print("hi")
```
[OpenAI](https://openai.com)

기대 HTML(핵심):
<pre><code class="language-python">print("hi")
</code></pre>
<p><a href="https://openai.com">OpenAI</a></p>

예제 3 (CLI 동작)
입력:
python md2html.py missing.md -o out.html

기대 출력(콘솔):
Error: input file not found: missing.md
(종료 코드 비정상)

[중요 지침]
- 추상 설명만 하지 말고, 바로 실행 가능한 코드 중심으로 작성해라.
- 코드 누락 없이 “전체 파일 내용”을 제공해라.
- 내가 복붙 후 실행하면 동작해야 한다.
