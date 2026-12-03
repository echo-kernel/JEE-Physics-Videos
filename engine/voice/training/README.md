# CurioMotion Professional Hindi Voice Training

This folder is the reproducible data-preparation layer for the original CurioMotion Hindi male voice. The current DSP synthesizer remains a research baseline; it is not the production voice.

## Model path

Use the Open Home Foundation's Piper VITS training stack (OHF-voice/piper1-gpl) as the first trainable neural acoustic model/vocoder path. It is open source and can export an ONNX voice for local inference. CurioMotion will own its text normalization, Hindi phoneme front end, voice configuration, evaluation set, and runtime integration. This is a practical first neural milestone, not a claim that the current code is already a new foundation model.

Training reference: https://github.com/OHF-voice/piper1-gpl
Training guide: https://github.com/rhasspy/piper/blob/master/TRAINING.md

## Data policy — mandatory

- Only use recordings whose exact dataset license explicitly permits the intended training and deployment.
- Preserve the dataset card, original license, attribution, source URL, and download date with the training run.
- Do not use scraped YouTube recordings, private recordings, or a recognizable person's voice without documented permission.
- A public download link alone is not proof of a training license.
- The IISc SYSPIN Hindi Male corpus is a promising 40-hour candidate, but its specific download/use terms must be checked and recorded before use. Do not start a run until that check is complete.
- Never commit raw audio, transcripts containing personal data, checkpoints, or exported voice models to this source repository.

## Prepare a corpus

Expected source metadata: UTF-8 CSV with no header and two fields:

    filename.wav|यहाँ हिंदी वाक्य है।

Audio files must be in one source folder. Install preparation dependencies:

    python -m pip install -r engine/voice/training/requirements.txt

Prepare a small smoke-test subset first:

    python engine/voice/training/prepare_dataset.py --metadata /data/source/metadata.csv --source-audio-dir /data/source/wav --output-dir /kaggle/working/curiomotion_hindi --limit 100

Then prepare the full corpus (omit --limit):

    python engine/voice/training/prepare_dataset.py --metadata /data/source/metadata.csv --source-audio-dir /data/source/wav --output-dir /kaggle/working/curiomotion_hindi

The script creates metadata.csv, wavs/, and dataset_summary.json at 22.05 kHz mono by default. It checks missing files, duplicate filenames/text, duration bounds, and invalid audio. Review rejected rows and listen to a random sample before training.

## Neural training stages

1. Confirm license and preserve its evidence in the run's private dataset folder.
2. Prepare and manually audit a small subset.
3. Confirm Hindi phonemization quality with espeak-ng on representative Hindi and science vocabulary. If the Hindi phoneme output is wrong, stop; do not train on bad phonemes.
4. Split speakers and utterances deterministically into train/validation/test. This first voice target is one male speaker; do not mix speakers in a single-speaker model.
5. Run Piper VITS training on a Kaggle GPU with a pinned training environment. Start with a short smoke run, inspect loss curves, and generate validation samples.
6. Train longer only after native Hindi listeners approve pronunciation and intelligibility.
7. Export ONNX, package model/config, and run blind listening tests against the current fallback.
8. Integrate only after the quality gate passes. Keep the current fallback until then.

## Quality gate

- No clipped or corrupt audio; no duplicate train/test text leakage.
- Correct Hindi pronunciation, including aspirated consonants, retroflex/dental distinctions, nasalization, schwa deletion, and conjuncts.
- Clear English science terms and numbers in Hindi lessons.
- Natural phrase breaks, question intonation, emphasis, and consistent speaking rate.
- Native-listener intelligibility and naturalness ratings on held-out sentences.
- No production switch based only on training loss or a single generated sample.

## Current status

- [x] Dataset preparation script and documented input format.
- [ ] Verify SYSPIN corpus license and download terms.
- [ ] Acquire approved audio and metadata.
- [ ] Run data audit and Hindi phonemizer audit.
- [ ] Kaggle GPU smoke training.
- [ ] Full VITS training and ONNX export.
- [ ] Native-listener quality review.
- [ ] CurioMotion runtime integration.

No audio has been downloaded or trained in this repository change. No video render or YouTube upload is triggered by this pipeline.
