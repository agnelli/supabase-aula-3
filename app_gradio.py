#!/usr/bin/env python3

from datetime import datetime
import gradio as gr
from db_config import supabase, collection_comentarios

# ==========================================
# OPERAÇÕES SUPABASE (Relacional)
# ==========================================

def cadastrar_cliente(nome, email):
    if not nome or not email:
        return "⚠️ Preencha nome e e-mail."
    try:
        supabase.table("clientes").insert({"nome": nome, "email": email}).execute()
        return f"✅ Cliente '{nome}' cadastrado com sucesso!"
    except Exception as e:
        return f"❌ Erro: {str(e)}"

def cadastrar_destino(nome, pais, preco):
    if not nome or not pais or preco is None:
        return "⚠️ Preencha todos os campos do destino."
    try:
        supabase.table("destinos").insert({"nome": nome, "pais": pais, "preco": float(preco)}).execute()
        return f"✅ Destino '{nome}' cadastrado!"
    except Exception as e:
        return f"❌ Erro: {str(e)}"

def registrar_venda(cliente_id, destino_id, data_viagem):
    if not cliente_id or not destino_id or not data_viagem:
        return "⚠️ Preencha todos os campos da venda."
    try:
        data = {
            "cliente_id": int(cliente_id),
            "destino_id": int(destino_id),
            "data_viagem": data_viagem
        }
        supabase.table("vendas").insert(data).execute()
        return "✅ Venda registrada com sucesso!"
    except Exception as e:
        return f"❌ Erro: {str(e)}"

# ==========================================
# OPERAÇÕES MONGODB (Não-Relacional)
# ==========================================

def cadastrar_comentario(cliente_id, destino_id, texto):
    if not cliente_id or not destino_id or not texto:
        return "⚠️ Preencha Cliente ID, Destino ID e o comentário."
    try:
        doc = {
            "cliente_id": int(cliente_id),
            "destino_id": int(destino_id),
            "texto": texto,
            "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        collection_comentarios.insert_one(doc)
        return "✅ Comentário registrado no MongoDB Atlas!"
    except Exception as e:
        return f"❌ Erro: {str(e)}"

def listar_comentarios():
    try:
        comentarios = list(collection_comentarios.find({}, {"_id": 0}))
        if not comentarios:
            return [["-", "-", "Nenhum comentário cadastrado.", "-"]]
        
        return [
            [c.get("cliente_id", ""), c.get("destino_id", ""), c.get("texto", ""), c.get("data", "")]
            for c in comentarios
        ]
    except Exception as e:
        return [["Erro", "Erro", f"Falha: {str(e)}", ""]]

# ==========================================
# CONSTRUÇÃO DA INTERFACE WEB (Gradio)
# ==========================================

with gr.Blocks(title="Agência de Viagens - Web App") as app:
    gr.Markdown("# ✈️ Agência de Viagens - Portal do Usuário")
    
    with gr.Tab("👥 Cadastrar Cliente"):
        with gr.Row():
            txt_nome = gr.Textbox(label="Nome do Cliente", placeholder="Ex: João Silva")
            txt_email = gr.Textbox(label="E-mail", placeholder="Ex: joao@email.com")
        btn_cliente = gr.Button("Cadastrar Cliente", variant="primary")
        out_cliente = gr.Textbox(label="Status", interactive=False)
        btn_cliente.click(cadastrar_cliente, inputs=[txt_nome, txt_email], outputs=out_cliente)

    with gr.Tab("🗺️ Cadastrar Destino"):
        with gr.Row():
            txt_dest_nome = gr.Textbox(label="Nome do Destino", placeholder="Ex: Paris")
            txt_dest_pais = gr.Textbox(label="País", placeholder="Ex: França")
            num_dest_preco = gr.Number(label="Preço (R$)", value=0.0)
        btn_destino = gr.Button("Cadastrar Destino", variant="primary")
        out_destino = gr.Textbox(label="Status", interactive=False)
        btn_destino.click(cadastrar_destino, inputs=[txt_dest_nome, txt_dest_pais, num_dest_preco], outputs=out_destino)

    with gr.Tab("🎟️ Registrar Venda"):
        with gr.Row():
            num_venda_cliente = gr.Number(label="ID do Cliente", precision=0)
            num_venda_destino = gr.Number(label="ID do Destino", precision=0)
            txt_venda_data = gr.Textbox(label="Data da Viagem (AAAA-MM-DD)", placeholder="2026-10-15")
        btn_venda = gr.Button("Registrar Venda", variant="primary")
        out_venda = gr.Textbox(label="Status", interactive=False)
        btn_venda.click(registrar_venda, inputs=[num_venda_cliente, num_venda_destino, txt_venda_data], outputs=out_venda)

    with gr.Tab("💬 Comentários"):
        gr.Markdown("### Feedback das Viagens (MongoDB Atlas)")
        with gr.Row():
            num_com_cliente = gr.Number(label="ID do Cliente", precision=0)
            num_com_destino = gr.Number(label="ID do Destino", precision=0)
        txt_comentario = gr.Textbox(label="Comentário", lines=3, placeholder="Escreva a sua opinião sobre a viagem...")
        btn_comentario = gr.Button("Enviar Comentário", variant="primary")
        out_comentario = gr.Textbox(label="Status", interactive=False)
        
        btn_comentario.click(cadastrar_comentario, inputs=[num_com_cliente, num_com_destino, txt_comentario], outputs=out_comentario)
        
        gr.Markdown("---")
        gr.Markdown("### 📋 Lista de Comentários")
        btn_ver_comentarios = gr.Button("🔄 Atualizar Comentários")
        tabla_comentarios = gr.Dataframe(
            headers=["ID Cliente", "ID Destino", "Comentário", "Data/Hora"],
            datatype=["number", "number", "str", "str"],
            interactive=False
        )
        btn_ver_comentarios.click(listar_comentarios, inputs=[], outputs=tabla_comentarios)

if __name__ == "__main__":
    app.launch()
