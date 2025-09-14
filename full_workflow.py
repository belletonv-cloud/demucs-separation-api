import sys
import os
import subprocess

def download_youtube_audio(url, output_dir="downloads"):
    os.makedirs(output_dir, exist_ok=True)
    command = [
        sys.executable, '-m', 'yt_dlp',
        '-x', '--audio-format', 'wav',
        '-o', os.path.join(output_dir, '%(title)s.%(ext)s'),
        url
    ]
    print(f"Downloading audio from: {url}")
    subprocess.run(command, check=True)
    print(f"Audio downloaded to: {output_dir}")
    # Find the downloaded file
    for file in os.listdir(output_dir):
        if file.endswith('.wav'):
            return os.path.join(output_dir, file)
    return None

def separate_audio_demucs(audio_path, output_dir="separated"):
    os.makedirs(output_dir, exist_ok=True)
    command = [
        'demucs',
        audio_path,
        '-o', output_dir
    ]
    print(f"Separating instruments for: {audio_path}")
    subprocess.run(command, check=True)
    print(f"Separated stems saved in: {output_dir}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        url = input("Entrez l'URL YouTube : ").strip()
        if not url:
            print("Aucune URL fournie. Fin du script.")
            sys.exit(1)
    else:
        url = sys.argv[1]
    audio_file = download_youtube_audio(url)
    if audio_file:
        separate_audio_demucs(audio_file)
    else:
        print("Audio file not found after download.")
        sys.exit(2)
