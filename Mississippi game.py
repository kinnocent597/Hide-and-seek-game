import os
import time

# Clear the screen
os.system("cls" if os.name == "nt" else "clear")

print("""
╔══════════════════════════════════════╗
║        HIDE & SEEK SIMULATOR         ║
║                                      ║
╚══════════════════════════════════════╝
""")

player = input(" Enter your name: ")

print(f"\nWelcome, {player}! Get ready to play Hide & Seek!")
time.sleep(1)

print("\n You have 5 seconds to hide!")
time.sleep(1)

for i in range(1, 6):
    print(f"{i} Mississippi...")
    time.sleep(1)

print("\n\n READY OR NOT...")
time.sleep(1)

print("""
━━━━━━━━━━━━━━━━━━━━━━━━━━
       HERE I COME!
━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

print(" Thanks for playing!")