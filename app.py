import streamlit as st
import os
from src.utils import process_uploaded_file
from src.nlp_engine import NLPProcessor
from src.llm_engine import LLMEngine

st.set_page_config(page_title="Contract Analysis Bot", layout="wide")

def main():
    st.title("Contract Analysis & Risk Assessment Bot")
    
    # Sidebar for configuration
    st.sidebar.header("Configuration")
    api_key = st.sidebar.text_input("Enter OpenAI/Anthropic API Key", type="password")
    provider = st.sidebar.selectbox("Select LLM Provider", ["OpenAI", "Anthropic", "Mock (Free)"])
    
    if provider == "Mock (Free)":
        st.sidebar.info("Using mock data for demonstration purposes.")
        llm_engine = LLMEngine(provider="mock")
    else:
        if not api_key:
            st.sidebar.warning("Please enter an API key to use real LLM.")
            llm_engine = LLMEngine(provider=provider.lower(), api_key=None) # Will fallback to mock if no key
        else:
            llm_engine = LLMEngine(provider=provider.lower(), api_key=api_key)

    nlp_processor = NLPProcessor()

    # Top-level tabs
    main_tab1, main_tab2 = st.tabs(["Analyze Contract", "Generate Template"])

    with main_tab1:
        st.header("Analyze Existing Contract")
        st.markdown("""
        Upload a legal contract (PDF, DOCX, TXT) to get:
        - Clause-by-clause explanation
        - Risk assessment (High/Medium/Low)
        - Key entities extracted
        - Plain language summary
        """)

        # Main file upload section
        uploaded_file = st.file_uploader("Choose a contract file", type=["pdf", "docx", "txt"])

        if uploaded_file is not None:
            st.info("File uploaded successfully. Processing...")
            
            # Text Extraction
            contract_text = process_uploaded_file(uploaded_file)
            
            if contract_text and not contract_text.startswith("Error"):
                # Display text preview (first 1000 chars)
                with st.expander("Show extracted text"):
                    st.text(contract_text[:2000] + "...")

                # Analysis Button
                if st.button("Analyze Contract"):
                    with st.spinner("Analyzing contract... This may take a moment."):
                        # 1. NLP Processing (Local)
                        entities = nlp_processor.extract_entities(contract_text)
                        clauses = nlp_processor.extract_clauses(contract_text)
                        
                        # 2. LLM Analysis
                        analysis_result = llm_engine.analyze_contract(contract_text)
                        
                        # Display Results
                        st.success("Analysis Complete!")
                        
                        # Tabs for different sections
                        tab1, tab2, tab3 = st.tabs(["Summary & Risks", "Clause Analysis", "Entities"])
                        
                        with tab1:
                            st.subheader("Executive Summary")
                            st.write(analysis_result.get("summary", "No summary available."))
                            
                            st.subheader("Risk Assessment")
                            st.metric("Overall Risk Score", f"{analysis_result.get('risk_score', 0)}/100")
                            
                            risks = analysis_result.get("risks", [])
                            if risks:
                                for risk in risks:
                                    color = "red" if risk['risk_level'] == "High" else "orange" if risk['risk_level'] == "Medium" else "green"
                                    st.markdown(f"**[{risk['risk_level']}] {risk['clause']}**")
                                    st.markdown(f"_{risk['explanation']}_")
                                    st.markdown("---")
                            else:
                                st.write("No major risks detected.")

                        with tab2:
                            st.subheader("Clause Breakdown")
                            st.write(f"Identified {len(clauses)} potential clauses.")
                            for i, clause in enumerate(clauses[:10]): # Show first 10 for brevity in mock
                                st.text_area(f"Clause {i+1}", clause, height=100)
                                
                        with tab3:
                            st.subheader("Detected Entities")
                            if entities:
                                st.write(entities)
                            else:
                                st.write("No entities detected.")
                                
            else:
                st.error(f"Failed to extract text: {contract_text}")

    with main_tab2:
        st.header("Generate Standardized Template")
        st.markdown("Create a customized contract template based on your requirements.")
        
        col1, col2 = st.columns(2)
        with col1:
            template_type = st.selectbox("Contract Type", [
                "Service Agreement",
                "Employment Contract",
                "Non-Disclosure Agreement (NDA)",
                "Lease Agreement",
                "Partnership Deed",
                "Vendor Contract"
            ])
        
        with col2:
            language = st.selectbox("Language", ["English", "Hindi"])

        requirements = st.text_area("Specific Requirements / Terms (Optional)", 
                                  placeholder="e.g., Payment terms: 50% advance, Termination: 30 days notice")
        
        if st.button("Generate Template"):
            with st.spinner("Generating template..."):
                req_text = f"{requirements}. Language: {language}."
                template_content = llm_engine.generate_template(template_type, req_text)
                
                st.subheader(f"Generated {template_type}")
                st.text_area("Template Content", template_content, height=400)
                st.download_button("Download Template", template_content, file_name=f"{template_type.replace(' ', '_')}.txt")

if __name__ == "__main__":
    main()
