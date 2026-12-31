# from datetime import datetime
# from zoneinfo import ZoneInfo
# import streamlit as st
# import requests

# kst = ZoneInfo("Asia/Seoul")

# now_kst = datetime.now(kst)

# tm_value = now_kst.strftime('%Y%m%d%H%M')

# # url = f"https://apihub.kma.go.kr/api/typ01/url/kma_sfctm2.php?tm=tm_value&stn=0&help=1&authKey=WHPm-aVWQvmz5vmlVgL54Q"
# # response = requests.get(url)

# if "message" not in st.session_state:
#   st.session_state.message = []

# clean_lines = []

# for message in st.session_state.message:
#   with st.chat_message(message["role"]):
#     st.markdown(message["content"])

# def get_hub_weather(stn_key):
#   url = f"https://apihub.kma.go.kr/api/typ01/url/kma_sfctm2.php?tm={tm_value}&stn={prompt}&help={1}&authKey={WHPm-aVWQvmz5vmlVgL54Q}"
#   response = requests.get(url)
#   #st.write(response.json())
#   all_lines = response.text.split('\n')
#   for line in all_lines:
#     if line != "" and not line.startswith('#'):
#       clean_lines.append(line)
#   data_line = clean_lines[-1]
#   rah = data_line.split()
#   current_temp = (rah[11])
#   ws = rah[3]
#   hm = rah[13]
# clone_lines = []
# sample_data = [0.3, 10.0, 1.6, 56.0, 6.9, -9.0, -9.0, -9.0, -9.0]
# for clone_lines in sample_data:
#   if clone_lines == 1.6 :
#     st.write("샘플실험:", clone_lines)



# # data_line = clean_lines[-1]

# # st.write(type(data_line))
  
# stn_key = {"서울":"108","부산":"159","대구": "143", "광주": "156","대전": "133","제주": "184","강릉": "105", "전주": "146", "춘천": "101"}

# sample_text = "Hello, python world"

# st.write(sample_text[13:])

# # st.write(data_line[40:46])

# # rah = data_line.split()
# # st.write(rah)
# # st.write(rah[0])

# # current_temp = (rah[11])
# # st.write(current_temp)



# # for rah in onlys:
# #   if rah 



# # st.write("현재 시간:", now_kst)
# # st.write("현재 온도:", current_temp, "C")
# # st.write("변환된 현재 시간:", tm_value)
# # # st.write(response.text)



# # for 
# # st.write("현재 온도: ")

# if prompt := st.chat_input("도시 이름을 입력하세요"):
#   with st.chat_message("user"):
#     st.markdown(prompt)
#   st.session_state.message.append({"role":"user", "content":prompt})
#   with st.chat_message("assistant"):
#     Eng_city = stn_key.get(prompt, prompt)
#   #st.write(city)
#     weather_data = get_hub_weather(Eng_city)
#     # st.write(weather_data)
#     # if weather_data.get("cod") == 200:  
#    #Eng_city = city_map.get(prompt, prompt)
#       # st.write(city)
#       weather_data = get_hub_weather(Eng_city)
#       # st.write(weather_data)
#       st.write(f"{prompt}의 날씨를 알려준다")
#       st.write(f"날씨는 : ")
#       st.write(f"온도는 : C")
#       st.write(f"최저온도는 : C")
#       st.write(f"최고온도는 :  C")
#       reply = f"{prompt}의 현재 날씨는 \n\n 기온:{round(weather_data['main']['temp'])} 이고 \n 상태는 weather_dict[{weather_data['weather'][0]['main']}]"
#       st.markdown(reply)
#       st.session_state.message.append({"role":"assistant", "content":reply})
#     else:
#      reply = "못찾음 ㅅㄱ."
#      st.markdown(reply)
#      st.session_state.message.append({"role":"assistant", "content":reply})
from datetime import datetime
from zoneinfo import ZoneInfo
import streamlit as st
import requests

