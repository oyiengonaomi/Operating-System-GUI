import tkinter as tk
from tkinter import ttk

class FIFO:
    def __init__(self, capacity):
        self.capacity = capacity
        self.pages = []
        self.page_set = set()

    def is_full(self):
        return len(self.pages) == self.capacity

    def insert_page(self, page):
        if page not in self.page_set:
            if self.is_full():
                removed_page = self.pages.pop(0)
                self.page_set.remove(removed_page)
            self.pages.append(page)
            self.page_set.add(page)

    def process_pages(self, page_reference_stream):
        page_faults = 0
        result = []
        for page in page_reference_stream:
            if page not in self.page_set:
                page_faults += 1
            self.insert_page(page)
            result.append((page, self.pages.copy()))
        return page_faults, result

def run_fifo_simulation():
    page_reference_stream_str = entry_page_reference_stream.get()
    try:
        page_reference_stream = [int(page) for page in page_reference_stream_str.split(',')]
    except ValueError:
        result_label.config(text="Invalid input. Please use comma-separated integers.")
        return

    capacity = 3  # Set the capacity of the page frame
    fifo = FIFO(capacity)
    page_faults, result = fifo.process_pages(page_reference_stream)
    
    # Display the results in a table
    tree.delete(*tree.get_children())
    for step, (page, pages) in enumerate(result, start=1):
        tree.insert('', 'end', values=(step, page, ', '.join(map(str, pages))))

    result_label.config(text=f"Page Faults using FIFO: {page_faults}")

# Create the main application window
root = tk.Tk()
root.title("FIFO Page Replacement Algorithm")

# Create input and result labels
entry_label = tk.Label(root, text="Page Reference Stream (comma-separated):")
entry_label.pack()
entry_page_reference_stream = tk.Entry(root)
entry_page_reference_stream.pack()
result_label = tk.Label(root, text="")
result_label.pack()

# Create a table to display the results
columns = ("Step", "Page", "Page Frame")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)
tree.pack()

# Create a button to run the simulation
run_button = tk.Button(root, text="Run FIFO Simulation", command=run_fifo_simulation)
run_button.pack()

root.mainloop()
