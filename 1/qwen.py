import json
import os
import dashscope
from dashscope.api_entities.dashscope_response import Role

dashscope.api_key = "sk-98b9b90ce08b457bb731d23aa2b92caa"


# 封装模型响应函数
def get_response(messages):
    response = dashscope.Generation.call(
        model='qwen-turbo',
        messages=messages,
        result_format='message'  # 将输出设置为message形式
    )
    return response


review = '这款音效听起来不是很好，感觉语气很急躁。'
messages = [
    {"role": "system", "content": "你是一名舆情分析师，帮我判断产品口碑的正负向，回复请用一个词语：正向 或者 负向"},
    {"role": "user", "content": review}
]

response = get_response(messages)
print(str(response))
print(response.output.choices[0].message.content)