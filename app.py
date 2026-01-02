import streamlit as st
import random
st.title("ガチャシュミレーター")
st.write("ボタンを押すとガチャを引けます")
# 中身(確率付き)
gacha=[
    ("SSR",5),
    ("SR",15),
    ("R",30),
    ("N",50)
]
# 確率用リスト(中は上記の個数分だけ挿入している)
results=[]
for rarity,weight in gacha:
    results.extend([rarity]*weight)
    
# 履歴保存用(初回のみの初期化)
if "history"not in st.session_state:
    st.session_state.history=[]
    
#ガチャを引くボタンと結果処理
if st.button("ガチャを引く"):
    #ランダムで探して出す
    result =random.choice(results)
    #履歴に追加
    st.session_state.history.append(result)
    
    st.subheader("結果")
    if result =="SSR":
        st.info("SSR")
        st.image("images/figure_ashi_hipparu.png",caption="SSR", width=200)
        
    elif result=="SR":
        st.info("SR")
        st.image("images/figure_dance.png",caption="SR", width=200)
        
    elif result=="R":
        st.info("R")
        st.image("images/figure_happy.png",caption="R", width=200)
        
    elif result=="N":
        st.info("N")
        st.image("images/figure_sleeping.png",caption="N",width=200)
        
# 履歴（中身が空の時はfalse）
if st.session_state.history:
    st.subheader("ガチャ履歴")
    #enumerateは番号＋中身で返す
    for i,r in enumerate(st.session_state.history,1):
        st.write(f"{i}回目:{r}")