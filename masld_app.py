
import tkinter as tk
from tkinter import ttk, messagebox

# ---------------------------------
# MASLD Prediction Demo Application
# ---------------------------------

def predict_risk():
    try:
        age = int(age_entry.get())
        bmi = float(bmi_entry.get())
        waist = float(waist_entry.get())
        alt = float(alt_entry.get())
        ast = float(ast_entry.get())
        ggt = float(ggt_entry.get())
        triglycerides = float(tg_entry.get())
        hdl = float(hdl_entry.get())

        diabetes = diabetes_var.get()
        hypertension = hypertension_var.get()

        if age < 18 or age > 100:
            messagebox.showerror("Error", "Enter age between 18 and 100")
            return

        if bmi <= 0 or waist <= 0:
            messagebox.showerror("Error", "Enter valid BMI and waist")
            return

        # Simple demonstration risk score
        score = 0

        if bmi >= 27:
            score += 15

        if waist >= 90:
            score += 10

        if alt >= 40:
            score += 15

        if ast >= 40:
            score += 10

        if ggt >= 50:
            score += 10

        if triglycerides >= 150:
            score += 15

        if hdl < 40:
            score += 10

        if diabetes == "Yes":
            score += 10

        if hypertension == "Yes":
            score += 5

        probability = min(score, 100)

        if probability >= 60:
            result = "Higher predicted risk"
        elif probability >= 30:
            result = "Moderate predicted risk"
        else:
            result = "Lower predicted risk"

        result_label.config(
            text=result,
            fg="red" if probability >= 60 else "darkgreen"
        )

        probability_label.config(
            text=f"Demo Risk Score: {probability}%"
        )

        progress["value"] = probability

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numbers in all fields."
        )


# ---------------------------------
# Create Application Window
# ---------------------------------

root = tk.Tk()
root.title("MASLD Liver Health Prediction")
root.geometry("650x720")
root.configure(bg="#f0f5f9")

title = tk.Label(
    root,
    text="MASLD LIVER HEALTH DASHBOARD",
    font=("Arial", 18, "bold"),
    bg="#f0f5f9",
    fg="#174a70"
)
title.pack(pady=15)

subtitle = tk.Label(
    root,
    text="Clinical and Biochemical Parameters",
    font=("Arial", 11),
    bg="#f0f5f9"
)
subtitle.pack()

# ---------------------------------
# Patient Input Form
# ---------------------------------

form = tk.Frame(root, bg="white", padx=20, pady=15)
form.pack(pady=15)

def add_input(label, row, default=""):
    tk.Label(
        form,
        text=label,
        bg="white",
        font=("Arial", 10)
    ).grid(row=row, column=0, sticky="w", pady=5)

    entry = tk.Entry(form, width=20)
    entry.grid(row=row, column=1, pady=5)

    if default:
        entry.insert(0, default)

    return entry

age_entry = add_input("Age:", 0, "45")
bmi_entry = add_input("BMI:", 1, "27")
waist_entry = add_input("Waist (cm):", 2, "90")
alt_entry = add_input("ALT (U/L):", 3, "30")
ast_entry = add_input("AST (U/L):", 4, "25")
ggt_entry = add_input("GGT (U/L):", 5, "35")
tg_entry = add_input("Triglycerides:", 6, "150")
hdl_entry = add_input("HDL-C:", 7, "45")

# Diabetes
tk.Label(
    form, text="Type 2 Diabetes:",
    bg="white"
).grid(row=8, column=0, sticky="w", pady=5)

diabetes_var = tk.StringVar(value="No")

ttk.Combobox(
    form,
    textvariable=diabetes_var,
    values=["No", "Yes"],
    state="readonly",
    width=17
).grid(row=8, column=1, pady=5)

# Hypertension
tk.Label(
    form, text="Hypertension:",
    bg="white"
).grid(row=9, column=0, sticky="w", pady=5)

hypertension_var = tk.StringVar(value="No")

ttk.Combobox(
    form,
    textvariable=hypertension_var,
    values=["No", "Yes"],
    state="readonly",
    width=17
).grid(row=9, column=1, pady=5)

# ---------------------------------
# Prediction Button
# ---------------------------------

predict_button = tk.Button(
    root,
    text="PREDICT MASLD RISK",
    command=predict_risk,
    bg="#176b87",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=8
)
predict_button.pack(pady=10)

# ---------------------------------
# Display Result
# ---------------------------------

result_label = tk.Label(
    root,
    text="Enter patient details",
    font=("Arial", 15, "bold"),
    bg="#f0f5f9"
)
result_label.pack(pady=8)

probability_label = tk.Label(
    root,
    text="Demo Risk Score: --",
    font=("Arial", 12),
    bg="#f0f5f9"
)
probability_label.pack()

progress = ttk.Progressbar(
    root,
    length=350,
    maximum=100
)
progress.pack(pady=10)

note = tk.Label(
    root,
    text="Educational demonstration only.\n"
         "This score is not a medical diagnosis.",
    font=("Arial", 9),
    fg="gray",
    bg="#f0f5f9"
)
note.pack(pady=10)

root.mainloop()
