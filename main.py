import os
from google import genai

def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("未找到 GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)
    prompt = "请执行当前的A股日内循环分析任务，并生成正式的分析报告。"
    
    # 将模型名称更新为 gemini-3.6-flash
    response = client.models.generate_content(
        model='gemini-3.6-flash',
        contents=prompt,
        config={
            'system_instruction': '你是一个专业的A股日内循环分析系统。严格遵循盘前、午盘、盘后逻辑...',
        }
    )
    
    # 纯打印输出，会被 workflows 里的 report.txt 自动捕获并打包发邮件
    print(response.text)

if __name__ == "__main__":
    main()
