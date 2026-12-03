"""Initial Hindi vowel/formant reference table for the Voice Lab.

Values are broad starting estimates, not a complete Hindi phonetic model.
They must be validated against native-speaker recordings before production use.
"""
VOWELS = {
    "अ": {"ipa": "ə", "formants": (500, 1500, 2500)},
    "आ": {"ipa": "aː", "formants": (800, 1200, 2500)},
    "इ": {"ipa": "ɪ", "formants": (350, 2000, 2800)},
    "ई": {"ipa": "iː", "formants": (300, 2300, 3000)},
    "उ": {"ipa": "ʊ", "formants": (400, 1000, 2400)},
    "ऊ": {"ipa": "uː", "formants": (300, 900, 2200)},
    "ए": {"ipa": "eː", "formants": (450, 1900, 2600)},
    "ऐ": {"ipa": "ɛː", "formants": (600, 1800, 2500)},
    "ओ": {"ipa": "oː", "formants": (500, 1000, 2400)},
    "औ": {"ipa": "ɔː", "formants": (650, 1000, 2400)},
}
