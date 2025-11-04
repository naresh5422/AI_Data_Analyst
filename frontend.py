import streamlit as st
from main import get_data_from_database

st.set_page_config(page_title="AI Data Analyst", page_icon="🤖", layout='centered')
st.title("🤖 AI Data Analyst")
st.markdown("Please ask queries about your data in the Natural Language!")

user_query = st.text_area("Enter your query here:", placeholder="max salary of employees", height=30)

if st.button("Get Answer"):
    if user_query.strip() == "":
        st.warning("Please enter a valid query.")
    else:
        with st.spinner("Analysing your query..."):
            ## Logic to get the answer from AI model
            database_response = get_data_from_database(user_query)
            fixed_answer = f"Here analysis for your query:\n\n**{database_response}**"
        st.success("Analysis Complete!")
        st.markdown(fixed_answer)

st.markdown(""" 
            <style>
            textarea {
                    font-size: 16px !important;
            } 
            </style> """, unsafe_allow_html=True)