import spacy
from spacy import displacy
import streamlit as st

st.title('Named Entity Recognition')

st.write('Please, Enter Some Text Here...')

text = st.text_area('Input Text....')

nlp = spacy.load('en_core_web_sm')

if text:
    doc = nlp(text)
    html = displacy.render(doc, style='ent')

    st.write(html, unsafe_allow_html=True)
