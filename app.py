import streamlit as st
import csv
import os
from datetime import datetime, date

FILE_NAME = "log.csv"

def load_logs():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return list(csv.reader(f))

def already_input(device_name):
    today = date.today().strftime("%Y-%m-%d")
    for r in load_logs():
        if r[0] == today and r[1] == device_name:
            return True
    return False

def save_log(device_name, status):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(FILE_NAME, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([date.today().strftime("%Y-%m-%d"), device_name, status, now])

st.title("生活見守りアプリ")
device_name = st.text_input("端末名を入力してください（例：自分の名前）")

col1, col2, col3 = st.columns(3)

if col1.button("元気"):
    if not device_name:
        st.error("端末名を入力してください")
    elif already_input(device_name):
        st.warning("今日はこの端末で既に入力済みです")
    else:
        save_log(device_name, "元気")
        st.success(f"{device_name} さんの記録を保存しました")

if col2.button("普通"):
    if not device_name:
        st.error("端末名を入力してください")
    elif already_input(device_name):
        st.warning("今日はこの端末で既に入力済みです")
    else:
        save_log(device_name, "普通")
        st.success(f"{device_name} さんの記録を保存しました")

if col3.button("不調"):
    if not device_name:
        st.error("端末名を入力してください")
    elif already_input(device_name):
        st.warning("今日はこの端末で既に入力済みです")
    else:
        save_log(device_name, "不調")
        # 不調だけ赤色で表示
        st.markdown(f"<span style='color:red; font-weight:bold'>{device_name} さんの不調を記録しました</span>", unsafe_allow_html=True)

# 今日の入力（この端末）
today_status = [r[2] for r in load_logs() if r[0] == date.today().strftime("%Y-%m-%d") and r[1] == device_name]
if today_status:
    if today_status[0] == "不調":
        st.markdown(f"<span style='color:red; font-weight:bold'>今日の入力（この端末）：{today_status[0]}</span>", unsafe_allow_html=True)
    else:
        st.info(f"今日の入力（この端末）：{today_status[0]}")
else:
    st.info("今日の入力（この端末）：未入力")

# 今日の全端末入力状況
st.subheader("今日の入力状況（全端末）")
logs = load_logs()
today = date.today().strftime("%Y-%m-%d")
today_logs = [r for r in logs if r[0] == today]

if today_logs:
    for r in today_logs:
        if r[2] == "不調":
            st.markdown(f"<span style='color:red; font-weight:bold'>{r[1]} : {r[2]} ({r[3]})</span>", unsafe_allow_html=True)
        else:
            st.write(f"{r[1]} : {r[2]} ({r[3]})")
else:
    st.info("まだ誰も入力していません")
