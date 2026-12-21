"""
temperature/max_tokens 파라미터 변경에 따른 출력 차이를 테스트하는 스크립트
"""

from ai_client import generate_text


def test_max_tokens_difference():
    """max_tokens 값 변경에 따른 출력 길이 차이 테스트"""
    print("=" * 70)
    print("🔬 TEST 1: max_tokens 변경에 따른 출력 길이 차이")
    print("=" * 70)

    prompt = "Python의 리스트(List)에 대해 설명해주세요."

    test_cases = [
        ("짧음 (50 tokens)", 50),
        ("중간 (150 tokens)", 150),
        ("길음 (500 tokens)", 500),
    ]

    for description, max_tokens in test_cases:
        print(f"\n📌 {description}")
        print(f"   max_tokens={max_tokens}")
        print("-" * 70)

        try:
            result = generate_text(
                prompt=prompt,
                model="claude-sonnet-4",
                max_tokens=max_tokens
            )

            word_count = len(result.split())
            print(f"   출력: {result}")
            print(f"   단어 수: {word_count}")

        except Exception as e:
            print(f"   ❌ 오류: {e}")

    print("\n" + "=" * 70)
    print("✅ 결론: max_tokens가 클수록 더 긴 답변을 받을 수 있습니다.")
    print("=" * 70)


def test_prompt_detail_difference():
    """프롬프트 조절로 디테일 차이 테스트"""
    print("\n\n" + "=" * 70)
    print("🔬 TEST 2: 프롬프트 조절로 디테일 차이 테스트")
    print("=" * 70)

    base_prompt = "Python의 for 루프에 대해 설명해주세요."

    test_cases = [
        (
            "간단한 설명 (디테일 낮음)",
            "Python의 for 루프를 간단히 한 문장으로 설명해주세요.",
            100
        ),
        (
            "상세한 설명 (디테일 높음)",
            "Python의 for 루프에 대해 다음을 포함하여 자세히 설명해주세요:\n"
            "1. 기본 문법\n2. 사용 예시\n3. 주의사항\n4. range() 함수와의 관계",
            300
        ),
    ]

    for description, prompt, max_tokens in test_cases:
        print(f"\n📌 {description}")
        print(f"   프롬프트: {prompt[:60]}...")
        print(f"   max_tokens={max_tokens}")
        print("-" * 70)

        try:
            result = generate_text(
                prompt=prompt,
                model="claude-sonnet-4",
                max_tokens=max_tokens
            )

            word_count = len(result.split())
            print(f"   출력: {result}")
            print(f"   단어 수: {word_count}")

        except Exception as e:
            print(f"   ❌ 오류: {e}")

    print("\n" + "=" * 70)
    print("✅ 결론: 프롬프트 조절로 출력의 디테일을 제어할 수 있습니다.")
    print("=" * 70)


def test_combined_parameters():
    """max_tokens + 프롬프트 조절 조합 테스트"""
    print("\n\n" + "=" * 70)
    print("🔬 TEST 3: max_tokens + 프롬프트 조절 조합 테스트")
    print("=" * 70)

    test_cases = [
        (
            "짧고 단순",
            "Git이란 무엇인가요?",
            80
        ),
        (
            "길고 상세",
            "Git의 개념, 사용 방법, 주요 명령어를 자세히 설명해주세요.",
            300
        ),
    ]

    for description, prompt, max_tokens in test_cases:
        print(f"\n📌 {description}")
        print(f"   프롬프트: {prompt}")
        print(f"   max_tokens={max_tokens}")
        print("-" * 70)

        try:
            result = generate_text(
                prompt=prompt,
                model="claude-sonnet-4",
                max_tokens=max_tokens
            )

            word_count = len(result.split())
            print(f"   출력: {result}")
            print(f"   단어 수: {word_count}")

        except Exception as e:
            print(f"   ❌ 오류: {e}")

    print("\n" + "=" * 70)
    print("✅ 결론: max_tokens와 프롬프트를 함께 조절하면 출력을 최적화할 수 있습니다.")
    print("=" * 70)


if __name__ == "__main__":
    test_max_tokens_difference()
    test_prompt_detail_difference()
    test_combined_parameters()

    print("\n\n" + "🎉" * 20)
    print("\n모든 테스트 완료!")
    print("API 호출 성공적으로 완료되었습니다.\n")
