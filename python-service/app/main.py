import time
from datetime import datetime

def main():
    print("Python Service Python started ...")
    
    while True:
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{current_time}] Service running ...")
        time.sleep(10)

if __name__ == "__main__":
    main()
