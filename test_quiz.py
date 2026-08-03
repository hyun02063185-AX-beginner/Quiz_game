from quiz import Quiz, default_quizzes

quizzes = default_quizzes()
print("총 " + str(len(quizzes)) + "개")
for i in range(len(quizzes)):
    quizzes[i].show(i + 1)

print(quizzes[0].check(4))
print(quizzes[0].check(1))