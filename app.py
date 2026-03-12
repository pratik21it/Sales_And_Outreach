import os
os.environ["OTEL_SDK_DISABLED"] = "true"
os.environ["CREWAI_TELEMETRY_OPT_OUT"] = "true"

from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from crewai import Crew, Process
from sales_crew import sales_outreach_crew
# (Import your agents and tasks from the sales_crew.py file here)

st.set_page_config(page_title="AI Sales Agent", layout="wide")

st.title("Hyper-Personalized Sales Outreach")
st.markdown("Generate research-backed emails using a multi-agent team.")

#Sidebar for Configuration
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key", type="password")
    st.info("This demo uses Researcher, Analyst, and Writer agents.")

#Input fields
col1, col2 = st.columns(2)
with col1:
    prospect = st.text_input("Prospect Name", placeholder="e.g. Sarah Chen")
    company = st.text_input("Company Name", placeholder="e.g. TechNova Robotics")
with col2:
    solution = st.text_area("Your Solution", placeholder="AI-driven predictive maintenance")

if st.button("Generate Outreach"):
    if not api_key:
        st.error("Please provide an API key!")
    else:
        with st.status("Agents are working...", expanded=True) as status:
            inputs = {
                'prospect_name': prospect,
                'company': company,
                'our_solution': solution
            }
            #Executing the crew
            st.write("Researcher is scanning news...")
            result = sales_outreach_crew.kickoff(inputs=inputs)

            status.update(label="Outreach Generated!", state="complete", expanded=True)

            #Display the Final Result
            st.subheader("Final Draft")
            st.success("The team has finished the draft.")
            st.markdown(f"```markdown\n{result}\n")

            st.button("Send to HubSpot / CRM (Mock)")