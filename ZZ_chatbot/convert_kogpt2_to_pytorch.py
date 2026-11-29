from transformers import GPT2LMHeadModel, AutoTokenizer

# Hugging Face에서 PyTorch + 토크나이저 다 있는 모델로 변경
tokenizer = AutoTokenizer.from_pretrained("skt/kogpt2-base-v2")
model = GPT2LMHeadModel.from_pretrained("skt/kogpt2-base-v2")


# 변환된 모델과 토크나이저 저장
model.save_pretrained("./converted_kogpt2")
tokenizer.save_pretrained("./converted_kogpt2")

print("✅ PyTorch 모델과 토크나이저 저장 완료!")
