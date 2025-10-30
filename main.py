from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
from langchain_huggingface import HuggingFacePipeline
from langchain_core.prompts import PromptTemplate

print("🌍 Loading AI model from Hugging Face (no API key needed)...")

# Load a free online model (downloads automatically from Hugging Face)
model_name = "microsoft/phi-2"  # good small model for text generation
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

# Create a text-generation pipeline
pipe = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=250,
    temperature=0.8,
    top_p=0.9,
    do_sample=True,
)

# Wrap it into LangChain
llm = HuggingFacePipeline(pipeline=pipe)

# Create a viral-style prompt
prompt = PromptTemplate.from_template(
    "Write a viral, human-like LinkedIn post about {topic}. "
    "Make it emotional, authentic, and engaging. Include emojis and a short call-to-action."
)

# Build the chain
chain = prompt | llm

# Generate result
result = chain.invoke({"topic": "AI empowering creators and innovators"})

print("\n🔥 Viral Post Generated:\n")
print(result)

# Save the post automatically
with open("generated_post.txt", "w", encoding="utf-8") as f:
    f.write(result)

print("\n✅ Saved to viral_post.txt")
