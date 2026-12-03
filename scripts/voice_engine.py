"""Shared helpers for the CurioMotion synthetic voice (Indic Parler-TTS).

The voice is NOT a clone of any person. It is described in words
(voice/voice_config.json) and fixed with a random seed, so every video
sounds the same.
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_FILE = ROOT / "voice" / "voice_config.json"
MODEL_NAME = "ai4bharat/indic-parler-tts"


def load_config():
    return json.loads(CONFIG_FILE.read_text(encoding="utf-8"))


def split_long(text, limit=200):
    """Short chunks keep Parler-TTS stable. Split on Hindi/English sentence ends."""
    sentences = re.split(r"(?<=[।\.\?\!])\s+", text.strip())
    chunks, current = [], ""
    for sentence in sentences:
        if len(current) + len(sentence) + 1 <= limit:
            current = f"{current} {sentence}".strip()
        else:
            if current:
                chunks.append(current)
            current = sentence
    if current:
        chunks.append(current)
    return chunks


class VoiceEngine:
    """Loads Indic Parler-TTS once. Needs a GPU for practical speed."""

    def __init__(self):
        import torch
        from parler_tts import ParlerTTSForConditionalGeneration
        from transformers import AutoTokenizer

        self.torch = torch
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        if self.device == "cpu":
            print("WARNING: no GPU found. Parler-TTS on CPU is extremely slow.", flush=True)
        print(f"Loading {MODEL_NAME} on {self.device}...", flush=True)
        self.model = ParlerTTSForConditionalGeneration.from_pretrained(MODEL_NAME).to(self.device)
        self.tok = AutoTokenizer.from_pretrained(MODEL_NAME)
        self.desc_tok = AutoTokenizer.from_pretrained(self.model.config.text_encoder._name_or_path)
        self.sample_rate = self.model.config.sampling_rate

    def speak(self, text, description, seed):
        import numpy as np

        torch = self.torch
        desc = self.desc_tok(description, return_tensors="pt").to(self.device)
        prompt = self.tok(text, return_tensors="pt").to(self.device)
        torch.manual_seed(seed)  # same seed + same description = same voice
        if self.device == "cuda":
            torch.cuda.manual_seed_all(seed)
        with torch.no_grad():
            generation = self.model.generate(
                input_ids=desc.input_ids,
                attention_mask=desc.attention_mask,
                prompt_input_ids=prompt.input_ids,
                prompt_attention_mask=prompt.attention_mask,
            )
        return generation.cpu().numpy().squeeze().astype(np.float32)

    def speak_section(self, text, description, seed, pause=0.25):
        import numpy as np

        silence = np.zeros(int(self.sample_rate * pause), dtype=np.float32)
        parts = []
        for chunk in split_long(text):
            parts.append(self.speak(chunk, description, seed))
            parts.append(silence)
        return np.concatenate(parts[:-1])
