from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Date, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker
from datetime import datetime
Base = declarative_base()
class User(Base):
tablename = "users"
plain
Copy
id = Column(Integer, primary_key=True, index=True)
email = Column(String, unique=True, index=True)
hashed_password = Column(String)
full_name = Column(String)
company_name = Column(String)
cpf_cnpj = Column(String)
is_active = Column(Boolean, default=True)
created_at = Column(DateTime, default=datetime.utcnow)

receitas = relationship("Receita", back_populates="owner")
despesas = relationship("Despesa", back_populates="owner")
class Receita(Base):
tablename = "receitas"
plain
Copy
id = Column(Integer, primary_key=True, index=True)
user_id = Column(Integer, ForeignKey("users.id"))
data = Column(Date, nullable=False)
cliente = Column(String(255), nullable=False)
servico = Column(String(255), nullable=False)
forma_pagamento = Column(String(50))
valor = Column(Float, nullable=False)
observacoes = Column(Text)
created_at = Column(DateTime, default=datetime.utcnow)

owner = relationship("User", back_populates="receitas")
class Despesa(Base):
tablename = "despesas"
plain
Copy
id = Column(Integer, primary_key=True, index=True)
user_id = Column(Integer, ForeignKey("users.id"))
data = Column(Date, nullable=False)
fornecedor = Column(String(255), nullable=False)
descricao = Column(String(255), nullable=False)
categoria = Column(String(50), nullable=False)
valor = Column(Float, nullable=False)
valor_dedutivel = Column(Float, nullable=False)
percentual_deducao = Column(Float, default=100.0)
created_at = Column(DateTime, default=datetime.utcnow)

owner = relationship("User", back_populates="despesas")