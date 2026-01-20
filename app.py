import streamlit as st
import random

# ------------------ CONFIG ------------------
WORDS = ["python", "hangman", "coding", "computer", "program"]
MAX_WRONG = 6

# ------------------ SESSION STATE INIT ------------------
if "word" not in st.session_state:
    st.session_state.word = random.choice(WORDS)
    st.session_state.display = ["_"] * len(st.session_state.word)
    st.session_state.guessed = []
    st.session_state.wrong = 0

# ------------------ UI ------------------
st.title("🎮 Hangman Game (Streamlit)")
st.write("Guess the word one letter at a time")

st.markdown("### Word")
st.markdown(" ".join(st.session_state.display))

st.write(f"❌ Incorrect guesses left: {MAX_WRONG - st.session_state.wrong}")

# ------------------ INPUT ------------------
letter = st.text_input("Enter a letter", max_chars=1).lower()

if st.button("Guess"):
    if not letter.isalpha():
        st.warning("Please enter a valid letter")
    elif letter in st.session_state.guessed:
        st.info("Letter already guessed")
    else:
        st.session_state.guessed.append(letter)
        if letter in st.session_state.word:
            for i in range(len(st.session_state.word)):
                if st.session_state.word[i] == letter:
                    st.session_state.display[i] = letter
            st.success("Correct guess!")
        else:
            st.session_state.wrong += 1
            st.error("Wrong guess!")

# ------------------ GAME STATUS ------------------
if "_" not in st.session_state.display:
    st.success(f"🎉 You WON! The word was **{st.session_state.word}**")

elif st.session_state.wrong >= MAX_WRONG:
    st.error(f"💀 Game Over! The word was **{st.session_state.word}**")

# ------------------ RESET ------------------
st.markdown("---")
if st.button("🔄 Restart Game"):
    st.session_state.clear()
    st.rerun()
