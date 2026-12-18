import sys

from quizgecko.multimodal.audio import summarize_audio

path = sys.argv[1] if len(sys.argv) > 1 else "sample_data/audio/fireship_rea.mp3"

print(summarize_audio(path))
