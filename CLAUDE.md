# CLAUDE.md — steelpl/lecture

작업 지침의 원본은 AGENTS.md. 아래 import로 그대로 읽고, 이 파일에는 Claude Code 전용 보충만 둔다. 규칙 변경은 AGENTS.md·TEACHING_POLICY.md에서 하고 여기에 복사하지 않는다.

@AGENTS.md
@TEACHING_POLICY.md

## 저장소 구조

- `CE100`·`CE202`·`CE272`·`CE273`·`CE387`·`CE776` 과목 폴더: `course.json`, `COURSE_PLAN.md`, `practice-plan.json`, `materials-manifest.json`, `weekNN/README.md`, `provenance/`
- `offerings/<학기>/semester.json`: 학기 날짜·요일·영상강의 대체일·평가. 학기 정보는 여기에만 둔다
- `CURRENT_OFFERING.md`: 현재 학기 연결. `tools/semester.py`가 갱신
- `tools/`: 학기 생성(`semester.py`), 슬라이드 공통본 가져오기(`course_master.py`, 강의자료 백업 목록 갱신), 검수된 슬라이드 패치(`slide_patch.py`, `teaching_clarity.py`), README 배너(`readme_banner.py`), 회귀 검사(`check_reuse.py`)
- 슬라이드 PPTX는 저장소에 없다. 작업본은 교수자 로컬 `OneDrive\02.수업\<연도>\<n>학기\…\1.강의슬라이드\`(`<연도>_S<학기>_<과목약칭>_Wk…`), `OneDrive\02.수업\강의자료`는 학수번호 이름(`<코드>_W…`)의 최신 정본 백업이다(TEACHING_POLICY.md `학기 슬라이드와 강의자료 백업`). 클라우드 세션에서는 PPTX를 열거나 렌더링해 검수했다고 보고하지 않는다

## 명령

```bash
python tools/check_reuse.py                                    # 공통본·학기 분리 회귀 검사. 변경 후 항상 실행
python tools/semester.py --config offerings/<학기>/semester.json --activate   # 학기 전환
pip install -r CE387-big-data-analysis/requirements.txt         # CE387 노트북 실행 시에만
```

- `check_reuse.py`는 학습자료 해시 불변과 기존 일정 보존을 확인한다. 실패하면 학습자료가 학기 작업 중 바뀐 것이므로 되돌린다
- 노트북은 JSON 형식을 깨지 않게 셀 단위로 수정하고, 수정 후 `python -c "import nbformat,sys; nbformat.validate(nbformat.read(sys.argv[1],4))" <파일>`로 검증한다

## 하지 말 것

- 공통 노트북·Excel·README에 학기 날짜·요일·연도를 넣지 않는다 (관측자료·출처 연도는 보존)
- 학기 전환을 이유로 슬라이드·노트북·Excel을 일괄 재생성하지 않는다. 내용이 바뀐 파일만 수정
- `provenance/` 의 해시·검수 이력·이전 자료 기록을 지우거나 고쳐 쓰지 않는다. 새 기록은 추가만
- 학생용 README·노트북에 관리용 표기(원본/개편본, S01, 슬라이드 대응 번호, 검수 이력)를 넣지 않는다
- 데이터 파일(`data/*.zip`, `.xlsx`)의 수치를 문체 수정 과정에서 바꾸지 않는다

## 완료 보고

무엇을 바꿨는지, `check_reuse.py` 결과, 실제 PowerPoint 화면 검수가 필요한 항목(클라우드에서 확인 불가)을 구분해 보고한다.
