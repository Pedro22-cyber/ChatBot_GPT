import streamlit as st
from openai import OpenAI

model_ai = OpenAI(api_key='Coloque a key da API OpenAI')

st.write('# Chatbot com IA')

if not 'list_menssage' in st.session_state:
    st.session_state['list_menssage'] = []

text_user = st.chat_input('Digite sua mensagem')

for menssage in st.session_state['list_menssage']:
    role = menssage['role']
    content = menssage['content']

    st.chat_message(role).write(content)

if text_user:
    st.chat_message('user').write(text_user)
    menssage_user = {'role':'user','content':text_user}
    st.session_state['list_menssage'].append(menssage_user)

    response_ai = model_ai.chat.completions.create(messages=st.session_state['list_menssage'],model='gpt-4o')
    text_reponse_ai = response_ai.choices[0].message.content


    st.chat_message('assistant').write(text_reponse_ai)
    menssage_ai = {'role':'assistant','content':text_reponse_ai}
    st.session_state['list_menssage'].append(menssage_ai)

