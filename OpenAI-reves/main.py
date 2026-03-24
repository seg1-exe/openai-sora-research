#!/usr/bin/env python3
import os
import sys
from pathlib import Path
from openai import OpenAI

SUPPORTED_EXTS = {
    ".m4a", ".mp3", ".wav", ".webm", ".mp4",
    ".mpeg", ".mpga", ".flac", ".ogg"
}
MAX_SIZE_MB = 25

def human_mb(num_bytes: int) -> float:
    return num_bytes / (1024 * 1024)

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 transcribe_batch.py /chemin/vers/dossier_audio")
        sys.exit(1)

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Erreur: la variable d'environnement OPENAI_API_KEY n'est pas définie.")
        print('Exemple: export OPENAI_API_KEY="ta_cle_api"')
        sys.exit(1)

    input_dir = Path(sys.argv[1]).expanduser().resolve()
    if not input_dir.exists() or not input_dir.is_dir():
        print(f"Erreur: dossier introuvable: {input_dir}")
        sys.exit(1)

    output_dir = input_dir / "transcriptions"
    output_dir.mkdir(exist_ok=True)

    client = OpenAI(api_key=api_key)

    audio_files = sorted(
        p for p in input_dir.iterdir()
        if p.is_file() and p.suffix.lower() in SUPPORTED_EXTS
    )

    if not audio_files:
        print(f"Aucun fichier audio trouvé dans {input_dir}")
        print(f"Formats acceptés: {', '.join(sorted(SUPPORTED_EXTS))}")
        sys.exit(1)

    print(f"{len(audio_files)} fichier(s) audio trouvé(s).")
    print(f"Sortie: {output_dir}\n")

    for i, audio_path in enumerate(audio_files, start=1):
        size_mb = human_mb(audio_path.stat().st_size)
        out_path = output_dir / f"{audio_path.stem}.txt"

        print(f"[{i}/{len(audio_files)}] {audio_path.name} ({size_mb:.2f} MB)")

        if size_mb > MAX_SIZE_MB:
            print("  -> ignoré: fichier > 25 MB")
            continue

        if out_path.exists():
            print(f"  -> déjà transcrit: {out_path.name}")
            continue

        try:
            with open(audio_path, "rb") as f:
                transcription = client.audio.transcriptions.create(
                    model="gpt-4o-transcribe",
                    file=f,
                    response_format="text",
                    prompt=(
                        "Transcription fidèle en français d'un mémo vocal racontant un rêve. "
                        "Conserver les images étranges, les noms propres éventuels, "
                        "la ponctuation naturelle et les hésitations utiles au sens."
                    ),
                )

            # Avec response_format="text", selon le SDK la réponse peut être une chaîne
            # ou un objet possédant .text. On gère les deux cas.
            if isinstance(transcription, str):
                text = transcription.strip()
            else:
                text = getattr(transcription, "text", str(transcription)).strip()

            out_path.write_text(text + "\n", encoding="utf-8")
            print(f"  -> OK: {out_path.name}")

        except Exception as e:
            print(f"  -> erreur: {e}")

    print("\nTerminé.")

if __name__ == "__main__":
    main()