# 페이지 설정 및 제목
st.title("기상청 우리동네 날씨")

# 기상청 지점번호 매핑 딕셔너리 (도시 이름 -> 기상청 지점 번호 stn)
station_map = {
    "서울": "108",
    "부산": "159",
    "인천": "112",
    "대구": "143",
    "광주": "156",
    "대전": "133",
    "제주": "184",
    "강릉": "105",
    "전주": "146",
    "춘천": "101"
}

station_list = [
    "서울",
    "부산",
    "인천",
    "대구",
    "광주",
    "대전",
    "제주",
    "강릉",
    "전주",
    "춘천"
  ]

# 세션 상태 초기화 (챗봇의 단기 기억 수첩)
if "messages" not in st.session_state:
    st.session_state.messages = []

# 기존 대화 기록 화면에 출력하기
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 기상청 데이터를 가져와서 파싱하는 함수
def get_kma_weather(stn_id):
    # 한국 시간 기준 현재 시간의 '정시' 구하기
    kst = ZoneInfo("Asia/Seoul")
    now_kst = datetime.now(kst).replace(minute=0, second=0, microsecond=0)
    tm_value = now_kst.strftime('%Y%m%d%H%M')
    
    # 인증키 및 URL 설정
    auth_key = "WHPm-aVWQvmz5vmlVgL54Q"
    url = f"https://apihub.kma.go.kr/api/typ01/url/kma_sfctm2.php?tm={tm_value}&stn={stn_id}&help=1&authKey={auth_key}"
    
    response = requests.get(url)
    # st.write("API:", url)
    # st.write("서버응답:", response.text)
    
    try:
        # 데이터 파싱 - 전체 텍스트를 줄바꿈('\n') 기준으로 쪼개서 리스트로 만들기
        lines = response.text.split('\n')
        
        # 날씨 정보가 있는 줄만 추출할 리스트
        clean_lines = []
        for line in lines:
            # 줄이 비어있지 않고, '#'으로 시작하지 않는다면?
            if line != "" and not line.startswith('#'):
                clean_lines.append(line)  # 깨끗한 상자에 담기!
        
        # 깨끗한 줄들 중에서 가장 마지막 줄 선택하기
        data_line = clean_lines[-1]
        
        # 공백 기준으로 데이터 분리 (리스트화)
        values = data_line.split()
        
        # 명세서 기준 인덱스 매칭
        # TA(기온): 9번, WS(풍속): 3번, HM(습도): 12번 또는 13번 등 (데이터 포맷에 맞춤)
        # 안전하게 가져오기 위해 값이 있는지 확인
        ta = values[11]   # 기온
        ws = values[3]   # 풍속
        hm = values[13]  # 습도 (데이터 형식에 따라 12 또는 13)
        
        return {"temp": ta, "wind": ws, "humidity": hm, "success": True}
        
    except Exception as e:
        return {"success": False, "error": str(e)}

if prompt := st.chat_input("도시 이름을 입력하세요. 제가 알려드리죠"):
  with st.chat_message("user"):
    st.markdown(prompt)
  st.session_state.messages.append({"role":"user", "content" : prompt})
  with st.chat_message("assistant"):
    if station_list in prompt:
      stn_id = station_map.get(prompt)
      for key,kay in station_map:
        if key in prompt:  
          stn_id = kay
          break
        result = get_kma_weather(stn_id)
        if result["success"]:
          reply = f"이게 [{prompt}] 날씨임 \n\n" \
                  f"현재 [{prompt}] 기온은 {result['temp']}C 이고 \n\n" \
                  f"현재 [{prompt}] 풍속은 초속 {result['wind']} 이며 \n\n" \
                  f"상대습도는 {result['humidity']}% 이다 "
        else:
          reply = "못불러왔떠염"
      else:
        reply = "그딴 지역이 없어염"

      st.markdown(reply)
      st.session_state.messages.append({"role":"assistant", "content" : prompt})
