1).env 파일에 NCBI API Key를 저장했다.

problem01) 검색 url 지정 > 검색어 지정 > .env 파일 메모리에 저장 
          > os툴로 .env에서 apikey 호출 > params 로 검색옵션 지정
          > pubmed(논문), 검색어, 파일반환형식, 검색어 갯수, api키
          > 인터넷에서 받은 데이터를 파이썬용으로 변환 > 전체 검색 결과 수 출력 > pmid 5개 출력 > outputs 폴더에 저장 > 
          json 파일로 저장

problem02) 검색 url 지정 >  검색어 저장 > outputs 폴더에 저장 >
           Topic 하나씩 검색 > 요청 옵션 만들기(params) > API 요청
           > json으로 변환 > 리스트에 저장 > csv저장

