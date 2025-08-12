import zhipuai
from langchain_community.chat_models import ChatZhipuAI

llm = ChatZhipuAI(model_name="glm-4-plus", api_key="e807a2ff6bbd4e09af57ff753c93b12f.Vh1sZncloQ78bKHC")

def getText(role, content, text = []):
    # role 是指定角色，content 是 prompt 内容
    jsoncon = {}
    jsoncon["role"] = role
    jsoncon["content"] = content
    text.append(jsoncon)
    return text

question = getText("user", "你好")
print(question)

# 请求模型
response = llm.invoke(
    question,

    )
print(response)

