import sys
import os
# Get the directory of the current script (main.py)
script_dir = os.path.dirname(os.path.abspath(__file__))

# Add the parent directory (AI_Refactor_Agent) to the Python path
sys.path.append(os.path.join(script_dir, "src"))
# main.py
import streamlit as st
from src.core.parser import parse_code, compute_metrics
from src.inference.validator import validate_suggestion
from src.ui.streamlit_ui import show_main_ui
from reports.generator import generate_audit_report
# You will add your AI model imports here later

def main():
    st.title("🚀 AI Refactor Agent")
    code = st.text_area("Paste your Python code here:", height=400)

    if st.button("Analyze & Refactor"):
        if not code:
            st.warning("Please paste some code to get started!")
            return

        with st.spinner("Analyzing code..."):
            before_metrics = compute_metrics(code)
            
            # Placeholder for AI model interaction
            # In a real project, this is where your AI model would generate suggestions
            # For now, we'll simulate a simple refactoring
            if "if True:" in code:
                edit_program = 'SIMPLIFY_CONDITION("if True:", "if:")'
                after_code = code.replace("if True:", "if:")
                
                # Check if the simulated change is valid
                if validate_suggestion(code, after_code, None): # No tests for now
                    after_metrics = compute_metrics(after_code)
                    st.success("Refactoring suggestion found and validated!")
                    show_main_ui(code, after_code, before_metrics, after_metrics, edit_program, 0.05, 0.25)
                    
                    if st.button("Generate Audit Report"):
                        generate_audit_report(edit_program, before_metrics, after_metrics)
                        st.success("Audit report generated!")
                else:
                    st.error("Validation failed for the suggested change.")
            else:
                st.info("No refactoring suggestions found for this code.")

if __name__ == "__main__":
    main()