import requests
import json
from dotenv import load_dotenv
import os

url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"

search_term= 'artificial intelligence cancer'

load_dotenv()

key = os.getenv("NCBI_API_KEY")

response = requests.get(
    url, params={
    "db": "pubmed",
    "term": search_term,
    "retmode": "json",
    "retmax": 5,
    "api_key": key
    }
)

data = response.json()

#전체 검색 결과 수
print(f"전체 검색 결과 수: {data['esearchresult']['count']}")

#PMID 5개 출력
print("\nPMID 목록")
for pmid in data['esearchresult']['idlist']:
    print(pmid)

#outputs 폴더 생성
os.makedirs("outputs", exist_ok=True)

#json 파일로 저장
with open("outputs/raw_esearch_ai_cancer.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

#프로젝트 문제1 제출
