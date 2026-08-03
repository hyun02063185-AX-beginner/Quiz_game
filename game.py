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
                print("준비 중입니다")
            elif choice == 2:
                print("준비 중입니다")
            elif choice == 3:
                print("준비 중입니다")
            elif choice == 4:
                print("준비 중입니다")
            elif choice == 5:
                print("게임을 종료합니다")
                break