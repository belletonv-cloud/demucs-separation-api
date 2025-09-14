from flask import Flask, request, send_file, jsonify
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

app = Flask(__name__)

@app.route('/separate', methods=['POST'])
def separate():
    data = request.json
    url = data.get('url')
    if not url:
        return jsonify({'error': 'Missing YouTube URL'}), 400

    with tempfile.TemporaryDirectory() as tmpdir:
        # Download audio
        audio_path = os.path.join(tmpdir, 'audio.wav')
        yt_cmd = [
            'yt-dlp',
            '-x', '--audio-format', 'wav',
            '-o', audio_path,
            url
        ]
        try:
            subprocess.run(yt_cmd, check=True)
        except Exception as e:
            return jsonify({'error': f'yt-dlp failed: {e}'}), 500

        # Separate with Demucs
        output_dir = os.path.join(tmpdir, 'separated')
        demucs_cmd = [
            'demucs',
            audio_path,
            '-o', output_dir
        ]
        try:
            subprocess.run(demucs_cmd, check=True)
        except Exception as e:
            return jsonify({'error': f'Demucs failed: {e}'}), 500

        # Zip the separated folder
        zip_path = os.path.join(tmpdir, 'stems.zip')
        shutil.make_archive(zip_path[:-4], 'zip', output_dir)

        return send_file(zip_path, as_attachment=True, download_name='stems.zip')

@app.route('/')
def index():
    return '<h1>Demucs Separation API</h1><p>POST /separate avec {"url": "..."}</p>'

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
