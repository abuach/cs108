from diffusers import StableDiffusionPipeline
import torch

# uv add diffusers transformers accelerate torch

pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    # torch_dtype=torch.float16
).to("cpu")  # or "cpu"

image = pipe("a futuristic city at sunset, highly detailed").images[0]
image.save("output.png")