
import os
from dotenv import load_dotenv
from anthropic import Anthropic

# .env 파일의 환경변수 불러오기
load_dotenv()


def create_client():
    """교육기관 API에 연결할 Anthropic 클라이언트를 생성한다."""

    api_key = os.getenv("ANTHROPIC_API_KEY")
    base_url = os.getenv("ANTHROPIC_BASE_URL")

    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY가 설정되지 않았습니다.")

    if not base_url:
        raise ValueError("ANTHROPIC_BASE_URL이 설정되지 않았습니다.")

    return Anthropic(
        api_key=api_key,
        base_url=base_url
    )


def generate_text(prompt, model="claude-sonnet-4", max_tokens=1024, temperature=0.2):
    """교육기관 Anthropic API에 요청하고 생성된 텍스트를 반환한다."""

    client = create_client()

    response = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        temperature=temperature,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return "\n".join(
        block.text
        for block in response.content
        if block.type == "text"
    )
