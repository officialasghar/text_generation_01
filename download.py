from huggingface_hub import login, snapshot_download

# 1️⃣ Log in to HuggingFace
login(token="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")

# 2️⃣ Set the model repo and local folder
model_id = "Qwen/Qwen3-0.6B"
local_dir = "/home/wise/Artificial_Intelligence/Text_generation/model"

# 3️⃣ Download the full repo (all files and folders)
snapshot_download(
    repo_id=model_id,
    local_dir=local_dir,   # local folder where files will be saved
)
print("Download complete!")