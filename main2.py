import streamlit as st

# session_state에 저장하고 싶은 data를 넣어준다.
# 그러면 streamlit이 rerender될 때도 이 data를 유지할 수 있다.
if "is_admin" not in st.session_state:
    st.session_state["is_admin"] = False

st.header("Hello!")

name = st.text_input("What is your name?")

if name:
    st.write(f"Hello {name}")
    st.session_state["is_admin"] = True

print(st.session_state["is_admin"])

# data가 바뀔 때 마다 모든 코드는 다시 실행(rerunning) 된다. 위->아래 순서로.
# 그렇다면 어떻게 data를 유지할 수 있을까?
# st.session_state 라는 dict-like 객체를 사용해서 메모리를 저장하면 된다.