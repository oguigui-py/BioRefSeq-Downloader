import customtkinter as ctk
from tkinter import messagebox, filedialog
from downloader import buscar_ids_refseq, baixar_todos_refseq

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ScienceApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("NCBI Nucleus Engine")
        self.geometry("550x500")
        
        # --- ATRIBUTOS (Onde o erro morava) ---
        self.diretorio_selecionado = ""
        self.ids_encontrados = [] # Iniciamos vazio para não dar AttributeError

        self.grid_columnconfigure(0, weight=1)

        # --- Elementos da UI ---
        self.label_titulo = ctk.CTkLabel(self, text="NUCLEUS ENGINE", font=ctk.CTkFont(size=22, weight="bold"))
        self.label_titulo.pack(pady=20)

        self.entry_email = self.criar_input("E-MAIL (REQUISITO NCBI):", "seu@email.com")
        self.entry_especie = self.criar_input("ESPÉCIE (NOME CIENTÍFICO):", "Ex: Homo sapiens")

        self.btn_pasta = ctk.CTkButton(self, text="SELECIONAR PASTA DE DESTINO", command=self.escolher_pasta, fg_color="transparent", border_width=1)
        self.btn_pasta.pack(pady=20)
        
        self.label_path = ctk.CTkLabel(self, text="Nenhuma pasta selecionada", font=ctk.CTkFont(size=10, slant="italic"))
        self.label_path.pack()

        self.btn_analise = ctk.CTkButton(self, text="EXECUTAR ANÁLISE", command=self.preparar_analise, fg_color="#3b82f6")
        self.btn_analise.pack(pady=30)

    def criar_input(self, texto, placeholder):
        label = ctk.CTkLabel(self, text=texto)
        label.pack(pady=(10, 0))
        entry = ctk.CTkEntry(self, placeholder_text=placeholder, width=350)
        entry.pack(pady=5)
        return entry

    def escolher_pasta(self):
        caminho = filedialog.askdirectory()
        if caminho:
            self.diretorio_selecionado = caminho
            self.label_path.configure(text=f"Pasta: {caminho}")

    def preparar_analise(self):
        especie = self.entry_especie.get()
        email = self.entry_email.get()

        if not especie or not email or not self.diretorio_selecionado:
            messagebox.showwarning("Atenção", "Preencha todos os campos!")
            return

        try:
            # 1. Busca os IDs e SALVA no self.ids_encontrados
            lista_ids = buscar_ids_refseq(especie, email)
            self.ids_encontrados = lista_ids 
            
            qtd = len(self.ids_encontrados)
            
            if qtd == 0:
                messagebox.showinfo("NCBI", f"Nenhum RefSeq encontrado para '{especie}'.")
            else:
                self.abrir_confirmacao(qtd, especie, email)
        except Exception as e:
            messagebox.showerror("Erro", f"Falha na análise: {e}")

    def abrir_confirmacao(self, qtd, especie, email):
        self.pop = ctk.CTkToplevel(self)
        self.pop.title("Confirmação")
        self.pop.geometry("400x200")
        self.pop.grab_set() 

        label = ctk.CTkLabel(self.pop, text=f"Foram encontrados {qtd} correspondentes", font=ctk.CTkFont(size=14, weight="bold"))
        label.pack(pady=30)

        btn_frame = ctk.CTkFrame(self.pop, fg_color="transparent")
        btn_frame.pack(pady=10)

        # Usamos lambda para passar os argumentos corretamente
        btn_baixar = ctk.CTkButton(btn_frame, text="Baixar", width=100, command=lambda: self.iniciar_download_final(especie, email))
        btn_baixar.grid(row=0, column=0, padx=10)

        btn_cancelar = ctk.CTkButton(btn_frame, text="Cancelar", width=100, fg_color="red", command=self.pop.destroy)
        btn_cancelar.grid(row=0, column=1, padx=10)

    def iniciar_download_final(self, especie, email):
        self.pop.destroy()
        
        # Agora o self.ids_encontrados existe com certeza!
        total = baixar_todos_refseq(self.ids_encontrados, self.diretorio_selecionado, email, especie)
        
        if total > 0:
            messagebox.showinfo("Sucesso", f"Download concluído! {total} arquivos salvos.")
        else:
            messagebox.showerror("Erro", "Não foi possível baixar os arquivos. Verifique o terminal.")

if __name__ == "__main__":
    app = ScienceApp()
    app.mainloop()