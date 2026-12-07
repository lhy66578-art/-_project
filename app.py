# =============================================================
#  [메인 페이지]  담당: 팀장
#  실행 방법:  streamlit run app.py
#
#  팀장은 아래 "✏️ 여기만 바꾸세요" 부분의 글자만 바꾸면 됩니다.
#  팀원 페이지를 합칠 때는 4) 페이지 목록에 한 줄씩 추가하세요.
#  코드는 고치지 않아도 됩니다.
# =============================================================
from pathlib import Path

import streamlit as st

# ✏️ 여기만 바꾸세요 ------------------------------------------

# 1) 앱 이름과 한 줄 소개
PROJECT_TITLE = "부산의 착한가격업소"
ONE_LINE = "부산광역시에서 착한가격업소로 선정된 가게들을 소개하는 앱입니다."

# 2) 목표 한 문장 (누가 / 무엇을 하려고 / 이 앱을 쓰나요?)
GOAL = "부산을 찾은 관광객들이 / 합리적인 소비를 하려고 / 이 앱을 씁니다."

# 3) 팀원 소개: (역할, 이름, 학과, 담당 페이지)
TEAM = [
    ("팀장", "이윤서", "국어교육과", "메인 페이지"),
    ("팀원", "이하연", "불어불문학과", "🏪 부산 착한가격업소 종류별 현황"),
    ("팀원", "고나영", "불어불문학과", "🍽️ 부산 착한가격업소 대표메뉴 및 가격 비교"),
    ("팀원", "나수빈", "미디어커뮤니케이션학과", "🗺️ 부산시 착한가격업소 주차 가능 여부 지도"),
]

# 4) 페이지 목록: (파일 경로, 아이콘, 메뉴에 보일 이름, 이 페이지에서 할 수 있는 것)
#    팀원 페이지를 pages 폴더에 넣고 여기에 한 줄씩 추가하세요.
#    여기 적은 순서대로 왼쪽 메뉴에 나옵니다.
PAGES = [
    ("pages/1_good_price.py", "🏪", "부산 착한가격업소 종류별 현황", "착한가격업소의 종류를 선택하여 조회할 수 있습니다."),
    ("pages/1_good_price_menu.py", "🍽️", "부산 착한가격업소 대표메뉴 및 가격 비교", "원하는 착한가격업소의 가격을 비교할 수 있습니다."),
    ("pages/kind.py", "🗺️", "부산시 착한가격업소 주차 가능 여부 지도", "착한가격업소의 주차 가능 여부를 지도에서 보여줍니다."),
]

# 5) 데이터 출처 (데이터 이름과 어디서 받았는지)
DATA_SOURCES = [
    "부산 착한가격업소 조회.csv", "busan_good_price.csv", "부산_착한가격업소_좌표완성.csv",
    "부산광역시_착한가격업소 · Big-데이터웨이브 - 공공데이터 (2026년 12월 내려받음)",
]

# ------------------------------------------------------------


def show_header():
    st.title(PROJECT_TITLE)
    st.write(ONE_LINE)
    st.info(f"🎯 **목표**  \n{GOAL}")


def show_team():
    st.subheader("👥 팀원 소개")
    rows = [
        {"역할": role, "이름": name, "학과": major, "담당": page}
        for role, name, major, page in TEAM
    ]
    st.dataframe(rows, hide_index=True)


def show_pages():
    st.subheader("🗂️ 페이지 안내")
    st.caption("왼쪽 메뉴에서 페이지를 고르세요.")
    for _, icon, name, desc in PAGES:
        st.markdown(f"- {icon} **{name}**: {desc}")


def show_sources():
    st.subheader("📚 데이터 출처")
    for src in DATA_SOURCES:
        st.markdown(f"- {src}")


def home():
    show_header()
    show_team()
    show_pages()
    show_sources()


# ---------------- 여기부터는 바꾸지 마세요 ----------------
# 왼쪽 메뉴를 만들고, 고른 페이지를 보여 줍니다.
def main():
    st.set_page_config(page_title=PROJECT_TITLE, page_icon="🏠", layout="wide")
    here = Path(__file__).resolve().parent
    menu = [st.Page(home, title="메인", icon="🏠", default=True)]
    for path, icon, name, _ in PAGES:
        if (here / path).exists():
            menu.append(st.Page(path, title=name, icon=icon))
        else:
            st.sidebar.warning(f"파일이 없어요: {path}")
    st.navigation(menu).run()


main()
