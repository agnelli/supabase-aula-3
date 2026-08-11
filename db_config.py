#!/usr/bin/env python3

import os
from dotenv import load_dotenv
from supabase import create_client, Client
from pymongo import MongoClient

# Carrega as variáveis do .env
load_dotenv()

# Conexão Supabase
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Verifique as chaves SUPABASE_URL e SUPABASE_KEY no arquivo .env")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# Conexão MongoDB Atlas
MONGO_URI = os.getenv("MONGO_URI")

if not MONGO_URI:
    raise ValueError("Verifique a chave MONGO_URI no arquivo .env")

mongo_client = MongoClient(MONGO_URI)
db_mongo = mongo_client["agencia_viagens"]
collection_comentarios = db_mongo["comentarios"]
