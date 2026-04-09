# 📂 Auto-Transfere

Script Python que monitora a pasta **Downloads** e move automaticamente arquivos para pastas organizadas por tipo — imagens e documentos.

---

## ✨ Funcionalidades

- Monitora a pasta Downloads em tempo real (incluindo subpastas)
- Move imagens e documentos automaticamente para pastas de destino
- Detecta arquivos renomeados (ex: downloads do WhatsApp)
- Aguarda o arquivo estar completo antes de mover
- Ignora arquivos temporários (`.tmp`, `.crdownload`, etc.)
- Limpeza automática das pastas de destino em horário agendado
- Logs com data e hora salvos em arquivo

---

## 🗂️ Estrutura do projeto

```
auto-transfe/
├── automacao.py      # Script principal
├── .env              # Configurações do ambiente (não sobe no Git)
├── .env.example      # Modelo do .env para referência
├── .gitignore
├── automacao.log     # Gerado automaticamente ao rodar
└── README.md
```

---

## ⚙️ Configuração

### 1. Clone o repositório

```bash
git clone https://github.com/GuOffL/auto-transfe.git
cd auto-transfe
```

### 2. Crie o ambiente virtual e instale as dependências

```bash
python -m venv .venv
.venv\Scripts\activate
pip install watchdog python-dotenv schedule
```

### 3. Configure o `.env`

Copie o arquivo de exemplo e edite com seus caminhos:

```bash
copy .env.example .env
```

```env
PASTA_MONITORADA=C:\Users\seu_usuario\Downloads
PASTA_DESTINO_IMAGENS=C:\Users\seu_usuario\Pictures\seu_diretorio
PASTA_DESTINO_DOCUMENTOS=C:\Users\seu_usuario\Documents\seu_diretorio
HORARIO_LIMPEZA=23:00
LOG_FILE=automacao.log
```

### 4. Execute

```bash
python automacao.py
```

---

## 📋 Tipos de arquivo suportados

| Categoria   | Extensões |
|-------------|-----------|
| Imagens     | `.jpg` `.jpeg` `.png` `.gif` `.webp` |
| Documentos  | `.pdf` `.doc` `.docx` `.odt` `.rtf` `.xls` `.xlsx` `.ods` `.ppt` `.pptx` `.odp` `.xml` `.yaml` `.yml` |
| Ignorados   | `.tmp` `.crdownload` `.part` `.partial` `.download` |

---

## 📄 Logs

Os logs são salvos no arquivo definido em `LOG_FILE` (padrão: `automacao.log`) e também exibidos no terminal:

```
2026-03-26 10:45:01 [INFO] Monitorando: C:\Users\seu_usuario\Downloads
2026-03-26 10:45:10 [INFO] Imagem movida: Downloads\foto.jpg --> Pictures\seu_diretorio\foto.jpg
2026-03-26 23:00:00 [INFO] Limpeza concluída.
```

---

## 🔒 Segurança

O arquivo `.env` contém caminhos pessoais e **não deve ser enviado ao GitHub**. Ele já está listado no `.gitignore`.

---

## 📦 Dependências

- [watchdog](https://pypi.org/project/watchdog/) — monitoramento de diretórios
- [python-dotenv](https://pypi.org/project/python-dotenv/) — variáveis de ambiente
- [schedule](https://pypi.org/project/schedule/) — agendamento de tarefas