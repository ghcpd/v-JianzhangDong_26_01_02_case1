import os
import platform
import subprocess
import datetime

def detect_environment():
    system = platform.system()
    if system == "Windows":
        return "windows"
    elif system in ["Linux", "Darwin"]:
        return "unix"
    else:
        return "docker"  # Assume docker if unknown

def run_test():
    env = detect_environment()
    log_file = "logs/test_run.log"
    
    with open(log_file, "a") as log:
        timestamp = datetime.datetime.now().isoformat()
        log.write(f"[{timestamp}] Starting test in {env} environment\n")
        
        if env == "windows":
            script = "run_test.bat"
        elif env == "unix":
            script = "./run_test.sh"
        else:
            # For docker, assume running python directly
            script = "python run.py"
        
        try:
            if env == "docker":
                result = subprocess.run(["python", "run.py"], capture_output=True, text=True)
            else:
                result = subprocess.run([script], shell=True, capture_output=True, text=True)
            
            log.write(result.stdout)
            log.write(result.stderr)
            
            if result.returncode == 0:
                log.write("TEST PASSED\n")
            else:
                log.write("TEST FAILED\n")
                
        except Exception as e:
            log.write(f"Error running test: {e}\nTEST FAILED\n")

if __name__ == "__main__":
    run_test()