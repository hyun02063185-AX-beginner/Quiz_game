from game import QuizGame

game = QuizGame()
try:
    game.run()
except (KeyboardInterrupt, EOFError):
    print()
    print("입력이 중단되어 저장 후 종료합니다.")
    game.save()