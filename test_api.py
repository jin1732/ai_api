
from ai_client import generate_text


def main():
    prompt = "안녕하세요. 교육기관 Claude API 연결 테스트입니다. 짧게 답변해주세요."

    try:
        result = generate_text(
            prompt=prompt,
            model="claude-sonnet-4",
            max_tokens=100,
            temperature=0.2
        )

        print("API 호출 성공!")
        print("Claude 응답:")
        print(result)

    except Exception as e:
        print("API 호출 실패:")
        print(e)


if __name__ == "__main__":
    main()
