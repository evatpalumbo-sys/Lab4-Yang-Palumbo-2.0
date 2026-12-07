# Lab 4: Agent page
# TODO: Rename this file to fit your page. Keep the number at the front.
#
# Your chatbot again, but now the agent can call your own Python functions as tools
# (see "Giving Your Agent Tools" on Canvas).
# It should:
#   - include at least 2 data-processing functions for your API, written by you, with type
#     hints and docstrings (the agent reads these to decide when to use each tool)
#   - include at least 2 extra tools, which you may build with help from AI. Base these tools
#     on the "cool things to do" in your Dream Project Plan (see "Building Tools for Your Plan" on Canvas)
#   - leave a comment on each tool, and any other code, that AI helped you write
#   - give your tools to a Pydantic AI Agent with tools=[...]
#   - use Streamlit's chat elements, remember the conversation, and use try/except
#   - show what the agent did: which tools it called, and a display of their results
#     (see "Displaying What the Agent Does" on Canvas)

import requests
import streamlit as st
from pydantic_ai import Agent

URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"


@st.cache_data(ttl=3600)
def load_data():
    response = requests.get(URL, timeout=25)
    response.raise_for_status()
    return response.json()["vulnerabilities"]


data = load_data()


# ------------------------------
# DATA-PROCESSING FUNCTION #1
# Written by team members
# ------------------------------
def get_vulnerability_by_cve(cve_id: str) -> str:
    """
    Find a vulnerability using a CVE identifier.
    Returns summary information about the vulnerability.
    """
    for record in data:
        if record["cveID"].lower() == cve_id.lower():
            return (
                f"CVE: {record['cveID']}\n"
                f"Vendor: {record['vendorProject']}\n"
                f"Product: {record['product']}\n"
                f"Name: {record['vulnerabilityName']}\n"
                f"Description: {record['shortDescription']}"
            )

    return "No matching CVE found."


# ------------------------------
# DATA-PROCESSING FUNCTION #2
# Written by team members
# ------------------------------
def get_vendor_vulnerabilities(vendor: str) -> str:
    """
    Count vulnerabilities belonging to a vendor.
    """
    matches = []

    for record in data:
        if vendor.lower() in record["vendorProject"].lower():
            matches.append(record["cveID"])

    if not matches:
        return "No vulnerabilities found."

    return f"{vendor} has {len(matches)} known exploited vulnerabilities."
# Your tools go here (You must define your tools before your agent!):

# AI-assisted tool
def top_vendors_tool() -> str:
    """
    Returns the top vendors with the most vulnerabilities.
    """
    counts = {}

    for record in data:
        vendor = record["vendorProject"]
        counts[vendor] = counts.get(vendor, 0) + 1

    top = sorted(
        counts.items(),
        key=lambda item: item[1],
        reverse=True
    )[:10]

    return "\n".join(
        f"{vendor}: {count}"
        for vendor, count in top
    )


# AI-assisted tool
def ransomware_tool() -> str:
    """
    Returns vulnerabilities linked to known ransomware campaigns.
    """
    matches = []

    for record in data:
        if record.get("knownRansomwareCampaignUse") == "Known":
            matches.append(
                f"{record['cveID']} - {record['vendorProject']}"
            )

    return "\n".join(matches[:25])


# Your agent goes here:
import streamlit as st
import os

os.environ["GOOGLE_API_KEY"] = st.secrets["GOOGLE_API_KEY"]

from pydantic_ai import Agent

agent = Agent(
    "google:gemini-2.5-flash",
    tools=[
        get_vulnerability_by_cve,
        get_vendor_vulnerabilities,
        top_vendors_tool,
        ransomware_tool
    ],
    system_prompt="""
    You are CyberBot.
    Use the provided tools whenever users ask about
    CVEs, vendors, ransomware, or vulnerability data.
    """
)
st.title("CyberBot Agent")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask about cybersecurity vulnerabilities...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        result = agent.run_sync(prompt)

        response = result.output

        with st.chat_message("assistant"):
            st.markdown(response)

        st.session_state.messages.append(
            {"role": "assistant", "content": response}
        )

    except Exception as e:
        st.error(f"Error: {e}")