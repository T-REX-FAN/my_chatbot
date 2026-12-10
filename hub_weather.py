from datetime import datetime
from zoneinfo import ZoneInfo
import streamlit as st
import requests

kst = ZoneInfo("Asia/Seoul")

now_kst = datetime.now(kst)

tm_value = now_kst.strftime('%Y%m%d%H%M')

# url = f"https://apihub.kma.go.kr/api/typ01/url/kma_sfctm2.php?tm=tm_value&stn=0&help=1&authKey=WHPm-aVWQvmz5vmlVgL54Q"
# response = requests.get(url)

if "message" not in st.session_state:
  st.session_state.message = []

for message in st.session_state.message:
  with st.chat_message(message["role"]):
    st.markdown(message["content"])

def get_hub_weather(stn_key):
  url = f"https://apihub.kma.go.kr/api/typ01/url/kma_sfctm2.php?tm=tm_value&stn=0&help=1&authKey=WHPm-aVWQvmz5vmlVgL54Q"
  response = requests.get(url)
  #st.write(response.json())

# all_lines = response.text.split('\n')

clean_lines = []

clone_lines = []
sample_data = [0.3, 10.0, 1.6, 56.0, 6.9, -9.0, -9.0, -9.0, -9.0]
for clone_lines in sample_data:
  if clone_lines == 1.6 :
    st.write("샘플실험:", clone_lines)

# for line in all_lines:
#   if line != "" and not line.startswith('#'):
#     clean_lines.append(line)


# data_line = clean_lines[-1]

# st.write(type(data_line))
  
stn_key = {"서울":"108","부산":"159","대구": "143", "광주": "156","대전": "133","제주": "184","강릉": "105", "전주": "146", "춘천": "101"}

sample_text = "Hello, python world"

st.write(sample_text[13:])

# st.write(data_line[40:46])

# rah = data_line.split()
# st.write(rah)
# st.write(rah[0])

# current_temp = (rah[11])
# st.write(current_temp)



# for rah in onlys:
#   if rah 



# st.write("현재 시간:", now_kst)
# st.write("현재 온도:", current_temp, "C")
# st.write("변환된 현재 시간:", tm_value)
# # st.write(response.text)


# for 
# st.write("현재 온도: ")

if prompt := st.chat_input("도시 이름을 입력하세요"):
  with st.chat_message("user"):
    st.markdown(prompt)
  st.session_state.message.append({"role":"user", "content":prompt})
  with st.chat_message("assistant"):
    Eng_city = stn_key.get(prompt, prompt)
  #st.write(city)
    weather_data = get_hub_weather(Eng_city)
    # st.write(weather_data)
    if weather_data.get("cod") == 200:
   #Eng_city = city_map.get(prompt, prompt)
      # st.write(city)
      weather_data = get_hub_weather(Eng_city)
      # st.write(weather_data)
      st.write(f"{prompt}의 날씨를 알려준다")
      st.write(f"날씨는 : weather_dict[{weather_data['weather'][0]['main']}]")
      st.write(f"온도는 : {round(weather_data['main']['temp'])} C")
      st.write(f"최저온도는 : {round(weather_data['main']['temp_min'])} C")
      st.write(f"최고온도는 : {round(weather_data['main']['temp_max'])} C")
      reply = f"{prompt}의 현재 날씨는 \n\n 기온:{round(weather_data['main']['temp'])} 이고 \n 상태는 weather_dict[{weather_data['weather'][0]['main']}]"
      st.markdown(reply)
      st.session_state.message.append({"role":"assistant", "content":reply})
    else:
     reply = "못찾음 ㅅㄱ."
     st.markdown(reply)
     st.session_state.message.append({"role":"assistant", "content":reply})
