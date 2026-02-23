'''
import pandas as pd
from flashcard import Flashcard

pregunta_1 = Flashcard("Que haces?", "Soy Pau")
pregunta_2 = Flashcard("Comes mango?","desayuna con huevo")
pregunta_3 = Flashcard("Hola?", "Si, hola")
'''

import streamlit as st
from deck import Deck

if 'flashcard_deck' not in st.session_state:
    st.session_state.flashcard_deck = Deck('flashcards.csv')
    st.session_state.is_flipped = False

deck = st.session_state.flashcard_deck

st.title('Flashcard Forge')
card = deck.get_current_card()

if st.session_state.is_flipped:
    st.info(f'**Answer: ** {card.answer}')
else:
    st.warning(f'**Question:* {card.question}')

col1, col2, col3 =st.columns(3)

if col1.button('Shuffle'):
    deck.shuffle()
    st.rerun()

if col2.button("Next"):
    deck.next_card()
    st.session_state.is_flipped = False
    st.rerun()
total=len(deck.cards)
if total>0:
    st.caption(f"Card {deck.current_index + 1} of {total}")