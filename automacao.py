# ============================================================
# CONFIGURAÇÕES
# ============================================================
from dotenv import load_dotenv
import os

load_dotenv()


IMAGENS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}   

DOCUMENTOS = {".pdf", ".doc", ".docx", ".odt", ".rtf", ".xls", ".xlsx", ".ods", ".ppt", ".pptx", ".odp", ".xml", ".yaml", ".yml"}

PASTA_MONITORADA = os.getenv("PASTA_MONITORADA")

PASTA_DESTINO = [os.getenv("PASTA_DESTINO_IMAGENS"),
                os.getenv("PASTA_DESTINO_DOCUMENTOS")]

HOARIO_LIMPEZA = os.getenv("HORARIO_LIMPEZA", "11:50")

LOG_FILE = os.getenv("LOG_FILE", "autmoacao.log")

IGNORAR = {".tmp", ".crdownload", ".part", ".partial", ".download"}

# ============================================================
# LOGGING
# ============================================================
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

# ============================================================
# FUNÇÕES
# ============================================================
import time
from pathlib import Path

def esperar_arquivo_completo(caminho, intervalo=1, tentativas=10):
    
    tamanho_anterior = -1

    for _ in range(tentativas):
        try:
            
            tamanho_atual = Path(caminho).stat().st_size

        except FileNotFoundError:
            
            return False

        if tamanho_atual == tamanho_anterior:
            return True

        tamanho_anterior = tamanho_atual
        time.sleep(intervalo)

    return False


def limpar_pastas():
    
    for pasta in PASTA_DESTINO:
        for arquivo in Path(str(pasta)).iterdir():
            if arquivo.is_file():
                
                try:

                    arquivo.unlink()
                    logging.info(f"Deletado: {arquivo.name}")

                except Exception as e:

                    logging.error(f"Erro ao deletar {arquivo.name}: {e}")


# ============================================================
# HANDLER
# ============================================================
from watchdog.events import FileSystemEventHandler
import shutil
import threading

class DHandler(FileSystemEventHandler):
    
    def on_created(self, event):
        if event.is_directory: return
        origem = Path(str(event.src_path))
        logging.debug(f"Criado: {origem}")
        threading.Thread(target=self.mover, args=(origem,), daemon=True).start()        

    def on_moved(self, event):
        if event.is_directory: return
        origem = Path(str(event.dest_path))
        logging.debug(f"Renomeado para: {origem}")
        threading.Thread(target=self.mover, args=(origem,), daemon=True).start()
    
    def mover(self, origem):
        extensao = origem.suffix.lower()

        if extensao in IGNORAR:
            logging.debug(f"Ignorado: {origem.name}")
            return

        if extensao in IMAGENS:
            try:
                esperar_arquivo_completo(origem)
                destino = Path(str(PASTA_DESTINO[0])) / origem.name
                shutil.move(origem, destino)
                logging.info(f"Imagem movida: {origem} --> {destino}")
            except FileNotFoundError:
                logging.warning(f"Arquivo sumiu antes de mover: {origem.name}")
            except PermissionError:
                logging.error(f"Sem permissão para mover: {origem.name}")

        elif extensao in DOCUMENTOS:
            try:
                esperar_arquivo_completo(origem)
                destino = Path(str(PASTA_DESTINO)[1]) / origem.name
                shutil.move(origem, destino)
                logging.info(f"Documento movido: {origem} --> {destino}")
            except FileNotFoundError:
                logging.warning(f"Arquivo sumiu antes de mover: {origem.name}")
            except PermissionError:
                logging.error(f"Sem permissão para mover: {origem.name}")

# ============================================================
# OBSERVER
# ============================================================
from watchdog.observers import Observer
from time import sleep as sl
import schedule


if __name__ == "__main__":
    
    schedule.every().day.at("11:50").do(limpar_pastas)

    observer = Observer()
    observer.schedule(DHandler(), path=str(PASTA_MONITORADA), recursive=True)
    observer.start()
    logging.info(f"Monitorando: {PASTA_MONITORADA}")


    try:
        
        while True:
            
            schedule.run_pending()
            sl(1)

    except KeyboardInterrupt:
        
        logging.info("Serviço encerrado pelo usuário.")

    finally:
        
        observer.stop()
        observer.join()

