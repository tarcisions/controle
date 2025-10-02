
# Sistema de Controle de Máquinas

Sistema web desenvolvido em Python com Django para controlar o uso de máquinas (VMs) por colegas de trabalho.

## Funcionalidades

- 📋 **Lista de Máquinas**: Visualize todas as máquinas e seus status (Disponível/Em uso)
- ✅ **Registrar Uso**: Inicie o uso de uma máquina com validação de disponibilidade
- ⏹️ **Finalizar Uso**: Encerre o uso de uma máquina
- 📊 **Histórico**: Consulte o histórico completo de uso com filtro por data

## Tecnologias

- Python 3.11
- Django 5.2.7
- SQLite (banco de dados)
- Bootstrap 5 (interface)
- Gunicorn (servidor de produção)

## Como Rodar Localmente

### Pré-requisitos

- Python 3.11 ou superior instalado
- pip (gerenciador de pacotes Python)

### 1. Clonar ou Baixar o Projeto

Se você tem o arquivo ZIP do projeto, extraia-o em uma pasta de sua preferência.

### 2. Criar Ambiente Virtual

No terminal, dentro da pasta do projeto, execute:

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Você verá `(.venv)` no início da linha do terminal quando o ambiente estiver ativado.

### 3. Instalar Dependências

Com o ambiente virtual ativado:

```bash
pip install -r requirements.txt
```

### 4. Configurar o Banco de Dados

Execute as migrations para criar o banco de dados:

```bash
python manage.py migrate
```

### 5. Criar Dados Iniciais

Carregue as máquinas de exemplo:

```bash
python manage.py loaddata initial_machines
```

Isso criará 3 máquinas de exemplo:
- VM-01 (Servidor de desenvolvimento principal)
- VM-02 (Servidor de testes e homologação)
- VM-03 (Servidor para projetos experimentais)

### 6. (Opcional) Criar Superusuário

Para acessar o painel administrativo em `/admin/`:

```bash
python manage.py createsuperuser
```

### 7. Iniciar o Servidor

```bash
python manage.py runserver
```

O sistema estará disponível em: **http://127.0.0.1:8000/**

Para parar o servidor, pressione `CTRL+C` no terminal.

### 8. Desativar o Ambiente Virtual

Quando terminar de usar o sistema:

```bash
deactivate
```

## Como Fazer Deploy no Replit

### Opção 1: Deploy Automático (Recomendado)

1. Acesse [Replit](https://replit.com)
2. Faça login na sua conta
3. Clique em "Create Repl"
4. Selecione "Import from GitHub" ou faça upload do projeto
5. O Replit detectará automaticamente que é um projeto Django
6. Clique em "Run" - o Replit já está configurado para rodar o servidor

### Opção 2: Deploy Manual

Se você já tem o projeto no Replit:

1. **Instalar Dependências**: O Replit instalará automaticamente baseado no `requirements.txt`

2. **Executar Migrations**:
   - Abra o Shell no Replit
   - Execute: `python manage.py migrate`

3. **Carregar Dados Iniciais**:
   - No Shell: `python manage.py loaddata initial_machines`

4. **Iniciar o Servidor**:
   - Clique no botão "Run"
   - Ou no Shell: `python manage.py runserver 0.0.0.0:5000`

5. **Acessar o Sistema**:
   - O Replit fornecerá uma URL pública automaticamente
   - Formato: `https://seu-projeto.seu-usuario.repl.co`

### Configurações de Deploy no Replit

O projeto já está configurado com:

- **Workflow de Run**: Executa `python manage.py runserver 0.0.0.0:5000`
- **Porta**: 5000 (mapeada automaticamente para 80/443)
- **CSRF**: Configurado para aceitar domínios `*.replit.dev` e `*.repl.co`
- **ALLOWED_HOSTS**: Aceita todos os hosts (configurado para ambiente de desenvolvimento)

### Variáveis de Ambiente (Produção)

Para um ambiente de produção real, recomenda-se:

1. No Replit, vá em "Secrets" (ícone de cadeado)
2. Adicione as seguintes variáveis:
   - `SECRET_KEY`: Uma chave secreta única
   - `DEBUG`: `False`

3. Atualize `settings.py` para usar essas variáveis:
```python
import os
SECRET_KEY = os.environ.get('SECRET_KEY', 'chave-padrao')
DEBUG = os.environ.get('DEBUG', 'True') == 'True'
```

## Estrutura do Projeto

```
vmcontrol/
├── vmcontrol/          # Configurações do projeto
│   ├── settings.py     # Configurações principais
│   ├── urls.py         # Rotas principais
│   └── wsgi.py         # Configuração WSGI
├── machines/           # App de controle de máquinas
│   ├── models.py       # Modelos Machine e Usage
│   ├── views.py        # Views do sistema
│   ├── urls.py         # Rotas do app
│   ├── admin.py        # Configuração do admin
│   ├── templates/      # Templates HTML
│   └── fixtures/       # Dados iniciais
├── db.sqlite3          # Banco de dados SQLite
├── manage.py           # Gerenciador do Django
├── requirements.txt    # Dependências Python
└── README.md           # Este arquivo
```

## Uso do Sistema

### Registrar Uso de Máquina

1. Acesse "Registrar Uso" no menu
2. Digite seu nome
3. Selecione uma máquina disponível
4. Clique em "Registrar Uso"

O horário de início será registrado automaticamente.

### Finalizar Uso

1. Acesse "Finalizar Uso" no menu
2. Encontre sua máquina na lista
3. Clique em "Finalizar Uso"

O horário de término será registrado automaticamente.

### Consultar Histórico

1. Acesse "Histórico" no menu
2. (Opcional) Filtre por data específica
3. Visualize todos os usos finalizados com:
   - Data
   - Usuário
   - Máquina
   - Horários de início e término
   - Duração

## Painel Administrativo

Acesse `/admin/` para gerenciar:
- Máquinas (adicionar, editar, remover)
- Registros de uso
- Usuários do sistema

## Solução de Problemas

### Erro ao instalar dependências

Se encontrar erros ao executar `pip install -r requirements.txt`:
- Verifique se o Python 3.11+ está instalado: `python --version`
- Atualize o pip: `pip install --upgrade pip`

### Erro ao executar migrations

Se ocorrer erro ao executar `python manage.py migrate`:
- Verifique se está no diretório correto (onde está o arquivo `manage.py`)
- Certifique-se de que o ambiente virtual está ativado

### Porta já em uso

Se a porta 8000 já estiver em uso, especifique outra porta:
```bash
python manage.py runserver 8080
```

## Licença

Este projeto foi desenvolvido para uso interno.
