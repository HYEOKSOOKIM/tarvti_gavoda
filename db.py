import pandas as pd
import sqlite3

# 1. CSV 파일 읽기 (파일명이 다르면 수정해주세요)
csv_file = 'travis_comprehensive_500_final.csv'
df = pd.read_csv(csv_file)

# 2. SQLite DB 연결 (파일이 없으면 새로 생성됩니다)
db_name = 'travis_travel.db'
conn = sqlite3.connect(db_name)

# 3. 데이터 저장
df.to_sql('travel_survey', conn, if_exists='replace', index=False)

# 4. 연결 종료
conn.close()

print(f"🎉 성공! '{db_name}' 파일이 생성되었습니다.")