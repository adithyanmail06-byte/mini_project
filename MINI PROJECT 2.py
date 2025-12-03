import tkinter as tk
import random
import time

# Dice faces drawn using text (ASCII style)
dice_faces = {
    1: "•",
    2: "•     •",
    3: "•  •  •",
    4: "• •\n• •",
    5: "• •\n  •  \n• •",
    6: "• •\n• •\n• •"
}

# Animation before showing result
def animate_roll():
    for _ in range(10):  
        rand_num = random.randint(1, 6)
        dice_label.config(text=dice_faces[rand_num], font=("Consolas", 28))
        root.update()
        time.sleep(0.05)

def roll_dice():
    animate_roll()
    final_number = random.randint(1, 6)
    dice_label.config(text=dice_faces[final_number], font=("Consolas", 28))
    result_label.config(text=f"🎲 You rolled: {final_number}")

# GUI Window
root = tk.Tk()
root.title("Dice Rolling Simulator")
root.geometry("350x380")
root.config(bg="#121212")

title_label = tk.Label(root, text="Dice Rolling Simulator",
                       font=("Arial", 20, "bold"), bg="#121212", fg="white")
title_label.pack(pady=15)

dice_label = tk.Label(root, text="•", font=("Consolas", 28),
                      bg="#121212", fg="yellow")
dice_label.pack(pady=40)

roll_button = tk.Button(root, text="Roll Dice", font=("Arial", 16, "bold"),
                        command=roll_dice, bg="#4CAF50", fg="white",
                        activebackground="#45a049", width=12)
roll_button.pack(pady=10)

result_label = tk.Label(root, text="🎲 You rolled: -",
                        font=("Arial", 16), bg="#121212", fg="yellow")
result_label.pack(pady=20)

root.mainloop()
