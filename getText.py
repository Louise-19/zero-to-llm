import requests
from bs4 import BeautifulSoup
from langchain_community.chat_models import ChatZhipuAI
import zhipuai


def scrape_website_content(url):
    """
    抓取指定URL的网页内容并提取主要文本。
    """
    try:
        # 1. 发送网络请求
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # 如果请求失败 (如 404, 500错误), 会抛出异常

        # 2. 使用BeautifulSoup解析HTML
        soup = BeautifulSoup(response.text, 'html.parser')

        # 3. 提取文本 (这是一个比较通用的方法)
        # 移除脚本和样式标签
        for script_or_style in soup(['script', 'style']):
            script_or_style.decompose()

        # 获取所有文本并进行一些清理
        text = soup.get_text()
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        cleaned_text = '\n'.join(chunk for chunk in chunks if chunk)

        return cleaned_text

    except requests.exceptions.RequestException as e:
        print(f"抓取网页时发生错误: {e}")
        return None

# --- 测试一下抓取功能 ---
target_url = "https://louisemoiselle.wordpress.com/2024/01/11/%e4%bb%80%e4%b9%88%e6%98%af%e4%b8%8d%e6%9c%bd%e7%9a%84%e6%96%87%e5%ad%a6%ef%bc%9f/" # 替换成你想抓取的任何文章URL
scraped_text = scrape_website_content(target_url)

if scraped_text:
    print("--- 网页内容抓取成功 (部分内容预览) ---")
    print(scraped_text[:500]) # 打印前500个字符看看效果

# --- 调用api总结内容 ---
my_api_key = "e807a2ff6bbd4e09af57ff753c93b12f.Vh1sZncloQ78bKHC"
model = "glm-4-plus"

# llm总结函数，用于封装prompt
def summarize_text_with_llm(text_to_summarize, api_key):
    if not text_to_summarize:
        print("没有可供总结的文本。")
        return None

    try:
        # 从环境变量或直接传入api_key；微调
        llm = ChatZhipuAI(model_name=model,
                          api_key=my_api_key,
                          temperature=0.95)

        # 1. 构建提示 (Prompt)
        prompt_message = f"""
        你是一个专业的分析师。请仔细阅读以下文章的全文，然后用中文简洁地总结出其核心观点和主要信息。
        总结应分点阐述，力求清晰、客观、准确。

        文章内容如下：
        ---
        {text_to_summarize}
        ---
        """

        # 2. 调用API
        response = llm.invoke(prompt_message)

        # 3. 提取并返回结果
        return response.content

    except Exception as e:
        print(f"调用LLM API时发生错误: {e}")
        return None

# 2. 抓取网页
target_url = "https://louisemoiselle.wordpress.com/2024/01/11/%e4%bb%80%e4%b9%88%e6%98%af%e4%b8%8d%e6%9c%bd%e7%9a%84%e6%96%87%e5%ad%a6%ef%bc%9f/" # 再次指定URL
scraped_text = scrape_website_content(target_url)

if scraped_text and my_api_key != "请在这里替换成你的zhipuAI API密钥":
    print("\n--- 正在调用LLM进行总结... ---")
    summary_result = summarize_text_with_llm(scraped_text, my_api_key)
    if summary_result:
        print("\n--- LLM生成的文章总结 ---")
        print(summary_result)
else:
    if not scraped_text:
        print("无法进行总结，因为网页内容抓取失败。")
    if my_api_key == "请在这里替换成你的zhipuAI API密钥":
        print("请先在代码中设置你的zhipuAI API密钥。")

