# 관측자료 읽기와 점검 · 자료 요약과 그래프

**관측자료 점검·요약**

시애틀 일자료의 기간·결측·범위·모순을 점검하고 월·연 요약, 최장 무강수 기간, 그래프 작성

[관측자료 점검·요약 열기·Colab](https://colab.research.google.com/github/steelpl/lecture/blob/main/CE100-engineering-programming/week12/EP_W12.ipynb)

자료

- data/seattle_weather.csv: 미국 시애틀 일기상 관측 2012-01-01~2015-12-31, 1461일. NOAA 공개자료를 정리한 vega-datasets 0.9.0의 seattle-weather. SHA-256 62f0609f787158128aa2bd102967173a4953122dd4f872bf1d502cae1037df0b. 자료 설명에 단위가 없어 강수 mm, 기온 섭씨, 풍속 m/s는 값의 범위로 추정
- data/rainfall_region.csv: 이전 학기 수업용 예시 자료. 무강수일이 없고 연 환산 강수량이 9,000 mm를 넘어 관측값과 맞지 않음. 자료 점검 비교에만 사용

처음에는 위에서 아래로 실행. 각 절의 확인 질문에 따라 값이나 조건 변경. 오류가 나는 셀 일부는 일부러 넣은 예제

[과목 안내](../) · [학기 운영안내](../../CURRENT_OFFERING.md)
