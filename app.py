import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_PATH = "/home/wise/Artificial_Intelligence/Text_generation/model"

# Load tokenizer and model
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)

vocab = tokenizer.get_vocab()

# First 50 tokens
# for token, idx in list(vocab.items())[300:500]:
#     print(idx, token)

token_ids = [138825]  # sample IDs from your list
text = tokenizer.decode(token_ids)
print(text)


# model = AutoModelForCausalLM.from_pretrained(
#     MODEL_PATH,
#     torch_dtype="auto",
#     device_map="auto"
# )

# # Chat messages
# messages = [
#     {
#         "role": "system",
#         "content": (
#             "You are a helpful assistant. "
#             "Only provide the final answer in one sentence."
#         )
#     },
#     {
#         "role": "user",
#         "content": "Who are you?"
#     }
# ]

# # Apply chat template (🔥 NO THINKING)
# text = tokenizer.apply_chat_template(
#     messages,
#     tokenize=False,
#     add_generation_prompt=True,
#     enable_thinking=False   # ✅ THIS disables <think>
# )

# # Tokenize input
# inputs = tokenizer(text, return_tensors="pt").to(model.device)

# # Generate output
# generated_ids = model.generate(
#     **inputs,
#     max_new_tokens=50
# )

# # Remove prompt tokens
# output_ids = generated_ids[0][len(inputs.input_ids[0]):]

# # Decode final answer
# answer = tokenizer.decode(output_ids, skip_special_tokens=True).strip()

# print(answer)
