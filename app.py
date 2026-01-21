import streamlit as st
import FinanceDataReader as fdr
import pandas as pd
import numpy as np
from prophet import Prophet
import plotly.graph_objects as go
from datetime import datetime, timedelta
import requests
from bs4 import BeautifulSoup

# --- [0. 보안 로직: MP7k9W2n] ---
def check_password():
    if "password_correct" not in st.session_state:
        st.session_state["password_correct"] = False
    if st.session_state["password_correct"]:
        return True

    st.set_page_config(page_title="🔒 High-Security Access", layout="centered")
    st.markdown("<style>.stApp { background-color: #ffffff; } h1 { text-align: center; font-weight: 900; }</style>", unsafe_allow_html=True)
    st.write("# 🏆 [한계 돌파] v21.2 The Eternal version")
    
    password = st.text_input("보안 코드를 입력하세요", type="password")
    if st.button("시스템 잠금 해제"):
        if password == "MP7k9W2n":
            st.session_state["password_correct"] = True
            st.rerun()
        else:
            st.error("보안 코드가 일치하지 않습니다.")
    return False

if not check_password():
    st.stop()

# --- [1. 시스템 설정] ---
st.set_page_config(page_title="v21.2 Global Integrity", layout="wide")
st.markdown("""
    <style>
    .stApp { background-color: #ffffff; color: #000000; font-family: 'Pretendard', sans-serif; }
    h1 { color: #000000; font-weight: 900; border-bottom: 4px solid #000000; padding-bottom: 10px; }
    .stMetric { background-color: #ffffff; border: 2px solid #000000; padding: 15px; box-shadow: 3px 3px 0px rgba(0,0,0,1); }
    .stButton>button { background-color: #000000; color: #ffffff; font-weight: 900; border-radius: 0; }
    </style>
    """, unsafe_allow_html=True)

# --- [2. 사이드바: 글로벌 마켓 설정] ---
with st.sidebar:
    st.markdown("### 🔐 세션 관리")
    if st.button("로그아웃"):
        st.session_state["password_correct"] = False
        st.rerun()
    st.markdown("---")
    st.markdown("### 🌍 글로벌 마켓 설정")
    market_choice = st.radio("분석 시장 선택", ["한국 (KRX)", "미국 (NASDAQ/NYSE)"])
    
    st.markdown("---")
    st.markdown("### 🔄 종목코드 변환기")
    c_input = st.text_input("종목명 입력", key="conv")
    if c_input:
        try:
            if market_choice == "한국 (KRX)":
                df_krx = fdr.StockListing('KRX')
                found = df_krx[df_krx['Name'].str.contains(c_input)]
                if not found.empty:
                    st.success(f"[{found.iloc[0]['Name']}]")
                    st.code(found.iloc[0]['Code'])
        except: st.error("검색 오류")

# --- [3. 강화된 데이터 엔진] ---
@st.cache_data(ttl=600)
def get_global_data(symbol, market):
    try:
        start_date = (datetime.now() - timedelta(days=365*3)).strftime('%Y-%m-%d')
        df = fdr.DataReader(symbol, start_date)
        
        if df.empty: return None, "데이터 없음", None
        
        df_p = df.reset_index()[['Date', 'Close']]
        df_p.columns = ['ds', 'y']
        if df_p['ds'].dt.tz is not None:
            df_p['ds'] = df_p['ds'].dt.tz_localize(None)
            
        unit = "원" if market == "한국 (KRX)" else "달러"
        return df_p, symbol, unit
    except:
        return None, "심볼 오류", None

# --- [4. 메인 분석 엔진] ---
st.title("🏆 [한계 돌파] v21.2: The Masterpiece")
st.write(f"Refined Engine: **Self-Correcting AI Architecture** 가동 중")

col_inp, col_btn = st.columns([3, 1])
with col_inp:
    if market_choice == "한국 (KRX)":
        target_symbol = st.text_input("종목코드 6자리", value="005930")
    else:
        target_symbol = st.text_input("미국 티커 (예: TSLA, NVDA)", value="NVDA").upper()

with col_btn:
    st.write(""); st.write("")
    run_analysis = st.button("Refined 분석 시작")

if run_analysis:
    df, sym, unit = get_global_data(target_symbol, market_choice)
    
    if df is not None:
        with st.spinner(f"[{sym}] 고정밀 엔진 연산 중..."):
            # [성능 강화] 하이퍼파라미터 튜닝: 유연성과 패턴 인식의 최적 밸런스
            m = Prophet(
                changepoint_prior_scale=0.15, # 트렌드 변화 민감도 최적화
                seasonality_prior_scale=10.0, # 계절성 강도 강화
                yearly_seasonality=True,
                weekly_seasonality=True,
                daily_seasonality=True,
                seasonality_mode='multiplicative' # 시장의 복리 효과 반영
            )
            m.fit(df)
            
            future = m.make_future_dataframe(periods=365)
            forecast = m.predict(future)
            
            # [성능 강화] 잔차 기반 보정 (Zero-Error Correction)
            last_real = float(df['y'].iloc[-1])
            last_pred = forecast.iloc[len(df)-1]['yhat']
            correction =