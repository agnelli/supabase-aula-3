#!/usr/bin/env python3

import tkinter as tk
from tkinter import ttk, messagebox
from db_config import supabase

class AdminApp:
    def __init__(self, root):
        self.root = root
        self.root.title(" Painel Administrativo CRUD - Agência de Viagens")
        self.root.geometry("850x600")

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Aba Clientes
        self.frame_clientes = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_clientes, text="Clientes")
        self.setup_aba_clientes()

        # Aba Destinos
        self.frame_destinos = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_destinos, text="Destinos")
        self.setup_aba_destinos()

        # Aba Vendas
        self.frame_vendas = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_vendas, text="Vendas")
        self.setup_aba_vendas()

    # --- ABA CLIENTES ---
    def setup_aba_clientes(self):
        frame_form = ttk.LabelFrame(self.frame_clientes, text=" Gerenciar Cliente ")
        frame_form.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_form, text="ID:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.ent_cli_id = ttk.Entry(frame_form, state="readonly", width=10)
        self.ent_cli_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(frame_form, text="Nome:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.ent_cli_nome = ttk.Entry(frame_form, width=35)
        self.ent_cli_nome.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(frame_form, text="Email:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.ent_cli_email = ttk.Entry(frame_form, width=35)
        self.ent_cli_email.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        frame_btns = ttk.Frame(self.frame_clientes)
        frame_btns.pack(fill="x", padx=10, pady=5)

        ttk.Button(frame_btns, text="Cadastrar", command=self.cli_cadastrar).pack(side="left", padx=4)
        ttk.Button(frame_btns, text="Atualizar", command=self.cli_atualizar).pack(side="left", padx=4)
        ttk.Button(frame_btns, text="Excluir", command=self.cli_excluir).pack(side="left", padx=4)
        ttk.Button(frame_btns, text="Atualizar Lista", command=self.cli_carregar).pack(side="left", padx=4)
        ttk.Button(frame_btns, text="Limpar Campos", command=self.cli_limpar).pack(side="left", padx=4)

        self.tree_clientes = ttk.Treeview(self.frame_clientes, columns=("id", "nome", "email"), show="headings")
        self.tree_clientes.heading("id", text="ID")
        self.tree_clientes.heading("nome", text="Nome")
        self.tree_clientes.heading("email", text="Email")
        self.tree_clientes.column("id", width=50)
        self.tree_clientes.pack(fill="both", expand=True, padx=10, pady=5)
        self.tree_clientes.bind("<<TreeviewSelect>>", self.cli_on_select)

        self.cli_carregar()

    def cli_limpar(self):
        self.ent_cli_id.config(state="normal")
        self.ent_cli_id.delete(0, tk.END)
        self.ent_cli_id.config(state="readonly")
        self.ent_cli_nome.delete(0, tk.END)
        self.ent_cli_email.delete(0, tk.END)

    def cli_carregar(self):
        for item in self.tree_clientes.get_children():
            self.tree_clientes.delete(item)
        try:
            res = supabase.table("clientes").select("*").order("id").execute()
            for row in res.data:
                self.tree_clientes.insert("", "end", values=(row["id"], row["nome"], row["email"]))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao buscar clientes: {e}")

    def cli_on_select(self, event):
        selected = self.tree_clientes.selection()
        if selected:
            v = self.tree_clientes.item(selected[0], "values")
            self.ent_cli_id.config(state="normal")
            self.ent_cli_id.delete(0, tk.END)
            self.ent_cli_id.insert(0, v[0])
            self.ent_cli_id.config(state="readonly")
            self.ent_cli_nome.delete(0, tk.END)
            self.ent_cli_nome.insert(0, v[1])
            self.ent_cli_email.delete(0, tk.END)
            self.ent_cli_email.insert(0, v[2])

    def cli_cadastrar(self):
        nome, email = self.ent_cli_nome.get().strip(), self.ent_cli_email.get().strip()
        if not nome or not email:
            messagebox.showwarning("Aviso", "Preencha Nome e Email.")
            return
        try:
            supabase.table("clientes").insert({"nome": nome, "email": email}).execute()
            messagebox.showinfo("Sucesso", "Cliente cadastrado!")
            self.cli_limpar()
            self.cli_carregar()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {e}")

    def cli_atualizar(self):
        cid = self.ent_cli_id.get()
        nome, email = self.ent_cli_nome.get().strip(), self.ent_cli_email.get().strip()
        if not cid:
            messagebox.showwarning("Aviso", "Selecione um cliente.")
            return
        try:
            supabase.table("clientes").update({"nome": nome, "email": email}).eq("id", cid).execute()
            messagebox.showinfo("Sucesso", "Cliente atualizado!")
            self.cli_limpar()
            self.cli_carregar()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {e}")

    def cli_excluir(self):
        cid = self.ent_cli_id.get()
        if not cid:
            messagebox.showwarning("Aviso", "Selecione um cliente.")
            return
        if messagebox.askyesno("Confirmação", "Excluir este cliente definitivamente?"):
            try:
                supabase.table("clientes").delete().eq("id", cid).execute()
                messagebox.showinfo("Sucesso", "Cliente excluído!")
                self.cli_limpar()
                self.cli_carregar()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro: {e}")

    # --- ABA DESTINOS ---
    def setup_aba_destinos(self):
        frame_form = ttk.LabelFrame(self.frame_destinos, text=" Gerenciar Destino ")
        frame_form.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_form, text="ID:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.ent_dest_id = ttk.Entry(frame_form, state="readonly", width=10)
        self.ent_dest_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(frame_form, text="Nome:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.ent_dest_nome = ttk.Entry(frame_form, width=35)
        self.ent_dest_nome.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(frame_form, text="País:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.ent_dest_pais = ttk.Entry(frame_form, width=35)
        self.ent_dest_pais.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(frame_form, text="Preço (R$):").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.ent_dest_preco = ttk.Entry(frame_form, width=15)
        self.ent_dest_preco.grid(row=3, column=1, padx=5, pady=5, sticky="w")

        frame_btns = ttk.Frame(self.frame_destinos)
        frame_btns.pack(fill="x", padx=10, pady=5)

        ttk.Button(frame_btns, text="Cadastrar", command=self.dest_cadastrar).pack(side="left", padx=4)
        ttk.Button(frame_btns, text="Atualizar", command=self.dest_atualizar).pack(side="left", padx=4)
        ttk.Button(frame_btns, text="Excluir", command=self.dest_excluir).pack(side="left", padx=4)
        ttk.Button(frame_btns, text="Atualizar Lista", command=self.dest_carregar).pack(side="left", padx=4)
        ttk.Button(frame_btns, text="Limpar Campos", command=self.dest_limpar).pack(side="left", padx=4)

        self.tree_destinos = ttk.Treeview(self.frame_destinos, columns=("id", "nome", "pais", "preco"), show="headings")
        self.tree_destinos.heading("id", text="ID")
        self.tree_destinos.heading("nome", text="Nome")
        self.tree_destinos.heading("pais", text="País")
        self.tree_destinos.heading("preco", text="Preço")
        self.tree_destinos.column("id", width=50)
        self.tree_destinos.pack(fill="both", expand=True, padx=10, pady=5)
        self.tree_destinos.bind("<<TreeviewSelect>>", self.dest_on_select)

        self.dest_carregar()

    def dest_limpar(self):
        self.ent_dest_id.config(state="normal")
        self.ent_dest_id.delete(0, tk.END)
        self.ent_dest_id.config(state="readonly")
        self.ent_dest_nome.delete(0, tk.END)
        self.ent_dest_pais.delete(0, tk.END)
        self.ent_dest_preco.delete(0, tk.END)

    def dest_carregar(self):
        for item in self.tree_destinos.get_children():
            self.tree_destinos.delete(item)
        try:
            res = supabase.table("destinos").select("*").order("id").execute()
            for row in res.data:
                self.tree_destinos.insert("", "end", values=(row["id"], row["nome"], row["pais"], row["preco"]))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao buscar destinos: {e}")

    def dest_on_select(self, event):
        selected = self.tree_destinos.selection()
        if selected:
            v = self.tree_destinos.item(selected[0], "values")
            self.ent_dest_id.config(state="normal")
            self.ent_dest_id.delete(0, tk.END)
            self.ent_dest_id.insert(0, v[0])
            self.ent_dest_id.config(state="readonly")
            self.ent_dest_nome.delete(0, tk.END)
            self.ent_dest_nome.insert(0, v[1])
            self.ent_dest_pais.delete(0, tk.END)
            self.ent_dest_pais.insert(0, v[2])
            self.ent_dest_preco.delete(0, tk.END)
            self.ent_dest_preco.insert(0, v[3])

    def dest_cadastrar(self):
        n, p, pr = self.ent_dest_nome.get().strip(), self.ent_dest_pais.get().strip(), self.ent_dest_preco.get().strip()
        if not n or not p or not pr:
            messagebox.showwarning("Aviso", "Preencha todos os campos do destino.")
            return
        try:
            supabase.table("destinos").insert({"nome": n, "pais": p, "preco": float(pr)}).execute()
            messagebox.showinfo("Sucesso", "Destino cadastrado!")
            self.dest_limpar()
            self.dest_carregar()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {e}")

    def dest_atualizar(self):
        did = self.ent_dest_id.get()
        n, p, pr = self.ent_dest_nome.get().strip(), self.ent_dest_pais.get().strip(), self.ent_dest_preco.get().strip()
        if not did:
            messagebox.showwarning("Aviso", "Selecione um destino.")
            return
        try:
            supabase.table("destinos").update({"nome": n, "pais": p, "preco": float(pr)}).eq("id", did).execute()
            messagebox.showinfo("Sucesso", "Destino atualizado!")
            self.dest_limpar()
            self.dest_carregar()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {e}")

    def dest_excluir(self):
        did = self.ent_dest_id.get()
        if not did:
            messagebox.showwarning("Aviso", "Selecione um destino.")
            return
        if messagebox.askyesno("Confirmação", "Excluir este destino definitivamente?"):
            try:
                supabase.table("destinos").delete().eq("id", did).execute()
                messagebox.showinfo("Sucesso", "Destino excluído!")
                self.dest_limpar()
                self.dest_carregar()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro: {e}")

    # --- ABA VENDAS ---
    def setup_aba_vendas(self):
        frame_form = ttk.LabelFrame(self.frame_vendas, text=" Gerenciar Venda ")
        frame_form.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_form, text="ID Venda:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.ent_venda_id = ttk.Entry(frame_form, state="readonly", width=10)
        self.ent_venda_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(frame_form, text="ID Cliente:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.ent_venda_cli_id = ttk.Entry(frame_form, width=15)
        self.ent_venda_cli_id.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(frame_form, text="ID Destino:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.ent_venda_dest_id = ttk.Entry(frame_form, width=15)
        self.ent_venda_dest_id.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(frame_form, text="Data Viagem:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.ent_venda_data = ttk.Entry(frame_form, width=20)
        self.ent_venda_data.grid(row=3, column=1, padx=5, pady=5, sticky="w")

        frame_btns = ttk.Frame(self.frame_vendas)
        frame_btns.pack(fill="x", padx=10, pady=5)

        ttk.Button(frame_btns, text="Cadastrar", command=self.venda_cadastrar).pack(side="left", padx=4)
        ttk.Button(frame_btns, text="Atualizar", command=self.venda_atualizar).pack(side="left", padx=4)
        ttk.Button(frame_btns, text="Excluir", command=self.venda_excluir).pack(side="left", padx=4)
        ttk.Button(frame_btns, text="Atualizar Lista", command=self.venda_carregar).pack(side="left", padx=4)
        ttk.Button(frame_btns, text="Limpar Campos", command=self.venda_limpar).pack(side="left", padx=4)

        self.tree_vendas = ttk.Treeview(self.frame_vendas, columns=("id", "cliente_id", "destino_id", "data_viagem"), show="headings")
        self.tree_vendas.heading("id", text="ID Venda")
        self.tree_vendas.heading("cliente_id", text="ID Cliente")
        self.tree_vendas.heading("destino_id", text="ID Destino")
        self.tree_vendas.heading("data_viagem", text="Data Viagem")
        self.tree_vendas.column("id", width=60)
        self.tree_vendas.pack(fill="both", expand=True, padx=10, pady=5)
        self.tree_vendas.bind("<<TreeviewSelect>>", self.venda_on_select)

        self.venda_carregar()

    def venda_limpar(self):
        self.ent_venda_id.config(state="normal")
        self.ent_venda_id.delete(0, tk.END)
        self.ent_venda_id.config(state="readonly")
        self.ent_venda_cli_id.delete(0, tk.END)
        self.ent_venda_dest_id.delete(0, tk.END)
        self.ent_venda_data.delete(0, tk.END)

    def venda_carregar(self):
        for item in self.tree_vendas.get_children():
            self.tree_vendas.delete(item)
        try:
            res = supabase.table("vendas").select("*").order("id").execute()
            for row in res.data:
                self.tree_vendas.insert("", "end", values=(row["id"], row["cliente_id"], row["destino_id"], row["data_viagem"]))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao buscar vendas: {e}")

    def venda_on_select(self, event):
        selected = self.tree_vendas.selection()
        if selected:
            v = self.tree_vendas.item(selected[0], "values")
            self.ent_venda_id.config(state="normal")
            self.ent_venda_id.delete(0, tk.END)
            self.ent_venda_id.insert(0, v[0])
            self.ent_venda_id.config(state="readonly")
            self.ent_venda_cli_id.delete(0, tk.END)
            self.ent_venda_cli_id.insert(0, v[1])
            self.ent_venda_dest_id.delete(0, tk.END)
            self.ent_venda_dest_id.insert(0, v[2])
            self.ent_venda_data.delete(0, tk.END)
            self.ent_venda_data.insert(0, v[3])

    def venda_cadastrar(self):
        c, d, dt = self.ent_venda_cli_id.get().strip(), self.ent_venda_dest_id.get().strip(), self.ent_venda_data.get().strip()
        if not c or not d or not dt:
            messagebox.showwarning("Aviso", "Preencha todos os campos da venda.")
            return
        try:
            supabase.table("vendas").insert({"cliente_id": int(c), "destino_id": int(d), "data_viagem": dt}).execute()
            messagebox.showinfo("Sucesso", "Venda cadastrada!")
            self.venda_limpar()
            self.venda_carregar()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {e}")

    def venda_atualizar(self):
        vid = self.ent_venda_id.get()
        c, d, dt = self.ent_venda_cli_id.get().strip(), self.ent_venda_dest_id.get().strip(), self.ent_venda_data.get().strip()
        if not vid:
            messagebox.showwarning("Aviso", "Selecione uma venda.")
            return
        try:
            supabase.table("vendas").update({"cliente_id": int(c), "destino_id": int(d), "data_viagem": dt}).eq("id", vid).execute()
            messagebox.showinfo("Sucesso", "Venda atualizada!")
            self.venda_limpar()
            self.venda_carregar()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {e}")

    def venda_excluir(self):
        vid = self.ent_venda_id.get()
        if not vid:
            messagebox.showwarning("Aviso", "Selecione uma venda.")
            return
        if messagebox.askyesno("Confirmação", "Excluir esta venda definitivamente?"):
            try:
                supabase.table("vendas").delete().eq("id", vid).execute()
                messagebox.showinfo("Sucesso", "Venda excluída!")
                self.venda_limpar()
                self.venda_carregar()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AdminApp(root)
    root.mainloop()
