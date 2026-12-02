"""Funzioni comuni del progetto HLT: normalizzazione, duplicati, etichette di HateXplain."""
import html
import re
from collections import Counter

# ---------------- Normalizzazione dei segnaposto ----------------
URL_RE = re.compile(r'\bhttps?\s*:\s*//\s*\S*|(?:https?://|www\.)\S+|(?i:<url>)|\bURL\b|\bhttps?\b')
PSEUDO_RE = re.compile(r'<?\b(PERSON|EMAIL|PHONE|MENTION)_\d+\b>?')
EMAIL_RE = re.compile(r'\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b')
USER_RE = re.compile(r'(?i:<user>)|@\w+')


def normalize_text(text):
    """Stesso segnaposto per la stessa cosa: <url>, <user>, <email>, <person>, <phone>."""
    t = html.unescape(text)
    t = URL_RE.sub(' <url> ', t)
    t = PSEUDO_RE.sub(lambda m: ' <user> ' if m.group(1) == 'MENTION'
                      else f' <{m.group(1).lower()}> ', t)
    t = EMAIL_RE.sub(' <email> ', t)          # prima delle menzioni
    t = USER_RE.sub(' <user> ', t)
    return re.sub(r'\s+', ' ', t).strip()


# ---------------- Chiave per i duplicati ----------------
MIN_CHARS = 5


def dedup_key(t):
    """Chiave per riconoscere lo stesso testo scritto in formati diversi."""
    k = t.lower()
    k = re.sub(r"['’`]", '', k)
    k = re.sub(r'[^\w<>]+', ' ', k)
    k = re.sub(r'\s+', ' ', k).strip()
    return re.sub(r'(<\w+>)(?: \1)+', r'\1', k)


def ha_contenuto(k, min_chars=MIN_CHARS):
    """Vero se, tolti segnaposto e spazi, restano almeno min_chars caratteri."""
    return len(re.sub(r'<\w+>', '', k).replace(' ', '')) >= min_chars


# ---------------- Etichette di HateXplain ----------------
HX_NAMES = ['hatespeech', 'normal', 'offensive']   # ordine delle classi in Hate-speech-CNERG/hatexplain


def etichette_hatexplain(voti, names=HX_NAMES):
    """Dai voti numerici di un post: maggioranza a 3 classi, label_A, label_B, unanimità di A."""
    nomi = [names[v] for v in voti]
    conta = Counter(nomi)
    n = len(nomi)
    n_hate, n_off, n_norm = conta['hatespeech'], conta['offensive'], conta['normal']
    classifica = conta.most_common()
    if len(classifica) == 1 or classifica[0][1] > classifica[1][1]:
        maj3 = classifica[0][0]
    else:
        maj3 = 'tie'
    return {'n_hate': n_hate, 'n_offensive': n_off, 'n_normal': n_norm,
            'maj3': maj3, 'label_A': int(n_hate * 2 > n), 'label_B': int((n_hate + n_off) * 2 > n),
            'unanime_A': n_hate in (0, n)}
