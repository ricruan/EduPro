import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class QwenClient:

    def __init__(self,
                 api_key: str = None,
                 base_url: str = os.getenv("BASE_URL", "https://dashscope.aliyuncs.com/compatible-mode/v1"),
                 ):
        self.api_key = api_key or os.getenv("DASHSCOPE_API_KEY")
        self.base_url = base_url
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )


    def llm(self,messages,stream:bool = False):
        completion = self.client.chat.completions.create(
            model=os.getenv("LLM_MODEL", "qwen-plus"),
            messages=messages,
            stream=stream
        )
        if not stream:
            return completion.model_dump()  # 或 .model_dump_json()

        else:
            # 流式输出：逐块 yield 文本内容
            def stream_generator():
                for chunk in completion:
                    delta = chunk.choices[0].delta
                    if delta and hasattr(delta, 'content') and delta.content:
                        yield delta.content  # 只返回文本部分

            return stream_generator()


if __name__ == "__main__":
    qwen = QwenClient()
    stream_flag = False
    result = qwen.llm(messages=[{"role": "system",
                 "content": 'you are a helpful assistant'},
                {"role": "user", "content": '给我讲一个冷笑话'},]
                   ,stream=stream_flag)
    print(result)
    if stream_flag:
        for content in result:
            print(content, end="", flush=True)



