import subprocess
import sys
import os

def run_python_file(file_path):
    # Check if file exists
    if not os.path.isfile(file_path):
        print(f"❌ File not found: {file_path}")
        return
    
    # Run the Python file
    try:
        result = subprocess.run(
            [sys.executable, file_path],  # run with the current Python interpreter
            capture_output=True,
            text=True
        )
        
        print("📜 --- Output ---")
        print(result.stdout)
        
        if result.stderr:
            print("⚠️ --- Errors ---")
            print(result.stderr)
    
    except Exception as e:
        print(f"⚡ Error: {e}")

if __name__ == "__main__":
    file_to_run = input("Enter the path of the .py file you want to run: ").strip()
    run_python_file(file_to_run)
