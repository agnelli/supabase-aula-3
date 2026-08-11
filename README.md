# ✈️ Agência de Viagens - Persistência Poliglota & Multi-Interface

Projeto desenvolvido como parte das atividades da pós-graduação em **Data Science e Inteligência Artificial**. A aplicação simula o ecossistema de gestão de uma agência de viagens, combinando duas interfaces distintas (Web e Desktop) operando sobre uma arquitetura de banco de dados híbrida (Relacional + NoSQL).

---

## 📐 Arquitetura & Tecnologias Utilizadas

Este projeto explora o conceito de **Persistência Poliglota**, utilizando o banco de dados mais adequado para cada tipo de dado:

- **Supabase (PostgreSQL - Relacional):** Responsável pelos dados estruturados e transacionais da aplicação (`clientes`, `destinos` e `vendas`). Garante integridade referencial e consistência ACID.
- **MongoDB Atlas (NoSQL - Documentos):** Responsável pelos dados não estruturados e textuais de reviews/feedbacks (`comentarios`). Garante flexibilidade de esquema e escalabilidade horizontal.

### Stack Técnica
- **Linguagem:** Python 3.12+
- **Gerenciador de Ambientes/Pacotes:** [`uv`](https://github.com/astral-sh/uv)
- **Interface Web:** [Gradio](https://gradio.app/) *(Portal do Usuário)*
- **Interface Desktop:** [Tkinter](https://docs.python.org/3/library/tkinter.html) *(Painel Admin CRUD)*
- **Banco de Dados Relacional:** [Supabase](https://supabase.com/)
- **Banco de Dados Documento:** [MongoDB Atlas](https://www.mongodb.com/atlas)

---

## 🛠️ Estrutura do Projeto

```text
.
├── app_gradio.py     # Aplicação Web para cadastro e envio/consulta de comentários
├── app_tkinter.py    # Aplicação Desktop com CRUD completo para administração do Supabase
├── db_config.py      # Módulo de inicialização e conexões com Supabase e MongoDB Atlas
├── .gitignore        # Arquivos e diretórios ignorados pelo Git
└── README.md         # Documentação do projeto
