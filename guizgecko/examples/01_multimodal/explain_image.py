
import sys

from quizgecko.multimodal.image import image_file_to_data_url, understand_image

SAMPLE_URL = "https://upload.wikimedia.org/wikipedia/commons/b/be/Kubernetes.png"

# Use the URL or file you typed, or the sample if you typed nothing.
image = sys.argv[1] if len(sys.argv) > 1 else SAMPLE_URL

if not image.startswith("http"):
    image = image_file_to_data_url(image)  # a local file is sent as Base64

print(understand_image(image, "Explain this diagram in simple terms, don't missout any little detail."))
