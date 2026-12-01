from langchain.chat_models import init_chat_model

from . import config


def get_llm(temperature: float = 0):
    return init_chat_model(
        config.LLM_MODEL,
        model_provider=config.LLM_PROVIDER,
        temperature=temperature,
    )
