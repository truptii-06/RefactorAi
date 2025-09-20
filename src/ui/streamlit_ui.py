# ui/streamlit_ui.py
import streamlit as st
from pathlib import Path
from reportlab.pdfgen import canvas

def show_main_ui(before_code, after_code, before_metrics, after_metrics, edit_program, risk, benefit):
    st.markdown("---")
    st.subheader("💡 AI Refactoring Suggestion")
    st.write(f"**Action:** {edit_program}")
    st.write(f"**Risk Score:** {risk:.2f} (0=low, 1=high)")
    st.write(f"**Benefit Score:** Complexity ↓ {before_metrics['complexity'] - after_metrics['complexity']:.1f}, Lint ↓ {before_metrics['lint_errors'] - after_metrics['lint_errors']:.1f}")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Before")
        st.code(before_code, language="python")
        st.write(f"Complexity: {before_metrics['complexity']}, Lint Errors: {before_metrics['lint_errors']}")

    with col2:
        st.subheader("After")
        st.code(after_code, language="python")
        st.write(f"Complexity: {after_metrics['complexity']}, Lint Errors: {after_metrics['lint_errors']}")

    st.markdown("---")