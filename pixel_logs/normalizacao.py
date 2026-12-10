import re
import unicodedata


def normalizar(texto: str) -> str:

    """Padroniza a pergunta para que as variações da escrita sejam contadas juntas."""
    texto = unicodedata.normalize("NFKD", texto.lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))  # remove acentos
    texto = re.sub(r"[^a-z0-9\s]", " ", texto)
    return " ".join(texto.split())