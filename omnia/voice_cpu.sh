#!/usr/bin/env bash
set -euo pipefail
out="${1:?output WAV path required}"
phrase="${2:?French text required}"
python -c 'from tokenizers import Tokenizer; assert hasattr(Tokenizer,"get_vocab_size")'
pocket-tts generate --language french --voice estelle --text "$phrase" --output-path "$out"
python - "$out" <<'PY'
import sys,wave
with wave.open(sys.argv[1]) as w:
 assert w.getframerate()==24000 and w.getnchannels()==1 and w.getnframes()>0
 print(w.getnframes()/w.getframerate())
PY
