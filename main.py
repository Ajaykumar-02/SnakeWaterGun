import streamlit as st
import random

st.set_page_config(
    page_title="Snake Water Gun",
    page_icon="🎮",
    layout="centered"
)

# Score
if "user_score" not in st.session_state:
    st.session_state.user_score = 0

if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0

st.markdown(
    """
    <h1 style='text-align:center;color:#FF4B4B;'>
    🎮 Snake Water Gun Game
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown("### Choose Your Weapon")

col1, col2, col3 = st.columns(3)

choice = None

with col1:
    if st.button("🐍 Snake", use_container_width=True):
        choice = "s"

with col2:
    if st.button("💧 Water", use_container_width=True):
        choice = "w"

with col3:
    if st.button("🔫 Gun", use_container_width=True):
        choice = "g"


def game_win(comp, you):

    if comp == you:
        return None

    elif comp == "s":
        return you == "g"

    elif comp == "w":
        return you == "s"

    elif comp == "g":
        return you == "w"


if choice:

    comp = random.choice(["s", "w", "g"])

    emoji_map = {
        "s": "🐍 Snake",
        "w": "💧 Water",
        "g": "🔫 Gun"
    }

    result = game_win(comp, choice)

    st.markdown("---")

    c1, c2 = st.columns(2)

    with c1:
        st.info(f"👤 You: {emoji_map[choice]}")

    with c2:
        st.warning(f"🤖 Computer: {emoji_map[comp]}")

    if result is None:

        st.info("🤝 Match Tied!")

    elif result:

        st.success("🎉 Congratulations! You Win!")

        st.session_state.user_score += 1

    else:

        st.error("😢 Computer Wins!")

        st.session_state.computer_score += 1


st.markdown("---")

st.subheader("🏆 Score Board")

s1, s2 = st.columns(2)

with s1:
    st.metric(
        "👤 Your Score",
        st.session_state.user_score
    )

with s2:
    st.metric(
        "🤖 Computer Score",
        st.session_state.computer_score
    )

st.markdown("---")

if st.button("🔄 Reset Game", use_container_width=True):

    st.session_state.user_score = 0
    st.session_state.computer_score = 0

    st.rerun()