import tkinter as tk
from tkinter import simpledialog, messagebox, ttk
from db import Database


class AddItemDialog(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Añadir Producto")
        self.geometry("400x400")
        self.result = None
        
        # Barcode
        tk.Label(self, text="Código de Barras:").grid(row=0, column=0, sticky="w", padx=10, pady=5)
        self.barcode_entry = tk.Entry(self, width=30)
        self.barcode_entry.grid(row=0, column=1, padx=10, pady=5)
        
        # Name
        tk.Label(self, text="Nombre:").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.name_entry = tk.Entry(self, width=30)
        self.name_entry.grid(row=1, column=1, padx=10, pady=5)
        
        # Quantity
        tk.Label(self, text="Cantidad:").grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.quantity_entry = tk.Entry(self, width=30)
        self.quantity_entry.grid(row=2, column=1, padx=10, pady=5)
        
        # Location
        tk.Label(self, text="Ubicación:").grid(row=3, column=0, sticky="w", padx=10, pady=5)
        self.location_entry = tk.Entry(self, width=30)
        self.location_entry.grid(row=3, column=1, padx=10, pady=5)
        
        # Description
        tk.Label(self, text="Descripción:").grid(row=4, column=0, sticky="w", padx=10, pady=5)
        self.description_text = tk.Text(self, width=30, height=4)
        self.description_text.grid(row=4, column=1, padx=10, pady=5)
        
        # Buttons
        tk.Button(self, text="Guardar", command=self.save).grid(row=5, column=0, padx=10, pady=10)
        tk.Button(self, text="Cancelar", command=self.cancel).grid(row=5, column=1, padx=10, pady=10)
        
        self.transient(parent)
        self.grab_set()
        
    def save(self):
        barcode = self.barcode_entry.get()
        name = self.name_entry.get()
        quantity = self.quantity_entry.get()
        location = self.location_entry.get()
        description = self.description_text.get("1.0", "end-1c")
        
        if not barcode or not name:
            messagebox.showerror("Error", "Código y Nombre son obligatorios")
            return
            
        try:
            quantity = int(quantity) if quantity else 1
        except ValueError:
            messagebox.showerror("Error", "Cantidad debe ser un número")
            return
            
        self.result = {
            'barcode': barcode,
            'name': name,
            'quantity': quantity,
            'location': location,
            'description': description
        }
        self.destroy()
        
    def cancel(self):
        self.destroy()


class InventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Inventario")
        self.root.geometry("1000x600")
        self.db = Database()
        
        self.setup_ui()
        self.refresh_items()
        
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Left panel - Listbox
        left_frame = ttk.Frame(main_frame)
        left_frame.pack(side="left", fill="both", expand=True)
        
        ttk.Label(left_frame, text="Productos en Inventario", font=("Arial", 12, "bold")).pack()
        
        self.listbox = tk.Listbox(left_frame, width=40)
        self.listbox.pack(fill="both", expand=True, pady=5)
        self.listbox.bind("<<ListboxSelect>>", self.on_item_selected)
        
        # Right panel - Details
        right_frame = ttk.Frame(main_frame)
        right_frame.pack(side="right", fill="both", expand=True, padx=(10, 0))
        
        ttk.Label(right_frame, text="Detalles del Producto", font=("Arial", 12, "bold")).pack()
        
        self.details_text = tk.Text(right_frame, width=40, height=20)
        self.details_text.pack(fill="both", expand=True, pady=5)
        self.details_text.config(state="disabled")
        
        # Buttons
        buttons_frame = ttk.Frame(self.root)
        buttons_frame.pack(fill="x", padx=10, pady=10)
        
        ttk.Button(buttons_frame, text="Añadir Producto", command=self.add_item).pack(side="left", padx=5)
        ttk.Button(buttons_frame, text="Eliminar Seleccionado", command=self.delete_item).pack(side="left", padx=5)
        ttk.Button(buttons_frame, text="Actualizar", command=self.refresh_items).pack(side="left", padx=5)
        
    def add_item(self):
        dialog = AddItemDialog(self.root)
        self.root.wait_window(dialog)
        
        if dialog.result:
            try:
                self.db.add_item(
                    dialog.result['barcode'],
                    dialog.result['name'],
                    dialog.result['quantity'],
                    dialog.result['location'],
                    dialog.result['description']
                )
                messagebox.showinfo("Éxito", "Producto añadido correctamente")
                self.refresh_items()
            except Exception as e:
                messagebox.showerror("Error", f"Error al añadir producto: {str(e)}")
                
    def on_item_selected(self, event):
        if not self.listbox.curselection():
            return
            
        index = self.listbox.curselection()[0]
        items = self.db.list_items()
        
        if index < len(items):
            item = items[index]
            details = f"""
Código de Barras: {item['barcode']}
Nombre: {item['name']}
Cantidad: {item['quantity']}
Ubicación: {item['location']}
Descripción: {item['description']}
Fecha de Creación: {item['created_at']}
            """
            
            self.details_text.config(state="normal")
            self.details_text.delete("1.0", "end")
            self.details_text.insert("1.0", details)
            self.details_text.config(state="disabled")
            
    def delete_item(self):
        if not self.listbox.curselection():
            messagebox.showwarning("Aviso", "Selecciona un producto para eliminar")
            return
            
        index = self.listbox.curselection()[0]
        items = self.db.list_items()
        
        if index < len(items):
            item = items[index]
            if messagebox.askyesno("Confirmar", f"¿Eliminar '{item['name']}'?"):
                try:
                    self.db.remove_item_by_barcode(item['barcode'])
                    messagebox.showinfo("Éxito", "Producto eliminado")
                    self.refresh_items()
                except Exception as e:
                    messagebox.showerror("Error", f"Error al eliminar: {str(e)}")
                    
    def refresh_items(self):
        self.listbox.delete(0, "end")
        items = self.db.list_items()
        for item in items:
            self.listbox.insert("end", f"{item['name']} - {item['quantity']} unid.")
            
        self.details_text.config(state="normal")
        self.details_text.delete("1.0", "end")
        self.details_text.insert("1.0", "Selecciona un producto para ver detalles")
        self.details_text.config(state="disabled")


def main():
    root = tk.Tk()
    app = InventoryApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

