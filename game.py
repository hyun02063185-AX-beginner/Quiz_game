import json
from quiz import Quiz, default_quizzes

def read_int(prompt, low, high):
    while True:
        raw = input(prompt).strip()
        if raw == "":
            print("아무것도 입력하지 않았어요. 다시 입력해 주세요.")
            continue
        try:
            value = int(raw)
        except ValueError:
            print("숫자가 아니에요. 다시 입력해 주세요.")
            continue
        if low <= value <= high:
            return value
        print(f"{low}부터 {high} 사이의 숫자를 입력하세요.")

class QuizGame:
    def __init__(self):
        self.quizzes = default_quizzes()
        self.best_score = None
        self.load()
    def show_menu(self):
        print("=" * 30)
        print("  아재 개그 퀴즈 게임")
        print("=" * 30)
        print("1. 퀴즈 풀기")
        print("2. 퀴즈 추가")
        print("3. 퀴즈 목록")
        print("4. 점수 확인")
        print("5. 종료")
    def run(self):
        while True:
            self.show_menu()
            choice = read_int("번호를 선택하세요: ", 1, 5)
            if choice == 1:
                self.play()
            elif choice == 2:
                self.add_quiz()
            elif choice == 3:
                self.show_list()
            elif choice == 4:
                self.show_score()
            elif choice == 5:
                print("게임을 종료합니다")
                break
    def play(self):
        if len(self.quizzes) == 0:     #load()가 실패했을 때
            print("등록된 퀴즈가 없습니다.")
            return
        score = 0
        for i, quiz in enumerate(self.quizzes):
        # for i in range(len(self.quizzes)): 와 같은 의미 enumerate 기능
            quiz.show(i + 1)
            user_answer = read_int("답을 선택하세요: ", 1, 4)
            if quiz.check(user_answer):
                print("정답입니다!")
                score += 1
            else:
                correct_choice = quiz.choices[quiz.answer - 1]
                print(f"틀렸습니다. 정답은 {quiz.answer}번 ({correct_choice}) 이었습니다.")
        print(f"{len(self.quizzes)}문제 중 {score}문제 정답")
        if self.best_score is None or score > self.best_score:
            self.best_score = score
            print("최고 점수가 갱신되었습니다!")
        self.save()
    def show_list(self):
        if len(self.quizzes) == 0:      #load()가 실패했을 때
            print("등록된 퀴즈가 없습니다.")
            return
        print(f"총 {len(self.quizzes)}개")
        for i, quiz in enumerate(self.quizzes):
            print(f"{i + 1}. {quiz.question}")
    def add_quiz(self):
        question = input("문제를 입력하세요: ").strip()
        if question == "":
            print("문제가 비어 있어 추가를 취소합니다.")
            return
        choices = []
        for i in range(4):
            while True:
                choice = input(f"{i + 1}번 선택지를 입력하세요: ").strip()
                if choice == "":
                    print("비어 있어요. 다시 입력해 주세요.")
                    continue
                choices.append(choice)
                break
        answer = read_int("정답 번호를 입력하세요 (1~4): ", 1, 4)
        self.quizzes.append(Quiz(question, choices, answer))
        print("퀴즈가 추가되었습니다.")
        self.save()
    def save(self):
        data = {
            # to_dict()로 json에 맞는 형태로 전환         
            "quizzes": [q.to_dict() for q in self.quizzes],
            "best_score": self.best_score,
        }
        with open("state.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    def load(self):
        try:
            # json.load가 파이썬 자료형으로 해석(파싱)
            # 파일 맨 바깥이 무엇이냐에 따라 {} dict, []list  
            with open("state.json", "r", encoding="utf-8") as f:
                data = json.load(f)   
            # 대괄호가 열려 있는 동안 파이썬은 줄바꿈을 무시합 세 줄은 문법적으로는 한줄
            # 리스트 컴프리헨션이라는 문법
            # [  만들어낼 것   for  꺼낸것  in  꺼낼대상  ]
            self.quizzes = [
                Quiz(q["question"], q["choices"], q["answer"])
                for q in data["quizzes"]
            ]
            self.best_score = data["best_score"]
        except FileNotFoundError:
            print("저장된 파일이 없어 기본 퀴즈로 시작합니다.")
            return
        except json.JSONDecodeError:
            print("저장 파일이 손상되어 기본 퀴즈로 시작합니다.")
            return
    def show_score(self):
        if self.best_score is None:
            print("아직 퀴즈를 푼 기록이 없습니다.")
        else:
            print(f"최고 점수: {self.best_score}")