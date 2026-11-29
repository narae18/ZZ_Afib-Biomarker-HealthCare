from transformers import GPT2LMHeadModel, PreTrainedTokenizerFast, Trainer, TrainingArguments
from datasets import load_dataset
import pandas as pd

# 1. 데이터 로딩
def load_data(csv_path):
    dataset = load_dataset("csv", data_files=csv_path)
    return dataset["train"]

# 2. Tokenizer 및 Model 로드
model_name = "skt/kogpt2-base-v2"
tokenizer = PreTrainedTokenizerFast.from_pretrained(model_name)
model = GPT2LMHeadModel.from_pretrained(model_name)

# 3. 프롬프트 포함한 텍스트 구성 및 토큰화
def preprocess(example):
    input_text = (
        "당신은 유전체데이터(=PRS)를 포함한 의료데이터를 기반으로 심혈관 질환을 트래킹하는 서비스의 챗봇입니다. "
        "심혈관 질환, 당뇨병, 고혈압, 유전체 데이터(=PRS) 등에 대해 답변하는 건강 전문 상담 챗봇입니다.\n"
        f"사용자: {example['question']}\n챗봇: {example['answer']}"
    )
    return tokenizer(input_text, truncation=True, padding="max_length", max_length=256)

# 4. 데이터셋 로딩 및 전처리
dataset = load_data(r"C:\Users\narae\OneDrive\바탕 화면\intent_chatbot_dataset_50k.csv")
tokenized_dataset = dataset.map(preprocess)

# 5. 학습 설정
training_args = TrainingArguments(
    output_dir="./kogpt2_finetuned",
    overwrite_output_dir=True,
    num_train_epochs=3,
    per_device_train_batch_size=4,
    save_steps=500,
    save_total_limit=2,
    logging_dir="./logs",
    logging_steps=100,
    fp16=True,
    report_to="none",
)

# 6. Trainer 구성
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
)

# 7. 학습 실행
trainer.train()

# 8. 모델 저장
model.save_pretrained("./kogpt2_finetuned")
tokenizer.save_pretrained("./kogpt2_finetuned")

print("✅ 파인튜닝 완료 및 저장됨: ./kogpt2_finetuned")
