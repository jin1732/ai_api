
import os
from dotenv import load_dotenv
from anthropic import (
    Anthropic,
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APITimeoutError,
    APIStatusError
)

# .env 파일의 환경변수 불러오기
load_dotenv()
API_CALL_COUNT = 0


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



def get_api_call_count():
    """현재까지의 API 호출 횟수를 반환한다."""
    return API_CALL_COUNT


def reset_api_call_count():
    """API 호출 횟수를 초기화한다."""
    global API_CALL_COUNT
    API_CALL_COUNT = 0


def generate_text(
    prompt,
    model="claude-sonnet-4",
    max_tokens=1024,
    temperature=0.2
):
    """AI API에 프롬프트를 전송하고 응답을 생성한다."""
    global API_CALL_COUNT
    client = create_client()

    try:
        API_CALL_COUNT += 1

        response = client.messages.create(
            model=model,
            max_tokens=max_tokens,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            extra_body={
                "temperature": temperature
            },
            extra_headers={
                "anthropic-version": "2023-06-01"
            }
        )

        return "\n".join(
            block.text
            for block in response.content
            if block.type == "text"
        )

    except AuthenticationError:
        raise RuntimeError("API 인증에 실패했습니다. API Key를 확인하세요.")

    except RateLimitError:
        raise RuntimeError("API 호출 한도를 초과했습니다. 잠시 후 다시 시도하세요.")

    except APITimeoutError:
        raise RuntimeError("API 응답 시간이 초과되었습니다.")

    except APIConnectionError:
        raise RuntimeError("API 서버에 연결할 수 없습니다. 인터넷 연결을 확인하세요.")

    except APIStatusError as e:
        raise RuntimeError(
            f"API 서버 오류가 발생했습니다. "
            f"상태 코드: {e.status_code}, 상세 내용: {e.response.text}"
        )

