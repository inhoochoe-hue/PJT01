import requests
import os
from dotenv import load_dotenv
import csv

url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"

topics = [
    "machine learning diabetes",
    "deep learning radiology",
    "Alzheimer biomarker",
    "COVID-19 vaccine",
    "cancer immunotherapy"
]

# .env에서 NCBI_API_KEY 불러오기
load_dotenv()
api_key = os.getenv("NCBI_API_KEY")

# output 폴더 생성
os.makedirs("outputs", exist_ok=True)

results = []

for topic in topics:
    params = {
        "db": "pubmed",
        "term": topic,
        "retmode": "json",
        "retmax": 0
    }

    if api_key:
        params["api_key"] = api_key

    response = requests.get(url, params=params)
    data = response.json()

    count = int(data["esearchresult"]["count"])

    results.append({
        "topic": topic,
        "count": count
    })

# CSV 저장
csv_path = "outputs/topic_counts.csv"

with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=["topic", "count"])
    writer.writeheader()
    writer.writerows(results)

# 가장 많은 / 적은 주제어 찾기
max_topic = max(results, key=lambda x: x["count"])
min_topic = min(results, key=lambda x: x["count"])

print(f"CSV 저장 완료: {csv_path}")

print("\n검색 결과가 가장 많은 주제어")
print(f"{max_topic['topic']} : {max_topic['count']}개")

print("\n검색 결과가 가장 적은 주제어")
print(f"{min_topic['topic']} : {min_topic['count']}개")

#프로젝트 문제2 제출