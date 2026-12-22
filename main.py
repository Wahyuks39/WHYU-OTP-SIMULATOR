import os
import time
from datetime import datetime

C = "\033[96m"
B = "\033[94m"
W = "\033[97m"
R = "\033[0m"

def header():
    os.system("clear")
    print(C + r"""
██╗    ██╗██╗  ██╗██╗   ██╗██╗   ██╗
██║    ██║██║  ██║╚██╗ ██╔╝██║   ██║
██║ █╗ ██║███████║ ╚████╔╝ ██║   ██║
██║███╗██║██╔══██║  ╚██╔╝  ██║   ██║
╚███╔███╔╝██║  ██║   ██║   ╚██████╔╝
""" + R)
    print(C + "       WHYU OTP SIMULATOR V1.0" + R)
    print(B + "━" * 45 + R)

def simulate():
    header()
    target = input("Nomor simulasi : ").strip()
    if not target:
        return

    try:
        total = int(input("Jumlah simulasi: "))
        delay = float(input("Jeda (detik)  : "))
        if not 1 <= total <= 100 or not 0 <= delay <= 5:
            raise ValueError
    except ValueError:
        print("Input tidak valid. Maksimal 100 simulasi.")
        input("ENTER...")
        return

    print("\nMODE: LOCAL SIMULATION")
    print("REAL OTP SENT: 0\n")

    for i in range(1, total + 1):
        print(C + f"[REQUEST #{i:03}] " + W + "PROCESSING..." + R)
        time.sleep(delay)
        print(B + f"[REQUEST #{i:03}] " + W + "SIMULATED" + R)

    print("\n" + C + "SIMULATION COMPLETED" + R)
    print("TOTAL SIMULATION:", total)
    print("REAL OTP SENT: 0")
    print("TARGET: LOCAL DISPLAY ONLY")
    input("\nENTER UNTUK KEMBALI...")

def main():
    while True:
        header()
        print("[01] START SIMULATION")
        print("[02] SYSTEM INFORMATION")
        print("[03] EXIT")
        print(B + "━" * 45 + R)

        choice = input("WHYU >> ")

        if choice == "1":
            simulate()
        elif choice == "2":
            header()
            print("ENGINE    : WHYU OTP SIMULATOR")
            print("VERSION   : 1.0")
            print("NETWORK   : DISABLED")
            print("REAL OTP  : 0")
            input("\nENTER...")
        elif choice == "3":
            break

if __name__ == "__main__":
    main()
