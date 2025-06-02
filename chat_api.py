from flask import Flask, request, jsonify
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch, os
from pathlib import Path

app = Flask(__name__)

# 모델 경로 (캐시된 HuggingFace 모델)
model_name = "naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B"

print("모델 및 토크나이저 로딩 중...")
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)
print("모델 로딩 완료!")

# PAD 토큰 지정 (없으면 eos로 설정)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

def generate_answer(intent, question, max_length=256):
    prompt = (
        "당신은 유전체 기반 심혈관 질환 전문 챗봇입니다."
        "\n아래는 사용자의 질문입니다."
        f"\n의도: {intent}"
        f"\n질문: {question}"
        "\n답변:"
    )

    input_ids = tokenizer.encode(prompt, return_tensors="pt")
    input_ids = input_ids.to(model.device)

    with torch.no_grad():
        output = model.generate(
            input_ids=input_ids,
            max_length=max_length,
            do_sample=False,
            temperature=0.7,
            top_k=50,
            top_p=0.9,
            eos_token_id=tokenizer.eos_token_id,
            pad_token_id=tokenizer.pad_token_id
        )

    output_text = tokenizer.decode(output[0], skip_special_tokens=True)
    answer = output_text.split("답변:")[-1].strip()
    return answer

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    if not data or "question" not in data or "intent" not in data:
        return jsonify({"error": "질문과 의도를 모두 포함해야 합니다."}), 400

    intent = data["intent"]
    question = data["question"]
    answer = generate_answer(intent, question)
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
