# boss_spider.py
import requests
import time
import random
import pandas as pd
from fake_useragent import UserAgent
from urllib.parse import urlencode

ua = UserAgent()

def get_jobs(city, keyword="Python", pages=3):
    jobs = []
    base_url = "https://www.zhipin.com/wapi/zpgeek/search/joblist.json"
    
    for page in range(1, pages + 1):
        params = {
            "query": keyword,
            "city": city,
            "page": page,
            "pageSize": 30
        }
        
        headers = {
            "User-Agent": ua.random,
            "Referer": f"https://www.zhipin.com/job_detail/?query={keyword}&city={city}"
        }
        
        try:
            url = base_url + "?" + urlencode(params)
            resp = requests.get(url, headers=headers, timeout=10)
            data = resp.json()
            
            if data["code"] != 0:
                print(f"⚠️ 请求失败: {data.get('message', '未知错误')}")
                break
                
            for job in data["zpData"]["jobList"]:
                jobs.append({
                    "职位": job["jobName"],
                    "城市": job["cityName"],
                    "薪资": job["salary"],
                    "经验": job["jobExperience"],
                    "学历": job["jobDegree"],
                    "公司": job["brandName"]
                })
            
            print(f"✅ 已爬取 {city} 第 {page} 页，共 {len(jobs)} 条")
            time.sleep(random.uniform(2, 4))  # 礼貌等待
            
        except Exception as e:
            print(f"❌ 错误: {e}")
            break
    
    return jobs

# 示例：爬取北京、上海、深圳的 Python 岗位
cities = {"北京": "101010100", "上海": "101020100", "深圳": "101280600"}
all_jobs = []

for city_name, city_code in cities.items():
    jobs = get_jobs(city_code, keyword="Python", pages=2)  # 每城爬2页
    all_jobs.extend(jobs)

# 保存原始数据
df_raw = pd.DataFrame(all_jobs)
df_raw.to_csv("boss_python_jobs_raw.csv", index=False, encoding="utf-8-sig")
print(f"💾 原始数据已保存，共 {len(df_raw)} 条记录")