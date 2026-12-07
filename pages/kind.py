import folium
from streamlit_folium import st_folium  # 아래에서 지도를 화면에 띄울 때 필요할 수 있습니다
import os
import pandas as pd
import streamlit as st

# 1. 현재 kind.py 파일 위치를 기준으로 최상위 폴더(team_project_templet) 경로 찾기
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 2. 최상위 폴더 기준으로 실제 CSV 파일 경로 합치기
# 예: team_project_templet\data\kind.csv 인 경우
file_path = os.path.join(BASE_DIR, "data", "부산_착한가격업소_좌표완성.csv")

@st.cache_data
def load_data():
    return pd.read_csv(file_path)  # __file___path 가 아니라 file_path 여야 함

df = load_data()

# 2. 사이드바 필터
st.sidebar.header("🔍 검색 필터")
gugun_list = ["전체"] + sorted(df["구군"].unique().tolist())
selected_gugun = st.sidebar.selectbox("구·군 선택", gugun_list, index=0)

category_list = ["전체"] + sorted(df["업소구분"].dropna().unique().tolist())
selected_category = st.sidebar.selectbox("업종 선택", category_list)

parking_filter = st.sidebar.radio("주차 여부 필터", ["전체", "주차 가능 (🚘)", "주차 불가 (🚶)"])

# 필터 적용
filtered_df = df.copy()
if selected_gugun != "전체":
    filtered_df = filtered_df[filtered_df["구군"] == selected_gugun]
if selected_category != "전체":
    filtered_df = filtered_df[filtered_df["업소구분"] == selected_category]
if parking_filter == "주차 가능 (🚘)":
    filtered_df = filtered_df[filtered_df["주차여부"] == "Y"]
elif parking_filter == "주차 불가 (🚶)":
    filtered_df = filtered_df[filtered_df["주차여부"] == "N"]

st.sidebar.markdown("---")
st.sidebar.write(f"표시된 업소 수: **{len(filtered_df)}개**")

# 3. 지도 생성 (OpenStreetMap 무료 타일 적용)
if filtered_df.empty:
    st.warning("조건에 해당하는 업소가 없습니다.")
else:
    center_lat = filtered_df["lat"].mean()
    center_lon = filtered_df["lon"].mean()
    zoom_level = 12 if selected_gugun == "전체" else 14

    m = folium.Map(location=[center_lat, center_lon], zoom_start=zoom_level, tiles="OpenStreetMap")

    for _, row in filtered_df.iterrows():
        is_parking = (row["주차여부"] == "Y")
        emoji = "🚘" if is_parking else "🚶"
        border_color = "#2E86C1" if is_parking else "#7F8C8D"
        parking_text = "주차 가능" if is_parking else "주차 불가"

        icon_html = f"""
        <div style="
            display: flex;
            flex-direction: column;
            align-items: center;
            transform: translate(-50%, -50%);
            width: 140px;
            pointer-events: auto;
        ">
            <div style="
                width: 36px;
                height: 36px;
                background-color: white;
                border: 2.5px solid {border_color};
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 19px;
                box-shadow: 0 2px 5px rgba(0,0,0,0.3);
            ">
                {emoji}
            </div>
            <div style="
                margin-top: 3px;
                background-color: rgba(255, 255, 255, 0.92);
                padding: 2px 6px;
                border-radius: 4px;
                font-size: 11px;
                font-weight: 700;
                color: #222;
                white-space: nowrap;
                box-shadow: 0 1px 3px rgba(0,0,0,0.2);
                border: 1px solid #ddd;
            ">
                {row['업소명']}
            </div>
        </div>
        """

        popup_html = f"""
        <div style="font-family: sans-serif; width: 200px;">
            <h4 style="margin: 0 0 5px 0;">{row['업소명']}</h4>
            <p style="margin: 2px 0; font-size: 12px;"><b>업종:</b> {row['업소구분']}</p>
            <p style="margin: 2px 0; font-size: 12px;"><b>주차:</b> {emoji} {parking_text}</p>
            <p style="margin: 2px 0; font-size: 12px;"><b>영업시간:</b> {row['영업시간']}</p>
            <p style="margin: 2px 0; font-size: 12px;"><b>전화:</b> {row['대표전화']}</p>
            <p style="margin: 2px 0; font-size: 11px; color: #555;">{row['지역']}</p>
        </div>
        """

        folium.Marker(
            location=[row["lat"], row["lon"]],
            icon=folium.DivIcon(
                html=icon_html,
                icon_size=(0, 0),
                icon_anchor=(0, 0)
            ),
            popup=folium.Popup(popup_html, max_width=250)
        ).add_to(m)

    st_folium(m, width="100%", height=680, returned_objects=[])