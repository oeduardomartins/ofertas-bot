"""Configuracao lida do arquivo .env (nunca coloque segredos no codigo)."""
import os

from dotenv import load_dotenv

load_dotenv()

ML_ACCESS_TOKEN = os.getenv("ML_ACCESS_TOKEN", "")
ML_CLIENT_ID = os.getenv("ML_CLIENT_ID", "")
ML_CLIENT_SECRET = os.getenv("ML_CLIENT_SECRET", "")
ML_AFILIADO_ID = os.getenv("ML_AFILIADO_ID", "")
WA_TOKEN = os.getenv("WA_TOKEN", "")
WA_PHONE_NUMBER_ID = os.getenv("WA_PHONE_NUMBER_ID", "")
WA_DESTINOS = [d.strip() for d in os.getenv("WA_DESTINOS", "").split(",") if d.strip()]
TG_BOT_TOKEN = os.getenv("TG_BOT_TOKEN", "")
TG_DESTINOS = [d.strip() for d in os.getenv("TG_DESTINOS", "").split(",") if d.strip()]
# Canal de envio: "telegram" (padrao ate o numero do WhatsApp ser ativado) ou "whatsapp"
CANAL = os.getenv("CANAL", "telegram").strip().lower()
DESCONTO_MINIMO = float(os.getenv("DESCONTO_MINIMO", "20") or 20)
DRY_RUN = os.getenv("DRY_RUN", "0").strip().lower() in ("1", "true", "yes", "sim")
