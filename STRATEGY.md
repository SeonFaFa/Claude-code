# Claude Code 투자 파일 관리 활용 전략

## 1. 핵심 활용 시나리오 3가지

### 시나리오 A: 텔레그램 채널 콘텐츠 정리
```
사용자 → 텔레그램 메시지/스크린샷 복사 → Claude Code에 붙여넣기 → 자동 분류 및 정리
```

**실전 사용법:**
```bash
# Claude Code 실행 후
> "이 텔레그램 메시지를 정리해줘: [메시지 붙여넣기]"
> "이 스크린샷에서 투자 정보 추출해줘" (이미지 경로 제공)
> "오늘 정리한 채널 내용 요약해줘"
```

### 시나리오 B: 투자 파일 일괄 정리
```
사용자 → 파일을 investment-files/inbox/에 넣음 → Claude Code가 분류 → 적절한 디렉토리로 이동
```

**실전 사용법:**
```bash
# 파일들을 inbox에 넣은 후
> "inbox에 있는 파일들 분류해서 정리해줘"
> "이 PDF 리포트 읽고 핵심 요약해줘"
> "최근 넣은 리포트들에서 공통된 투자 테마 찾아줘"
```

### 시나리오 C: 일일 투자 루틴
```
매일 → Claude Code 실행 → 일일 노트 생성 → 채널 요약 → 포트폴리오 점검
```

**실전 사용법:**
```bash
> "오늘 일일 노트 만들어줘"
> "이번 주 텔레그램 채널에서 나온 종목들 정리해줘"
> "지난 한 달 노트에서 반복 등장한 키워드 분석해줘"
```

---

## 2. Claude Code 고급 기능 활용법

### 2-1. MCP 서버 연동 (선택사항)
텔레그램 데이터를 자동으로 가져오려면 MCP 서버를 활용할 수 있습니다.

**~/.claude/settings.json 설정 예시:**
```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@anthropic/mcp-filesystem", "/home/user/Claude-code"]
    }
  }
}
```

### 2-2. Claude Code Hooks 활용
파일 변경 시 자동으로 인덱스를 업데이트하도록 hooks를 설정할 수 있습니다.

**.claude/settings.json (프로젝트 레벨):**
```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "command": "python3 scripts/update-index.py"
      }
    ]
  }
}
```

### 2-3. 슬래시 명령어 활용
자주 쓰는 작업을 커스텀 슬래시 명령어로 등록:

**.claude/commands/daily-note.md:**
```
오늘 날짜로 daily-notes에 일일 노트를 생성해줘.
templates/daily-note.md 템플릿을 사용하고,
최근 텔레그램 채널 정리 내용이 있으면 포함해줘.
```

**.claude/commands/organize-inbox.md:**
```
investment-files/inbox/ 디렉토리의 모든 파일을 확인하고,
각 파일 내용을 분석해서 적절한 카테고리 디렉토리로 이동해줘.
파일명도 네이밍 규칙에 맞게 변경해줘.
```

**.claude/commands/channel-summary.md:**
```
telegram-channels/ 디렉토리에서 이번 주 정리된 내용을 모아서
카테고리별 핵심 요약을 만들어줘.
```

---

## 3. 일일 워크플로우 추천

### 아침 루틴
1. 텔레그램 주요 채널 확인
2. 주요 메시지를 Claude Code에 전달하여 정리
3. `/daily-note` 명령어로 일일 노트 생성

### 파일 정리 (수시)
1. 받은 리포트/자료를 `investment-files/inbox/`에 저장
2. `/organize-inbox` 명령어로 자동 분류
3. 중요한 파일은 Claude Code에 분석 요청

### 주간 리뷰 (주말)
1. `/channel-summary` 명령어로 주간 채널 요약
2. 이번 주 노트에서 패턴/테마 분석 요청
3. 다음 주 관심 종목/섹터 정리

---

## 4. 실전 프롬프트 예시

### 파일 분석
```
"investment-files/inbox/에 새로 넣은 파일들을 봐줘.
각 파일이 어떤 내용인지 요약하고,
reports/ strategies/ data/ analysis/ 중 어디에 넣을지 추천해줘"
```

### 텔레그램 정리
```
"아래 텔레그램 메시지들을 정리해줘. 채널명은 [채널명]이야.
종목명, 매수/매도 의견, 목표가가 있으면 추출하고,
telegram-channels/[카테고리]/에 오늘 날짜로 저장해줘.

[메시지 내용 붙여넣기]"
```

### 크로스 분석
```
"이번 달 telegram-channels/crypto/와 telegram-channels/macro/ 내용을 비교해서
거시경제 이벤트가 암호화폐 시장에 어떤 영향을 줬는지 분석해줘"
```

### 포트폴리오 점검
```
"investment-files/portfolios/current-portfolio.md를 보고,
최근 2주간 텔레그램 채널에서 해당 종목들에 대해 어떤 의견이 나왔는지 정리해줘"
```

---

## 5. 확장 가능성

| 기능 | 방법 | 난이도 |
|------|------|--------|
| 텔레그램 자동 수집 | Telethon + MCP 서버 | 중 |
| 가격 데이터 연동 | WebSearch 도구 활용 | 하 |
| 리포트 PDF 분석 | Claude Code Read 도구 (PDF 지원) | 하 |
| 이미지/차트 분석 | Claude Code Read 도구 (이미지 지원) | 하 |
| 자동 알림 | Claude Code Hooks + 스크립트 | 중 |
| 백테스트 연동 | Python 스크립트 + Bash 도구 | 상 |
