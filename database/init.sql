-- Inicialização do banco de dados MEI Fiscal
-- Este arquivo é executado automaticamente na primeira criação do container
-- Extensões úteis (descomente se necessário)
-- CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
-- Dados iniciais podem ser inseridos aqui se necessário
-- Exemplo: usuário admin padrão (senha deve ser alterada!)
-- INSERT INTO users (email, hashed_password, full_name, company_name, is_active)
-- VALUES ('admin@meifiscal.com', '$2b12 ...hash...', 'Administrador', 'MEI Fiscal', true);

Crie a estrutura de pastas:
mkdir -p mei-fiscal/backend/app/routers
mkdir -p mei-fiscal/frontend/src/{components,pages,context}
mkdir -p mei-fiscal/database
Copie cada arquivo para seu respectivo local
Inicialize o Git:
cd mei-fiscal
git init
git add .
git commit -m "Initial commit: MEI Fiscal System v1.0"
Crie repositório no GitHub/GitLab e envie:
git remote add origin https://github.com/SEU-USUARIO/mei-fiscal.git
git branch -M main
git push -u origin main
Para rodar localmente:
cp .env.example .env
docker-compose up -d

plain
Copy

Este arquivo TXT contém **todo o código do sistema MEI Fiscal** organizado por seções. Você pode:

1. **Salvar este conteúdo** em um arquivo `mei-fiscal-completo.txt`
2. **Usar como referência** para copiar cada arquivo individualmente
3. **Criar um script** para extrair automaticamente cada seção em seu arquivo correspondente

Para extrair os arquivos automaticamente, você pode usar este comando Python:

```python
# salvar como extract.py e rodar: python extract.py
import re
import os

with open('mei-fiscal-completo.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Padrão para encontrar arquivos
pattern = r'={40,}\nARQUIVO: (.+?)\n={40,}\n(.*?)(?={40,}|\Z)'

matches = re.findall(pattern, content, re.DOTALL)

for filepath, filecontent in matches:
    filepath = filepath.strip()
    # Cria diretórios se necessário
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(filecontent.strip())
    
    print(f'✓ Criado: {filepath}')

print('\n✅ Todos os arquivos extraídos com sucesso!')