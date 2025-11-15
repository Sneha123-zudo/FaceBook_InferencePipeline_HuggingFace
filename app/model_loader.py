from transformers import AutoTokenizer, AutoModelForCausalLM

# Global variables
tokenizer = None
model = None

def load_model():
    global tokenizer, model
    print("Loading Model...")
    tokenizer = AutoTokenizer.from_pretrained("facebook/opt-125m")
    model = AutoModelForCausalLM.from_pretrained("facebook/opt-125m")
    print("Model loaded successfully!")
def generate_text(prompt: str):
        inputs = tokenizer(prompt, return_tensors="pt")
        outputs = model.generate(**inputs, max_new_tokens=50)
        result = tokenizer.decode(outputs[0], skip_special_tokens=True)
        return result