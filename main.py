import os
from datetime import datetime
from google import genai

def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("未找到 GEMINI_API_KEY 环境变量")

    client = genai.Client(api_key=api_key)
    
    # 判断当前时间决定执行哪个时段的研判
    now = datetime.now() # 注意：GitHub Actions 容器内通常是 UTC 时间，可以根据需要转换为北京时间
    
    prompt = "请执行当前的A股日内循环分析任务。"
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
        config={
            'system_instruction': '你是一个专业的A股日内循环分析系统。严格遵循盘前、午盘、盘后逻辑...',
        }
    )
    
    print(f"=== 分析结果生成时间: {now} ===")
    print(response.text)
    
    # 进阶扩展：你可以在这里写代码，把 response.text 通过 Server酱、企业微信机器人或邮件发送到你的手机上

if __name__ == "__main__":
    main()