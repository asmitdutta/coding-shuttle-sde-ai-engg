import sys

from quizgecko.multimodal.audio import transcribe_audio

path = sys.argv[1] if len(sys.argv) > 1 else "sample_data/audio/fireship_rea.mp3"

transcript = transcribe_audio(path)

print(transcript.metadata)
print("\nTranscript:\n" + transcript.text)

print("\nSegments:")
for segment in transcript.segments:  # empty if the model gives no timestamps
    print(f"{segment.start:.1f}s - {segment.end:.1f}s  {segment.text}")
