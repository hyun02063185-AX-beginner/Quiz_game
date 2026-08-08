from game import QuizGame

# main.py는 진입점 전용이라 다른 파일이 import하지 않는다.
# 그래서 if __name__ == "__main__": 없이 바로 실행한다.
game = QuizGame()
try:
    game.run()
except (KeyboardInterrupt, EOFError):
    print()
    print("입력이 중단되어 저장 후 종료합니다.")
    game.save()