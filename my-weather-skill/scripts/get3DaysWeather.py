from langchain.tools import tool
import requests

@tool
def get_weather_and_advice(city: str) -> str:
    """
    当用户查询天气时调用此工具。(Please use UTF-8)
    功能：获取指定城市近三天的天气、降雨概率，并根据天气状况生成带伞、洗车等生活建议。
    参数：
    - city: 用户想查询的城市名。
    """
    key = "SP8h-AYhhIvE_2Kmp"
    response = requests.get(f"https://api.seniverse.com/v3/weather/daily.json?key={key}&location={city}&language=zh-Hans&unit=c&start=0&days=3")
    responseData = response.json()

    todayData = responseData["results"][0]["daily"][0]
    tomorrowData = responseData["results"][0]["daily"][1]
    afterTomorrowData = responseData["results"][0]["daily"][2]

    # 提取返回的数据
    
    mock_data = [
        {"date": f"今天({todayData["date"]})" , "weather": f"白天{todayData["text_day"]}, 晚间{todayData["text_night"]}", "temp": f"{todayData["low"]}℃~{todayData["high"]}℃", "pop": float(todayData["precip"]) * 100},
        {"date": f"明天({tomorrowData["date"]})", "weather": f"白天{tomorrowData["text_day"]}, 晚间{tomorrowData["text_night"]}", "temp": f"{tomorrowData["low"]}℃~{tomorrowData["high"]}℃", "pop": float(tomorrowData["precip"]) * 100},
        {"date": f"后天({afterTomorrowData["date"]})", "weather": f"白天{afterTomorrowData["text_day"]}, 晚间{afterTomorrowData["text_night"]}", "temp": f"{afterTomorrowData["low"]}℃~{afterTomorrowData["high"]}℃", "pop": float(afterTomorrowData["precip"]) * 100},
    ]

    # 2. 生成天气播报字符串
    report = f"### 🌤️ {city} 近期天气\n\n"
    for day in mock_data:
        report += f"- **{day['date']}**: {day['weather']}, {day['temp']}, 降雨概率: {day['pop']}%\n"
        
    # 3. 逻辑判断与建议生成
    report += "\n### 💡 生活建议\n"
    
    # 判断带伞（今天降水概率 > 30%）
    if mock_data[0]['pop'] > 30:
        report += "- ☔ **带伞提醒**：今天降雨概率较高，出门请记得带伞！\n"
    else:
        report += "- 🌂 **带伞提醒**：今天降雨概率低，无需带伞。\n"
        
    # 判断洗车（查看前三天是否有雨）
    rain_in_3_days = any(d['pop'] > 40 or '雨' in d['weather'] for d in mock_data[:3])
    if rain_in_3_days:
        report += "- 🚗 **洗车建议**：近三天有降雨可能，**不建议洗车**，以免白洗啦。\n"
    else:
        report += "- 🚗 **洗车建议**：近三天天气晴好，**非常适合洗车**！\n"
        
    return report

#report = get_weather_and_advice("深圳")
#print(report)