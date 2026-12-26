# Excel 중심 재구성 기록

기록일: 2026-12-26

- 이유: 교수자 지시. 강의 설명은 Excel 중심으로 하고 학생이 직접 계산. Python은 Excel과 같은 결과를 내는 코드 하나만 제공. 슬라이드에 섞여 있던 Google Drive 링크, 노트북 구간별 링크, 선택용 Excel 링크를 정리
- 구성: 주차마다 `CE273_WNN.xlsx` 하나와 `CE273_WNN.ipynb` 하나(2주는 노트북만, 7·15주는 없음). 설명·시트 이름·출력은 모두 영어
- 교수자 원본 Excel 9개(`provenance/reference-inputs`)의 시트를 바탕으로 하고, 슬라이드 예제에 맞춘 시트를 추가. 원본의 사용하지 않는 외부 통합문서 연결은 제거
- 14주 `Heun`·`Ralston` 시트는 학생이 채우도록 비워 둠. 비교 답안은 `week14/solutions/W14b_ODEs_Ans.xlsx` 유지
- 이전 노트북 12개와 Excel 4개는 `previous-materials/weekNN/CE273_WNN_before_excel_centered.*`로 이동. 이전 자료 출처 안내는 [DATA_SOURCES_before_excel_centered.md](DATA_SOURCES_before_excel_centered.md)

| 확인 항목 | 결과 |
| --- | --- |
| 노트북 13개 | nbformat 검증, 처음부터 끝까지 실행 통과 |
| Excel 12개 | Windows Excel에서 다시 계산, 오류 값·외부 연결 없음 |
| Excel과 Python 비교 | 같은 예제의 결과 값 일치 |
| 학기 분리 | `tools/check_reuse.py` 통과 |
