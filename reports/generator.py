# reports/generator.py
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def generate_audit_report(edit_program, before_metrics, after_metrics):
    """Generates a PDF audit report."""
    filename = "audit_report.pdf"
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter

    c.drawString(50, height - 50, "AI Refactor Agent - Audit Report")
    c.drawString(50, height - 70, f"Suggestion: {edit_program}")
    
    c.drawString(50, height - 100, "Metrics Before Refactoring:")
    c.drawString(50, height - 120, f"Complexity: {before_metrics['complexity']}")
    c.drawString(50, height - 140, f"Lint Errors: {before_metrics['lint_errors']}")

    c.drawString(50, height - 170, "Metrics After Refactoring:")
    c.drawString(50, height - 190, f"Complexity: {after_metrics['complexity']}")
    c.drawString(50, height - 210, f"Lint Errors: {after_metrics['lint_errors']}")

    c.drawString(50, height - 250, "Rollback Instructions:")
    c.drawString(50, height - 270, "1. Ensure your code is under Git version control.")
    c.drawString(50, height - 290, "2. Run 'git revert <commit-hash>' to undo the changes.")
    
    c.save()
    print(f"PDF report saved to {filename}")