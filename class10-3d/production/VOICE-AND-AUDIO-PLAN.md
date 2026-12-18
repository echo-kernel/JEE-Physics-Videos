# Narration and audio production plan — Class 10 Science

Status: voice is a required production track. No generated voice has been approved yet; no paid voice service is required by this plan.

## Voice direction

- Language: natural Hindi narration, with familiar English scientific terms only where they improve clarity.
- Voice: adult male educator; calm, confident, warm and conversational.
- Delivery: explain to a Class 10 student, not a newsreader or dramatic trailer voice.
- Pace: moderate; leave short pauses before key observations, equations and definitions.
- Pronunciation: explicitly check "मैग्नीशियम", "ऑक्सीजन", "मैग्नीशियम ऑक्साइड", "अभिक्रिया", "उत्पाद" and chemical symbols.
- Consistency: one selected voice identity and stable speaking style across every chapter.
- Do not clone a real person's voice without permission.

## Free TTS candidates to benchmark

### Primary candidate: Mithi v2 Flash
- Model: https://huggingface.co/Oomni/mithi-v2-flash
- Hindi supported; five built-in male voices (Satvik, Anirban, Nakul, Vasant, Siddhant).
- Model card lists 99.1M parameters, approximately 199 MB, 24 kHz mono output and Apache-2.0 licensing.
- Benchmark all five male voices on the same short Hindi test script. Select by listening, not by model-card claims.

### Alternative: IndicF5
- Model: https://github.com/AI4Bharat/IndicF5
- Supports Hindi and other Indian languages. It uses a reference audio clip plus its transcript to guide speech generation.
- More involved setup; benchmark only if Mithi does not meet the naturalness and pronunciation requirements.
- Check the current model-card terms and access requirements before production use.

### Small-device fallback: Mithi Tiny
- Model: https://huggingface.co/Oomni/mithi-tiny
- Under 10 MB weights, Hindi support, male Satvik voice, Apache-2.0 per model card.
- Use only if the larger model is impractical; small size alone does not establish better voice quality.

## Benchmark protocol

Create one identical 20–30 second sample in each candidate voice. It must include:
1. conversational Hindi explanation;
2. scientific vocabulary;
3. the balanced equation spoken clearly;
4. a question followed by a natural pause.

Review:
- naturalness and human-like prosody;
- Hindi pronunciation and code-switching;
- pacing, pauses and sentence endings;
- robotic artefacts, clipping and unwanted noise;
- consistency across repeated generations.

Keep the generated sample files, model/version, exact input text, settings and licence attribution with the project. Do not call a voice "natural" or "human-like" until a person has listened to the actual output.

## Draft narration sample — magnesium combustion

"आज हम देखेंगे कि मैग्नीशियम रिबन को ऑक्सीजन में जलाने पर क्या होता है। मैग्नीशियम एक चमकदार, चाँदी जैसी धातु है। जब इसे पर्याप्त गर्म किया जाता है, तो यह तेज़ सफ़ेद रोशनी के साथ जलता है। इस अभिक्रिया में ऑक्सीजन के साथ मिलकर सफ़ेद ठोस पदार्थ, मैग्नीशियम ऑक्साइड, बनता है। इस अभिक्रिया का संतुलित समीकरण है: दो मैग्नीशियम, प्लस ऑक्सीजन, मिलकर दो मैग्नीशियम ऑक्साइड बनाते हैं।"

Scientific note: use "जलता है" and "सफ़ेद ठोस पदार्थ/चूर्ण बनता है"; do not describe MgO as a gas or as isolated molecules in the experiment footage.

## Audio-to-picture workflow

1. Finalise the scientifically checked Hindi script before synthesis.
2. Generate narration in short paragraph/shot-sized clips, not one long file.
3. Listen to every clip and correct pronunciation or awkward prosody before editing.
4. Build a timing sheet with clip start/end, shot ID and on-screen concept.
5. Edit picture to the approved narration; use restrained background music and sound effects below speech.
6. Keep dialogue intelligible; duck music under narration and avoid masking scientific terms.
7. Export a clean voice stem and a final mixed audio track separately.

## Acceptance gate

No chapter is ready for final render until the narration is listened to and approved, pronunciation is correct, audio is free of obvious artefacts, and the voice timing matches the storyboard.

## Resource constraint

GitHub Actions CPU runners may be too slow or memory-constrained for practical TTS generation. Do not assume Blender's runner can also synthesize long narration efficiently. First benchmark a short sample on a suitable free runtime; do not start a long audio-generation job without checking runtime, memory and storage limits.
