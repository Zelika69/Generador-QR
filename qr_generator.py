import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import qrcode
from PIL import Image, ImageTk
import os

class QRGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Generador de Códigos QR")
        self.root.geometry("600x700")
        self.root.configure(bg='#2c3e50')
        
        # Variables
        self.qr_image = None
        self.qr_pil_image = None
        
        self.setup_ui()
        
    def setup_ui(self):
        # Título principal
        title_frame = tk.Frame(self.root, bg='#2c3e50')
        title_frame.pack(pady=20)
        
        title_label = tk.Label(
            title_frame,
            text="🔗 Generador de Códigos QR",
            font=("Arial", 24, "bold"),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        title_label.pack()
        
        # Frame para entrada de URL
        input_frame = tk.Frame(self.root, bg='#2c3e50')
        input_frame.pack(pady=20, padx=40, fill='x')
        
        url_label = tk.Label(
            input_frame,
            text="Ingresa la URL a convertir:",
            font=("Arial", 12, "bold"),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        url_label.pack(anchor='w', pady=(0, 5))
        
        # Entry con estilo moderno
        self.url_entry = tk.Entry(
            input_frame,
            font=("Arial", 11),
            relief='flat',
            bd=0,
            highlightthickness=2,
            highlightcolor='#3498db',
            highlightbackground='#34495e',
            bg='#ecf0f1',
            fg='#2c3e50',
            insertbackground='#2c3e50'
        )
        self.url_entry.pack(fill='x', ipady=8, pady=(0, 10))
        self.url_entry.bind('<Return>', lambda e: self.generate_qr())
        
        # Botón de generar
        generate_btn = tk.Button(
            input_frame,
            text="🚀 Generar Código QR",
            font=("Arial", 12, "bold"),
            bg='#3498db',
            fg='white',
            relief='flat',
            bd=0,
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.generate_qr
        )
        generate_btn.pack(pady=10)
        
        # Efectos hover para el botón
        def on_enter(e):
            generate_btn.config(bg='#2980b9')
        def on_leave(e):
            generate_btn.config(bg='#3498db')
        
        generate_btn.bind('<Enter>', on_enter)
        generate_btn.bind('<Leave>', on_leave)
        
        # Frame para mostrar el QR
        self.qr_frame = tk.Frame(self.root, bg='#2c3e50')
        self.qr_frame.pack(pady=20, expand=True, fill='both')
        
        # Label para mostrar el código QR
        self.qr_label = tk.Label(
            self.qr_frame,
            text="El código QR aparecerá aquí",
            font=("Arial", 12),
            fg='#95a5a6',
            bg='#2c3e50',
            relief='solid',
            bd=1,
            width=40,
            height=15,
            compound='center'  # Permite mostrar imagen y texto
        )
        self.qr_label.pack(pady=20, expand=False, fill='none')
        
        # Frame para botones de acción
        self.action_frame = tk.Frame(self.root, bg='#2c3e50')
        self.action_frame.pack(pady=20)
        
        # Botón de guardar (inicialmente oculto)
        self.save_btn = tk.Button(
            self.action_frame,
            text="💾 Guardar Código QR",
            font=("Arial", 11, "bold"),
            bg='#27ae60',
            fg='white',
            relief='flat',
            bd=0,
            padx=20,
            pady=8,
            cursor='hand2',
            command=self.save_qr,
            state='disabled'
        )
        self.save_btn.pack(side='left', padx=10)
        
        # Botón de limpiar
        clear_btn = tk.Button(
            self.action_frame,
            text="🗑️ Limpiar",
            font=("Arial", 11, "bold"),
            bg='#e74c3c',
            fg='white',
            relief='flat',
            bd=0,
            padx=20,
            pady=8,
            cursor='hand2',
            command=self.clear_qr
        )
        clear_btn.pack(side='left', padx=10)
        
        # Efectos hover para botones
        def save_on_enter(e):
            if self.save_btn['state'] != 'disabled':
                self.save_btn.config(bg='#229954')
        def save_on_leave(e):
            if self.save_btn['state'] != 'disabled':
                self.save_btn.config(bg='#27ae60')
        
        def clear_on_enter(e):
            clear_btn.config(bg='#c0392b')
        def clear_on_leave(e):
            clear_btn.config(bg='#e74c3c')
        
        self.save_btn.bind('<Enter>', save_on_enter)
        self.save_btn.bind('<Leave>', save_on_leave)
        clear_btn.bind('<Enter>', clear_on_enter)
        clear_btn.bind('<Leave>', clear_on_leave)
        
        # Footer
        footer_label = tk.Label(
            self.root,
            text="Generador de Códigos QR",
            font=("Arial", 9),
            fg='#95a5a6',
            bg='#2c3e50'
        )
        footer_label.pack(side='bottom', pady=10)
        
    def generate_qr(self):
        url = self.url_entry.get().strip()
        
        if not url:
            messagebox.showwarning("Advertencia", "Por favor, ingresa una URL válida.")
            return
        
        try:
            # Crear el código QR
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(url)
            qr.make(fit=True)
            
            # Crear imagen del QR
            self.qr_pil_image = qr.make_image(fill_color="black", back_color="white")
            
            # Redimensionar para mostrar en la interfaz
            display_size = (300, 300)
            qr_display = self.qr_pil_image.resize(display_size, Image.Resampling.LANCZOS)
            
            # Convertir a formato que tkinter puede mostrar
            self.qr_image = ImageTk.PhotoImage(qr_display)
            
            # Mostrar en la interfaz
            self.qr_label.config(
                image=self.qr_image,
                text="",
                relief='flat',
                bd=0,
                width=0,  # Permitir que se ajuste al tamaño de la imagen
                height=0  # Permitir que se ajuste al tamaño de la imagen
            )
            
            # Habilitar botón de guardar
            self.save_btn.config(state='normal', bg='#27ae60')
            
            messagebox.showinfo("Éxito", "¡Código QR generado exitosamente!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar el código QR: {str(e)}")
    
    def save_qr(self):
        if self.qr_pil_image is None:
            messagebox.showwarning("Advertencia", "No hay código QR para guardar.")
            return
        
        try:
            # Abrir diálogo para guardar archivo
            file_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[
                    ("PNG files", "*.png"),
                    ("JPEG files", "*.jpg"),
                    ("All files", "*.*")
                ],
                title="Guardar Código QR"
            )
            
            if file_path:
                # Guardar la imagen original (alta calidad)
                self.qr_pil_image.save(file_path)
                messagebox.showinfo("Éxito", f"Código QR guardado en:\n{file_path}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar el archivo: {str(e)}")
    
    def clear_qr(self):
        # Limpiar entrada
        self.url_entry.delete(0, tk.END)
        
        # Limpiar imagen
        self.qr_label.config(
            image="",
            text="El código QR aparecerá aquí",
            relief='solid',
            bd=1,
            width=40,  # Restaurar dimensiones fijas para el texto
            height=15  # Restaurar dimensiones fijas para el texto
        )
        
        # Deshabilitar botón de guardar
        self.save_btn.config(state='disabled', bg='#95a5a6')
        
        # Limpiar variables
        self.qr_image = None
        self.qr_pil_image = None

def main():
    root = tk.Tk()
    app = QRGeneratorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()