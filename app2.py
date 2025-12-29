import streamlit as st
import numpy as np
import pandas as pd
import time
from datetime import datetime

# 1. 페이지 설정 및 디자인
st.set_page_config(page_title="Safe-Link | 보호자 전용", page_icon="🛡️", layout="wide")

# CSS를 활용한 앱 스타일링 (모바일 느낌 극대화)
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 20px; background-color: #4A90E2; color: white; }
    .status-card { padding: 20px; border-radius: 15px; background-color: white; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
    </style>
    """, unsafe_allow_html=True)

# 2. 사이드바 - 네비게이션 및 환자 프로필
with st.sidebar:
    st.image("https://i.ibb.co/L6vV9S8/persona-image.jpg", caption="관리 대상: 박종수 님 (78세)") # 박종수 님 이미지 연결
    st.title("🛡️ Safe-Link 메뉴")
    menu = st.radio("이동할 페이지", ["환자 정보 상세", "실시간 모니터링", "알람 이력 및 설정"])
    
    st.divider()
    st.info(f"**현재 연결 상태:** ✅ 정상\n**태그 배터리:** 🔋 92%")

# 3. 페이지별 기능 구현
if menu == "환자 정보 상세":
    st.header("👤 관리 대상자 프로필")
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.image("https://i.ibb.co/L6vV9S8/persona-image.jpg", width=250)
    
    with col2:
        st.subheader("박종수 (78세 / 남성)")
        st.write("**주소:** 대전광역시 서구 관저동")
        st.write("**전직:** 택시기사 (장기 근무)")
        st.write("**현재 상태:** 건강 이상으로 정밀 검사 차 입원 중")
        st.warning("**주의사항:** 호출벨 사용을 꺼려하시며 혼자 움직이려는 경향이 강함")

    st.divider()
    st.subheader("💡 케어 팁 (페르소나 분석)")
    st.write("✅ **좋아하시는 것:** 라디오 청취, 등산 이야기")
    st.write("❌ **싫어하시는 것:** 반복적인 잔소리, 지시적인 말투")

elif menu == "실시간 모니터링":
    st.header("📡 실시간 위치 인식 시스템")
    
    # 상단 요약 카드
    col_dist, col_status = st.columns(2)
    with col_dist:
        dist_placeholder = st.empty()
    with col_status:
        status_placeholder = st.empty()

    # 가변적 거리 설정 (The Logic)
    st.divider()
    safe_dist = st.slider("⚠️ 알람 임계치 설정 (Safety Zone)", 1.0, 5.0, 2.5, help="설정한 거리 이상 멀어지면 즉각 알람이 울립니다.")
    
    # 시뮬레이션 그래프 및 작동 원리
    chart_data = pd.DataFrame(columns=["실제 거리", "필터링된 거리(측정값)"])
    chart_placeholder = st.empty()

    if st.button("모니터링 시작"):
        for i in range(100):
            # 환자가 서서히 멀어지는 시나리오 시뮬레이션
            real_dist = 1.0 + (i * 0.05) if i < 60 else 4.0 + np.random.normal(0, 0.1)
            # BLE 신호 노이즈 및 칼만 필터 효과 모사
            noise = np.random.normal(0, 0.3)
            measured_dist = real_dist + noise
            
            new_data = pd.DataFrame({"실제 거리": [real_dist], "필터링된 거리(측정값)": [measured_dist]})
            chart_data = pd.concat([chart_data, new_data], ignore_index=True)
            
            # 실시간 업데이트
            dist_placeholder.metric("현재 환자와의 거리", f"{measured_dist:.1f} m")
            
            if measured_dist > safe_dist:
                status_placeholder.error("🚨 위험: 환자 이탈 감지!")
                st.toast(f"박종수 님이 {safe_dist}m 범위를 벗어났습니다!", icon="⚠️")
            else:
                status_placeholder.success("✅ 상태: 안전 구역 내 위치")
                
            chart_placeholder.line_chart(chart_data)
            time.sleep(0.1)

elif menu == "알람 이력 및 설정":
    st.header("⚙️ 시스템 및 보안 설정")
    
    st.subheader("🔐 보안 식별 정보")
    st.write(f"**연결된 태그 ID (MAC):** `BE:AC:ON:12:34:56` (고유 식별 완료)")
    st.write("**암호화 방식:** AES-128 암호화 페어링 (최선 목표 적용)")
    
    st.divider()
    st.subheader("🔔 추가 기능 (사용자 제안)")
    st.checkbox("야간 집중 모드 (알람 소리 200% 증폭)", value=True)
    st.checkbox("병원 간호팀 자동 알람 공유", value=False)
    st.checkbox("환자 움직임 로그 자동 저장", value=True)
    
    st.divider()
    st.subheader("📋 최근 알람 발생 기록")
    st.write(f"- {datetime.now().strftime('%Y-%m-%d')} 14:20 : 3.2m 이탈 감지 (보호자 대응 완료)")