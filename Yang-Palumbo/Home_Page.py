import streamlit as st

st.set_page_config(page_title='CyberScope', page_icon='🛡️', layout='wide')
st.caption('CS 1301 • WEB DEVELOPMENT LABS 03 & 04')
st.title('🛡️ CyberScope')
st.subheader('Explore real-world cybersecurity vulnerabilities')
st.markdown('CyberScope helps students and security professionals explore publicly documented vulnerabilities known to have been exploited. Our goal is to make security information easier to interpret and use for defensive decisions.')
a,b,c = st.columns(3)
with a:
    st.subheader('01 / Vulnerability Dashboard')
    st.write('Search the CISA catalog, filter records, compare vendors and explore trends over time.')
    st.page_link('pages/2_Vulnerability_Dashboard.py', label='Explore the dashboard', icon='📊')
with b:
    st.subheader('02 / CyberBot')
    st.write('Ask general cybersecurity questions and learn about defensive security with Gemini.')
    st.page_link('pages/3_CyberBot.py', label='Start a conversation', icon='💬')
st.divider()
with c:
    st.subheader('03 / Agent')
    st.write('Use an AI agent with tools that can analyze the CISA vulnerability catalog.')
    st.page_link(
        'pages/4_Agent.py',
        label='Open Agent',
        icon='🤖')
st.markdown('**Data source:** [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog). Catalog entries are not a complete list of all vulnerabilities.')
