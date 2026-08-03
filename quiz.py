class Quiz:
    def __init__(self, question, choices, answer):
        self.question = question    # 문제 (문자열)
        self.choices = choices      # 선택지 4개 (리스트)
        self.answer = answer        # 정답 번호 (1~4)
    def show(self, number):
        print(f"{number}. {self.question}")
        for i in range(len(self.choices)):
            print(f"  {i + 1}) {self.choices[i]}")
    def check(self, user_answer):
        return user_answer == self.answer
    def to_dict(self):
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
        }

def default_quizzes():
    return [
        Quiz("세상에서 가장 억울한 도형은?", ["삼각형", "마름모", "사다리꼴", "원통"], 4),
        Quiz("발이 두 개 달린 소는?", ["세탁소", "이발소", "주유소", "파출소"], 2),
        Quiz("바나나가 웃으면?", ["바나나킥", "바나나웃", "버나나", "바나나빵"], 1),
        Quiz("세상에서 가장 뜨거운 과일은?", ["파인애플", "천도복숭아", "용과", "자몽"], 2),
        Quiz("왕이 넘어지면?", ["킹콩", "킹받네", "폴링킹", "쓰러킹"], 1),
        Quiz("딸기가 직장을 잃으면?", ["딸기잼", "백수딸기", "딸기시럽", "무직딸기"], 3),
    ]