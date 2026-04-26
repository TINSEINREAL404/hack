import core  # 
import os
import sys

# 
C_RED = '\033[91m'
C_CYAN = '\033[96m'
C_GREEN = '\033[92m'

if __name__ == "__main__":
    try:
        # 
        did = core.get_device_id()
        
        #
        if not core.check_time_manipulation():
            os.system('clear')
            print(f"{C_RED}[!] FATAL ERROR: System time manipulation detected!{C_RESET}")
            sys.exit(1)

        authorized = False
        expiry = None
        status = "PENDING"
        LICENSE_FILE = os.path.join(os.path.expanduser("~"), ".turbo_license")
        
        #
        if os.path.exists(LICENSE_FILE):
            with open(LICENSE_FILE, "r") as f:
                saved_key = f.read().strip()
            is_valid, msg, expiry = core.validate_key(did, saved_key)
            if is_valid:
                authorized = True
                status = msg

        #
        core.print_banner(did, expiry, status)
        
        #
        if not authorized:
            print(f"{C_CYAN}[?] INPUT REQUIRED: ENTER ACTIVATION KEY TO START")
            key = input(f"\033[92mroot@turbo:~# \033[0m").strip().upper()
            is_valid, msg, expiry = core.validate_key(did, key)
            if is_valid:
                with open(LICENSE_FILE, "w") as f: f.write(key)
                core.print_banner(did, expiry, msg)
                authorized = True
            else:
                print(f"{C_RED}[X] FATAL ERROR: {msg}")
                sys.exit(1)

        if authorized:
            #
            core.start_process()

    except KeyboardInterrupt:
        print(f"\n{C_RED}[!] PROCESS TERMINATED BY USER.")
    except Exception as e:
        print(f"\n{C_RED}[!] ERROR: {e}")
        
