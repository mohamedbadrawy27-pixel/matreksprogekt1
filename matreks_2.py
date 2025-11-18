import tkinter as tk
from tkinter import messagebox

def gaussian_elimination(matrix, n):
    # Forward elimination
    for i in range(n):
        pivot = matrix[i][i]
        if pivot == 0:
            messagebox.showerror("Error", f"Pivot at row {i+1} is zero!")
            return None
        for j in range(i, n+1):
            matrix[i][j] /= pivot
        for k in range(i+1, n):
            factor = matrix[k][i]
            for j in range(i, n+1):
                matrix[k][j] -= factor * matrix[i][j]
    # Back substitution
    x = [0]*n
    for i in range(n-1, -1, -1):
        x[i] = matrix[i][n] - sum(matrix[i][j]*x[j] for j in range(i+1, n))
    return x

# إنشاء الجدول
def create_entries():
    global entries
    for widget in frame_table.winfo_children():
        widget.destroy()
    entries = []
    try:
        n = int(entry_rows.get())
        m = int(entry_cols.get())
        for i in range(n):
            row_entries = []
            for j in range(m):
                e = tk.Entry(frame_table, width=5)
                e.grid(row=i, column=j, padx=2, pady=2)
                row_entries.append(e)
            entries.append(row_entries)
    except:
        messagebox.showerror("Error", "Enter valid integers for rows and columns")

# حل وعرض النتيجة
def solve():
    try:
        n = int(entry_rows.get())
        m = int(entry_cols.get())
        if m != n+1:
            messagebox.showinfo("Info", "عدد الأعمدة مش = الصفوف+1 → سيتم تجاهل Gaussian Elimination")
            return
        matrix = []
        for i in range(n):
            row = []
            for j in range(m):
                val = float(entries[i][j].get())
                row.append(val)
            matrix.append(row)
        solution = gaussian_elimination(matrix, n)
        if solution:
            result_text.set("Solution: " + ", ".join(f"x{i+1}={v:.2f}" for i,v in enumerate(solution)))
    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI
root = tk.Tk()
root.title("Gaussian Elimination Solver")

tk.Label(root, text="Number of rows:").pack()
entry_rows = tk.Entry(root)
entry_rows.pack()

tk.Label(root, text="Number of columns:").pack()
entry_cols = tk.Entry(root)
entry_cols.pack()

tk.Button(root, text="Create Matrix", command=create_entries).pack(pady=5)

frame_table = tk.Frame(root)
frame_table.pack(pady=10)

tk.Button(root, text="Solve", command=solve).pack(pady=5)

result_text = tk.StringVar()
tk.Label(root, textvariable=result_text, font=("Arial", 12, "bold")).pack(pady=5)

root.mainloop()