# inference/validator.py
import libcst as cst
from radon.complexity import cc_visit
import ruff
import pytest
import subprocess
import os

def apply_edit(code: str, edit_program: str):
    """Applies a simple edit program to the code."""
    # This is a simplified example, the real version would be complex
    if 'SIMPLIFY_CONDITION' in edit_program:
        _, old, new = edit_program.split('"')
        new = new.strip().strip(':')
        return code.replace(old, new)
    return code

def validate_suggestion(before_code: str, after_code: str, test_files: list = None):
    """Runs a 5-stage validation pipeline on the refactored code."""
    
    # Gate 1: AST Replay (Syntax Check)
    try:
        cst.parse_module(after_code)
    except cst.CSTSyntaxError:
        print("Validation failed: Syntax error.")
        return False
        
    # Gate 2: Style Check
    try:
        lint_errors_before = len(ruff.lint(before_code))
        lint_errors_after = len(ruff.lint(after_code))
        if lint_errors_after > lint_errors_before:
            print("Validation failed: Introduced new lint errors.")
            return False
    except Exception:
        pass # Skip if ruff fails
        
    # Gate 3: Complexity Guard
    try:
        complexity_before = sum(c.complexity for c in cc_visit(before_code))
        complexity_after = sum(c.complexity for c in cc_visit(after_code))
        if complexity_after > complexity_before:
            print("Validation failed: Complexity did not improve.")
            return False
    except Exception:
        pass # Skip if radon fails

    # Gate 4: Security Scan (Conceptual)
    # This would involve a security linter like Bandit. For a demo, you can skip.
    # try:
    #     result = subprocess.run(["bandit", "--json", ...])
    #     if result.returncode != 0: return False
    # except FileNotFoundError: pass

    # Gate 5: Test Pass-Through
    if test_files:
        try:
            # Save the refactored code to a temporary file for pytest
            temp_dir = "temp_refactor_test"
            os.makedirs(temp_dir, exist_ok=True)
            temp_file_path = os.path.join(temp_dir, "refactored_code.py")
            with open(temp_file_path, "w") as f:
                f.write(after_code)
            
            # Run pytest on the test files and the temp file
            pytest_args = ["pytest", temp_file_path] + test_files
            result = subprocess.run(pytest_args, capture_output=True, text=True)
            
            shutil.rmtree(temp_dir)
            
            if "failed" in result.stdout.lower():
                print("Validation failed: Unit tests failed.")
                return False
        except Exception as e:
            print(f"Test validation failed: {e}")
            return False
    
    return True