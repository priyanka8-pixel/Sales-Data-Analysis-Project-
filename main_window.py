import mysql.connector
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",
        database="salessqlpythondb"
    )

def add_sale_gui():
    product = product_entry.get()
    price = price_entry.get()
    if product == "" or price ==  "":
        messagebox.showerror("Error", "All fields required")
        return
        
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO sales(product, price) values (%s, %s)", (product, price))
    conn.commit()
    conn.close()
    messagebox.showinfo("Success", "Sale Added Successfully!")

def view_sales_gui():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM sales")
    data = cur.fetchall()
    conn.close()
    if not data:
        messagebox.showinfo("Sales", "No sales found")
        return
    result = ""
    for row in data:
        result += f"ID: {row[0]}| Product: {row[1]} | {row[2]}\n"
    messagebox.showinfo("Sales Records", result)

def delete_sales_gui():
    sale_id = sale_id_entry.get()
    if sale_id == "":
        messagebox.showerror("Error", "Enter Sale ID")
        return
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM sales where id = %s", (sale_id,))
    conn.commit()
    if cur.rowcount > 0:
        messagebox.showinfo("Success", "Sale deleted!")
    else:
         messagebox.showwarning("Warning", "ID not found")
    conn.close()

def plot_sales_gui():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT product, price FROM sales")
    data = cur.fetchall()
    conn.close()

    products = [x[0] for x in data]
    prices = [x[1] for x in data]

    plt.figure(figsize=(8,5))
    plt.bar(products, prices, linewidth=2, edgecolor='black')
    plt.title("Sales Chart", fontsize=18, fontweight='bold')
    plt.xlabel("Product",fontsize=14, fontweight='bold')
    plt.ylabel("Price",fontsize=14, fontweight='bold')
    plt.show()


root = tk.Tk()
root.title("Sales Management System")
root.geometry("350x350")

tk.Label(root, text="Product").pack()
product_entry = tk.Entry(root)
product_entry.pack()

tk.Label(root, text="Price").pack()
price_entry = tk.Entry(root)
price_entry.pack()

tk.Button(root, text="Add Sale", command=add_sale_gui).pack(pady=5)

tk.Label(root, text="Sale ID to Delete").pack()
sale_id_entry = tk.Entry(root)
sale_id_entry.pack()

tk.Button(root, text="Delete Sale", command=delete_sales_gui).pack(pady=5)
tk.Button(root, text="Show Sales Chart", command=plot_sales_gui).pack(pady=10)
tk.Button(root, text="View Sales", command=view_sales_gui).pack(pady=5)
root.mainloop()

