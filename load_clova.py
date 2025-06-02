from transformers import AutoTokenizer, AutoModelForCausalLM

model_name = "naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B"

print("모델 및 토크나이저 로딩 중...")
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)
print("로딩 완료!")
