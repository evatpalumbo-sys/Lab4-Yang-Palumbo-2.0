import os
import streamlit as st
from pydantic_ai import Agent

st.set_page_config(page_title='CyberBot', page_icon='💬', layout='wide')
st.title('CyberBot')
st.caption('Gemini-powered cybersecurity learning assistant')
st.info('Ask about defensive security, networking, vulnerability management or security careers. This assistant cannot access live catalog data.')
if 'cyber_history' not in st.session_state:
    st.session_state.cyber_history = []
if 'cyber_messages' not in st.session_state:
    st.session_state.cyber_messages = []
if st.button('Clear conversation'):
    st.session_state.cyber_history = []
    st.session_state.cyber_messages = []
for message in st.session_state.cyber_messages:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

prompt = st.chat_input('Ask a cybersecurity question')
if prompt:
    st.session_state.cyber_messages.append({'role':'user', 'content':prompt})
    with st.chat_message('user'):
        st.markdown(prompt)
    with st.chat_message('assistant'):
        try:
            os.environ['GOOGLE_API_KEY'] = st.secrets['GOOGLE_API_KEY']
            agent = Agent('google:gemini-3.5-flash-lite', instructions=(
                'You are CyberBot, a friendly cybersecurity tutor. Answer questions about defensive cybersecurity, '
                'networking, privacy, vulnerability management and related careers. Use concise beginner-friendly explanations. '
                'Politely redirect unrelated questions. Remember relevant facts from the conversation. '
                'You have no tools or external data access. Never claim to have checked the CISA catalog or provide '
                'unverified current vulnerability statistics. Direct users to the dashboard for live records. '
                'Do not provide instructions for unauthorized access or harmful attacks; offer defensive guidance instead.'
            ))
            with st.spinner('CyberBot is thinking...'):
                result = agent.run_sync(prompt, message_history=st.session_state.cyber_history)
            answer = result.output
            st.session_state.cyber_history = result.all_messages()
        except Exception as e:
                answer = 'Sorry, something went wrong. Please try again later.'
        st.markdown(answer)
        st.session_state.cyber_messages.append({'role':'assistant', 'content':answer})
