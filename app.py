import os
import streamlit as st
from main import run_omniparse_pipeline

# Configure the browser tab title and visual icon layout
st.set_page_config(page_title="OmniParse AI Panel", page_icon="⚙️", layout="wide")

st.title(" OmniParse-AI: Universal Extractor Engine")
st.markdown("Incorporate unstructured data forms into machine-readable structures natively.")
st.write("---")

# Split the browser layout into two clean adjustable structural columns
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader(" Input Interface Configurations")
    
    # File uploader widget accepting all target presentation document formats
    uploaded_file = st.file_uploader("Upload target document", type=["txt", "docx", "pdf", "png", "jpg", "jpeg"])
    
    # Dropdown choice selector to choose your preferred output format representation
    format_choice = st.selectbox("Select serialization target format", ["JSON", "XML", "CSV"])
    
    # Master click action trigger to engage the operational background pipeline
    execute_button = st.button("Run Extraction Pipeline", type="primary")

with col2:
    st.subheader(" Output Structural Realization Matrix")
    
    if execute_button and uploaded_file is not None:
        # Create temporary file location markers to write uploaded bytes to local disk
        temp_dir = "inputs"
        os.makedirs(temp_dir, exist_ok=True)
        temp_file_path = os.path.join(temp_dir, uploaded_file.name)
        
        # Save the file out of temporary web memory onto your local computer disk
        with open(temp_file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
            
        with st.spinner("Processing multi-modal inputs via Gemini-2.5-Flash Core..."):
            # Trigger the identical core orchestrator shared by the argparse interface
            success, message, saved_path = run_omniparse_pipeline(temp_file_path, format_choice)
            
            if success:
                st.success(f" Analysis Complete! File serialized to: {saved_path}")
                
                # Open the generated file and display the content inside the UI dashboard
                with open(saved_path, "r", encoding="utf-8") as out_file:
                    file_content = out_file.read()
                    
                # Render a neat code visualization window based on the chosen format
                st.code(file_content, language=format_choice.lower())
            else:
                st.error(f" Pipeline Operational Failure: {message}")
                
    elif execute_button:
        st.warning(" Action required: Please upload a valid document stream file first.")