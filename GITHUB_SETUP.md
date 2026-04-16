# 📤 Guia: Como Subir Projeto no GitHub

## ✅ PASSO 1: Instalar Git

### Windows
1. Acesse: https://git-scm.com/download/win
2. Baixe a versão mais recente
3. Execute o instalador (clique "Next" em tudo)
4. Restart seu computador (importante!)
5. Verifique: Abra PowerShell e digite `git --version`

### macOS
```bash
brew install git
```

### Linux
```bash
sudo apt-get install git
```

---

## ✅ PASSO 2: Configurar Git Globalmente

Após instalar Git, execute APENAS UMA VEZ:

```bash
git config --global user.name "Seu Nome Completo"
git config --global user.email "seu@email.com"
```

**Exemplo:**
```bash
git config --global user.name "Kaio Souza"
git config --global user.email "kaio.souza3020@gmail.com"
```

---

## ✅ PASSO 3: Criar Repositório no GitHub

1. Acesse: https://github.com/new
2. Preencha:
   - **Repository name**: `quickfix` (ou nome que preferir)
   - **Description**: "Sistema de Anamnese TI com orçamentos personalizados"
   - **Public** ou **Private** (escolher um)
   - **NÃO** marque "Add a README" (já temos um)
3. Clique: **Create repository**
4. **COPIE** a URL que aparecer (algo como: `https://github.com/seu-usuario/quickfix.git`)

---

## ✅ PASSO 4: Executar Comandos Git

Abra PowerShell **na pasta do projeto** e execute em ordem:

### 4.1 - Inicializar repositório
```powershell
git init
git branch -M main
```

### 4.2 - Adicionar todos os arquivos
```powershell
git add .
```

**Verificar** o que foi adicionado:
```powershell
git status
```

### 4.3 - Fazer primeiro commit
```powershell
git commit -m "Initial commit: Quick Fix - Sistema de Anamnese TI"
```

### 4.4 - Adicionar remote do GitHub
```powershell
git remote add origin https://github.com/SEU-USUARIO/quickfix.git
```

Substitua `SEU-USUARIO` e `quickfix` pelos seus valores!

### 4.5 - Fazer push (enviar para GitHub)
```powershell
git branch -M main
git push -u origin main
```

**Vai pedir seu GitHub username e password/token:**
- Username: seu usuário do GitHub
- Password: Token (criar em: https://github.com/settings/tokens)

---

## 🔑 PASSO 5: Criar Token de Acesso (Importante!)

Se pedir "password", use um **Personal Access Token**:

1. Acesse: https://github.com/settings/tokens
2. Clique: **Generate new token (classic)**
3. Name: `quickfix-push`
4. Marque: `repo` (acesso completo)
5. Marque: `workflow` (se usar CI/CD)
6. Clique: **Generate token**
7. **COPIE** o token gerado (é mostrado só uma vez!)
8. Use esse token como "password" no passo 4.5

---

## ✅ PRONTO!

Seu repositório está no GitHub! 

**Verificar:**
1. Acesse: `https://github.com/seu-usuario/quickfix`
2. Veja seus arquivos lá!

---

## 📝 Próximos Commits (usar depois)

Para fazer commits futuros:

```bash
git add .
git commit -m "Descrição da mudança"
git push origin main
```

**Exemplos de mensagens boas:**
- `git commit -m "Fix: corrigir erro na página de profissionais"`
- `git commit -m "Feature: adicionar sistema de notificações"`
- `git commit -m "Refactor: melhorar performance do dashboard"`

---

## 🚀 Configurar CI/CD (Opcional)

Se quiser que o projeto rode automaticamente quando fazer push:

1. Crie pasta: `.github/workflows/`
2. Crie arquivo: `.github/workflows/test.yml`
3. Coloque conteúdo do arquivo `django-ci.yml` (ver abaixo)

```yaml
name: Django CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: 3.11
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    - name: Run Django checks
      run: python manage.py check
```

---

## ❓ Dúvidas Comuns

**P: Posso mudar o repositório de privado para público?**
R: Sim! Em `Settings` > `Change repository visibility`

**P: Como faço clone do meu repositório em outro PC?**
R: 
```bash
git clone https://github.com/seu-usuario/quickfix.git
cd quickfix
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

**P: Cometi erro no último commit, como desfaço?**
R:
```bash
git reset --soft HEAD~1
git reset HEAD <arquivo>
```

---

**Sucesso no GitHub! 🚀**
