import google.generativeai as genai

def setup_gemini(api_key):
    # API Configure karna
    genai.configure(api_key=api_key)
    # Fast model select karna
    return genai.GenerativeModel('gemini-1.5-flash')

def get_ai_response(model, prompt, image=None):
    # Agar image ho to image + text, warna sirf text
    inputs = [prompt, image] if image else [prompt]
    response = model.generate_content(inputs, stream=True)
    return response