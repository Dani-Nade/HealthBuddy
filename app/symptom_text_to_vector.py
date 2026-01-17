import numpy as np
import difflib
import re
import unicodedata

SYMPTOM_MAP = {
    "fever": 101,
    "headache": 305,
    "cough": 502,
    "fatigue": 220,
    "nausea": 355,
    "sore throat": 410,
    "shortness of breath": 612,
    "chest pain": 740,
    "vomiting": 356,
    "diarrhea": 357,
    "dizziness": 430,
    "back pain": 520,
    "rash": 690,
    "chills": 108,
    "runny nose": 415,
    "sneezing": 418,
    "muscle pain": 525,
    "joint pain": 530,
    "abdominal pain": 600,
    "urinary frequency": 800,
    "burning urination": 804,
    "swelling": 560,
    "weight loss": 260,
    "weight gain": 261,
    "palpitations": 750,
    "anxiety": 900,
    "depression": 901,
    "insomnia": 902,
    "bleeding": 770,
    "bruising": 771
}

SYNONYMS = {
    "pyrexia": "fever",
    "migraine": "headache",
    "tiredness": "fatigue",
    "queasiness": "nausea",
    "sorethroat": "sore throat",
    "sob": "shortness of breath",
    "dyspnea": "shortness of breath",
    "chestpain": "chest pain",
    "throwing up": "vomiting",
    "loose stools": "diarrhea",
    "lightheadedness": "dizziness",
    "itchy rash": "rash",
    "runny nose": "runny nose",
    "myalgia": "muscle pain",
    "arthralgia": "joint pain",
    "body aches": "muscle pain",
    "throat pain": "sore throat",
    "stomach ache": "abdominal pain",
    "belly pain": "abdominal pain",
    "breathlessness": "shortness of breath",
    "short breath": "shortness of breath",
    "urination burning": "burning urination",
    "backache": "back pain",
    "back ache": "back pain",
    "head ache": "headache",
    "feverish": "fever",
}

CANON = set(SYMPTOM_MAP.keys())

def _basic_clean(s: str) -> str:
    s = s.lower().strip()
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("-", " ").replace("_", " ")
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def normalize_token(tok: str) -> str:
    t = _basic_clean(tok)
    # remove common modifiers
    STOP = {"severe", "mild", "high", "low", "very", "slight", "acute", "chronic"}
    t = " ".join([w for w in t.split() if w not in STOP])
    # direct synonym mapping (normalize key)
    syn_key = t
    if syn_key in SYNONYMS:
        t = SYNONYMS[syn_key]
    if t in CANON:
        return t
    # fuzzy match to canonical keys (slightly lower cutoff to catch variants)
    match = difflib.get_close_matches(t, list(CANON), n=1, cutoff=0.8)
    return match[0] if match else t

def extract_symptoms(text: str) -> list[str]:
    if not text:
        return []
    t = _basic_clean(text)
    parts = [p.strip() for p in re.split(r",|;| and ", t) if p.strip()]
    out = []
    # direct contains checks on cleaned text
    for name in CANON:
        if name in t:
            out.append(name)
    # token normalization matches
    for p in parts:
        n = normalize_token(p)
        if n in CANON:
            out.append(n)
    return sorted(set(out))

def symptoms_to_vector(text: str, dim: int = 1300) -> np.ndarray:
    vec = np.zeros(dim, dtype=np.float32)
    for name in extract_symptoms(text):
        idx = SYMPTOM_MAP.get(name)
        if idx is not None and 0 <= idx < dim:
            vec[idx] = 1
    return vec
