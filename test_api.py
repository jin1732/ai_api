
from ai_client import generate_text


def main():
    prompt = """
    다음 Git 변경 내용을 바탕으로 Pull Request 설명을 작성해주세요.

    변경 내용:
    - 사용자 로그인 기능 추가
    - 로그인 정보 유효성 검사 기능 추가
    - 로그인 실패 시 오류 메시지 출력 기능 추가

    다음 세 가지 항목으로 작성해주세요.

    1. Why: 이 기능이 필요한 이유를 구체적으로 설명
    2. What: 추가된 기능을 항목별로 설명
    3. How to Test: 기능을 테스트하는 방법을 단계별로 설명

    각 항목은 3개 이상의 bullet point로 작성하고,
    초보 개발자도 이해할 수 있도록 자세히 설명해주세요.
    """

    try:
        result = generate_text(
            prompt=prompt,
            model="claude-sonnet-4",
            max_tokens=500,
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
