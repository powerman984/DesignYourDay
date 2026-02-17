import base64
from flask import Flask, render_template, request
from openai import OpenAI

app = Flask(__name__)

### add your API key here
OPENAI_API_KEY = "ADD THE API KEY PROVIDED HERE"


### define the models to use for text and image generation
TEXT_MODEL = "gpt-4"
IMAGE_MODEL = "gpt-image-1"

client = OpenAI(api_key=OPENAI_API_KEY)


### homepage with form to submit prompts and display results
@app.get("/")
def home():
    return render_template("index.html", result_type=None, text=None,image_data_url=None,error=None)


### endpoint to handle form submission, generate text or image based on mode, and render results
@app.post("/generate")
def generate():
    mode = request.form.get("mode", "text")
    prompt = (request.form.get("prompt") or "").strip()

    if not prompt:
        return render_template("index.html", result_type=None, text=None,image_data_url=None,error=None)

    try:
        ### if the user selected "text" mode, generate a short story using the text model.
        if mode == "text":
            response = client.responses.create(
                model=TEXT_MODEL,
                instructions=(
                    "You are a creative writing assistant. "
                    "Write a short story that follows the user's prompt. "
                    "Keep it vivid, coherent, and classroom-appropriate. "
                    "Aim for 250–400 words unless otherwise specified."
                ),
                input=prompt
            )
            story = response.output_text
            return render_template("index.html",result_type="text",text=story,image_data_url=None,error=None)

        else:
            ### if the user selected "image" mode, generate an image using the image model.
            img = client.images.generate(model=IMAGE_MODEL,prompt=prompt,size="1024x1024")

            image_base64 = img.data[0].b64_json
            image_data_url = f"data:image/png;base64,{image_base64}"

            return render_template("index.html",result_type="image",text=None,image_data_url=image_data_url,error=None)

    except Exception as e:
        return render_template("index.html",result_type=None,text=None,image_data_url=None,error=f"Error: {e}")


if __name__ == "__main__":
    app.run(debug=False)