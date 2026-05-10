from openai import OpenAI

client = OpenAI(
    base_url='https://api-inference.modelscope.cn/v1/',
    api_key='ms-REPLACE_ME'
)

resp = client.chat.completions.create(
    model='Qwen/Qwen3-Coder-480B-A35B-Instruct',
    messages=[
        {'role': 'system', 'content': '你是一个简洁的助手'},
        {'role': 'user', 'content': '用一句话回答：什么是黑客松？'}
    ],
    max_tokens=200
)

print("✅ API 调用成功！")
print("回复：", resp.choices[0].message.content)