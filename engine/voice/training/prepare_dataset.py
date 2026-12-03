"""Prepare a licensed Hindi speech corpus for CurioMotion's Piper/VITS training path.

Input CSV: filename|transcript (UTF-8, no header).
Audio files are read from --source-audio-dir and converted to mono 22.05 kHz WAV.
The script does not download data and does not change source recordings.
"""
from __future__ import annotations
import argparse, csv, json, math, re
from math import gcd
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

def safe_id(index: int) -> str:
    return f"{index:06d}"

def normalize_audio(audio: np.ndarray) -> np.ndarray:
    audio = np.asarray(audio, dtype=np.float32)
    if audio.ndim == 2:
        audio = audio.mean(axis=1)
    if audio.ndim != 1 or audio.size == 0:
        raise ValueError("audio must be a non-empty mono or multi-channel array")
    if not np.isfinite(audio).all():
        raise ValueError("audio contains NaN or infinite samples")
    peak = float(np.max(np.abs(audio)))
    if peak > 1.0:
        audio = audio / peak
    audio = audio - float(np.mean(audio))
    peak = float(np.max(np.abs(audio)))
    if peak > 0.98:
        audio = audio * (0.98 / peak)
    return audio.astype(np.float32)

def convert_rate(audio: np.ndarray, source_rate: int, target_rate: int) -> np.ndarray:
    if source_rate == target_rate:
        return audio
    divisor = gcd(source_rate, target_rate)
    return resample_poly(audio, target_rate // divisor, source_rate // divisor).astype(np.float32)

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--metadata", required=True, type=Path, help="CSV: filename|Hindi transcript")
    parser.add_argument("--source-audio-dir", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--sample-rate", type=int, default=22050)
    parser.add_argument("--min-seconds", type=float, default=0.5)
    parser.add_argument("--max-seconds", type=float, default=15.0)
    parser.add_argument("--limit", type=int, default=0, help="Optional smoke-test limit; 0 means all rows")
    args = parser.parse_args()
    if not args.metadata.is_file():
        parser.error(f"metadata file not found: {args.metadata}")
    if not args.source_audio_dir.is_dir():
        parser.error(f"audio directory not found: {args.source_audio_dir}")
    if args.sample_rate not in (16000, 22050, 24000):
        parser.error("sample-rate must be 16000, 22050, or 24000")
    if args.min_seconds <= 0 or args.max_seconds <= args.min_seconds:
        parser.error("invalid duration bounds")
    rows, seen_text, seen_names = [], set(), set()
    with args.metadata.open("r", encoding="utf-8-sig", newline="") as handle:
        for line_no, row in enumerate(csv.reader(handle, delimiter="|"), start=1):
            if len(row) < 2:
                print(f"SKIP line {line_no}: expected filename|transcript"); continue
            filename, transcript = row[0].strip(), "|".join(row[1:]).strip()
            if not filename or not transcript or Path(filename).name != filename:
                print(f"SKIP line {line_no}: invalid filename or empty transcript"); continue
            if filename in seen_names:
                print(f"SKIP line {line_no}: duplicate filename {filename}"); continue
            normalized = re.sub(r"\\s+", " ", transcript).strip()
            key = normalized.casefold()
            if key in seen_text:
                print(f"SKIP line {line_no}: duplicate transcript"); continue
            seen_names.add(filename); seen_text.add(key); rows.append((filename, normalized))
            if args.limit and len(rows) >= args.limit: break
    output, kept, skipped, durations = args.output_dir, 0, 0, []
    wav_dir = output / "wavs"; wav_dir.mkdir(parents=True, exist_ok=True)
    with (output / "metadata.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="|", lineterminator="\\n")
        for filename, transcript in rows:
            source = args.source_audio_dir / filename
            if not source.is_file():
                skipped += 1; print(f"SKIP missing audio: {filename}"); continue
            try:
                audio, rate = sf.read(source, dtype="float32", always_2d=True)
                audio = convert_rate(normalize_audio(audio), int(rate), args.sample_rate)
                duration = len(audio) / args.sample_rate
                if not math.isfinite(duration) or not args.min_seconds <= duration <= args.max_seconds:
                    skipped += 1; print(f"SKIP duration {duration:.2f}s: {filename}"); continue
                output_id = safe_id(kept + 1)
                sf.write(wav_dir / f"{output_id}.wav", audio, args.sample_rate, subtype="PCM_16")
                writer.writerow([f"{output_id}.wav", transcript])
                durations.append(duration); kept += 1
            except Exception as exc:
                skipped += 1; print(f"SKIP unreadable {filename}: {exc}")
    if kept == 0:
        raise SystemExit("No usable utterances found; check audio paths and metadata format.")
    summary = {"utterances": kept, "skipped": skipped, "sample_rate": args.sample_rate,
        "duration_hours": round(sum(durations) / 3600, 3),
        "mean_utterance_seconds": round(float(np.mean(durations)), 3),
        "min_utterance_seconds": round(min(durations), 3),
        "max_utterance_seconds": round(max(durations), 3),
        "format": "Piper LJSpeech-style filename|transcript"}
    (output / "dataset_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
