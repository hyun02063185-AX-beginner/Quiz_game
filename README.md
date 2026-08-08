# 아재 개그 퀴즈 게임

터미널에서 동작하는 콘솔 퀴즈 게임입니다. 퀴즈를 풀고, 새 문제를 등록하고,
최고 점수를 기록할 수 있습니다. 프로그램을 종료했다가 다시 실행해도
추가한 퀴즈와 최고 점수가 그대로 유지됩니다.

코디세이 미션 2 과제로, 파이썬을 처음 배우면서 5일에 걸쳐 만들었습니다.

## 퀴즈 주제와 선정 이유

주제: **아재 개그**

퀴즈를 푸는 사람이 조금이라도 재미있으면 좋겠다고 생각해서 골랐습니다.
정답을 맞히는 것보다 문제를 읽는 순간이 즐거운 쪽이 좋겠다고 봤습니다.

직접 문제를 만들어보니, 오답 선택지를 정답과 같은 형태로 맞춰야
문제가 성립한다는 것도 알게 되었습니다.
예를 들어 정답이 `이발소` 인데 나머지가 `방앗간`, `정육점` 이면
`~소` 로 끝나는 게 정답뿐이라 읽어보지 않고도 답을 찍을 수 있습니다.
그래서 `세탁소` / `이발소` / `주유소` / `파출소` 처럼 형태를 맞췄습니다.

## 실행 방법

파이썬 3가 설치되어 있어야 합니다. 별도로 설치할 라이브러리는 없습니다.

```bash
git clone https://github.com/hyun02063185-AX-beginner/Quiz_game.git
cd Quiz_game
python3 main.py
```

Windows에서는 `python main.py` 로 실행합니다.

실행하면 메뉴가 나타나고, 번호를 입력해 기능을 선택합니다. `5` 를 누르면 종료됩니다.

```
==============================
  아재 개그 퀴즈 게임
==============================
1. 퀴즈 풀기
2. 퀴즈 추가
3. 퀴즈 목록
4. 점수 확인
5. 종료
번호를 선택하세요:
```

## 기능 목록

| 메뉴 | 기능 | 설명 |
| --- | --- | --- |
| 1 | 퀴즈 풀기 | 저장된 퀴즈를 순서대로 출제하고, 정답/오답을 알려준 뒤 최종 점수를 표시합니다. 최고 점수를 넘으면 갱신합니다. |
| 2 | 퀴즈 추가 | 문제, 선택지 4개, 정답 번호를 입력받아 새 퀴즈를 등록하고 파일에 저장합니다. |
| 3 | 퀴즈 목록 | 등록된 퀴즈의 개수와 문제 목록을 보여줍니다. |
| 4 | 점수 확인 | 최고 점수를 보여줍니다. 아직 퀴즈를 푼 적이 없으면 그렇게 안내합니다. |
| 5 | 종료 | 현재 상태를 저장하고 프로그램을 끝냅니다. |

### 입력 처리

숫자를 입력받는 모든 곳에서 아래 경우를 처리합니다. 어떤 값을 넣어도 프로그램이 중단되지 않습니다.

- 숫자가 아닌 값 (`abc`)
- 빈 입력 (그냥 Enter)
- 공백만 입력 (스페이스바만 누른 경우)
- 앞뒤 공백이 있는 숫자 (`  3  `)
- 허용 범위를 벗어난 숫자 (메뉴에서 `9`, 정답에서 `0`)

### 예외 상황 처리

- 실행 중 `Ctrl+C` 를 누르거나 입력이 끊겨도, 안내 메시지를 출력하고 저장한 뒤 안전하게 종료합니다.
- 데이터 파일이 없으면 기본 퀴즈로 시작합니다. (첫 실행)
- 데이터 파일이 손상되었으면 안내 메시지를 출력하고 기본 퀴즈로 복구합니다.

## 파일 구조

```
Quiz_game/
├── main.py          프로그램 진입점. QuizGame을 실행하고, Ctrl+C 등 중단 상황을 처리합니다.
├── game.py          QuizGame 클래스와 입력 검증 함수 read_int()가 들어 있습니다.
├── quiz.py          Quiz 클래스와 기본 퀴즈 데이터(default_quizzes)가 들어 있습니다.
├── test_quiz.py     Quiz 클래스가 제대로 동작하는지 확인하는 파일입니다.
├── state.json       퀴즈와 최고 점수가 저장되는 파일입니다. (자동 생성, 저장소에는 포함되지 않음)
├── PROGRESS.md      5일간의 학습 기록입니다.
├── docs/            README에 넣은 git 이력 화면 캡처입니다.
├── .gitignore
└── README.md
```

### 클래스 구성

**`Quiz`** — 퀴즈 한 문제를 표현합니다.

| 구분 | 이름 | 역할 |
| --- | --- | --- |
| 속성 | `question` | 문제 (문자열) |
| 속성 | `choices` | 선택지 4개 (리스트) |
| 속성 | `answer` | 정답 번호 (1~4) |
| 메서드 | `show()` | 문제와 선택지를 화면에 출력 |
| 메서드 | `check()` | 입력한 답이 정답인지 확인해 True/False 반환 |
| 메서드 | `to_dict()` | 파일에 저장하기 위해 딕셔너리로 변환 |

**`QuizGame`** — 게임 전체를 관리합니다.

| 구분 | 이름 | 역할 |
| --- | --- | --- |
| 속성 | `quizzes` | 퀴즈 목록 |
| 속성 | `best_score` | 최고 점수 (푼 적 없으면 `None`) |
| 메서드 | `show_menu()` / `run()` | 메뉴 출력, 메뉴 반복과 분기 |
| 메서드 | `play()` | 퀴즈 출제와 채점 |
| 메서드 | `add_quiz()` | 새 퀴즈 등록 |
| 메서드 | `show_list()` | 퀴즈 목록 출력 |
| 메서드 | `show_score()` | 최고 점수 확인 |
| 메서드 | `save()` / `load()` | `state.json` 저장과 불러오기 |

역할을 이렇게 나눈 이유는, `Quiz` 는 문제 한 개에 대한 것만 알면 되고
화면 흐름이나 점수 관리는 게임 전체를 보는 `QuizGame` 의 몫이기 때문입니다.
예를 들어 `check()` 는 정답 여부만 돌려주고, 그 결과로 무엇을 출력할지는 `play()` 가 정합니다.

## 데이터 파일 설명 (`state.json`)

- **위치**: 프로젝트 루트 (`main.py` 와 같은 폴더)
- **역할**: 퀴즈 목록과 최고 점수를 저장해, 프로그램을 종료해도 데이터가 유지되도록 합니다.
- **인코딩**: UTF-8 (`ensure_ascii=False` 로 저장해 한글이 그대로 보입니다)
- **생성 시점**: 첫 실행 시 자동 생성됩니다. 저장소에는 포함되어 있지 않습니다.

### 스키마

```json
{
  "quizzes": [
    {
      "question": "발이 두 개 달린 소는?",
      "choices": ["세탁소", "이발소", "주유소", "파출소"],
      "answer": 2
    }
  ],
  "best_score": 5
}
```

| 키 | 타입 | 설명 |
| --- | --- | --- |
| `quizzes` | 배열 | 퀴즈 목록. 각 항목은 `question`, `choices`, `answer` 를 가집니다. |
| `quizzes[].question` | 문자열 | 문제 |
| `quizzes[].choices` | 배열 | 선택지 4개 |
| `quizzes[].answer` | 정수 | 정답 번호 (1~4). 리스트 위치(0~3)가 아니라 사람이 보는 번호입니다. |
| `best_score` | 정수 또는 `null` | 최고 점수. 아직 푼 적이 없으면 `null` 입니다. |

### 저장소에 포함하지 않은 이유

`state.json` 은 `.gitignore` 에 등록되어 있습니다.
실행할 때마다 내용이 바뀌는 파일이라 저장소에 두면 커밋 이력이 지저분해지고,
사용자마다 다른 데이터를 갖는 것이 자연스럽기 때문입니다.
파일이 없어도 기본 퀴즈로 시작하므로 실행에는 지장이 없습니다.

## 만든 과정

파이썬을 처음 배우면서 5일에 걸쳐 하루에 한 단계씩 만들었습니다.

| Day | 만든 것 | 배운 것 |
| --- | --- | --- |
| 1 | 메뉴가 반복되는 프로그램 | 변수, `print`, `input`, `while`, `if` |
| 2 | 입력 검증 함수 `read_int()` | 함수, 매개변수와 반환값, `try/except` |
| 3 | `Quiz` 클래스와 퀴즈 데이터 | 클래스, `__init__`, `self`, 브랜치 |
| 4 | `QuizGame` 과 게임 기능 | `for` 와 `while` 의 차이, 클래스 역할 분담 |
| 5 | 파일 저장과 예외 복구 | 파일 입출력, JSON, 딕셔너리 |

각 단계의 학습 기록은 `PROGRESS.md` 에 정리되어 있습니다.

제작 기간: 2026년 8월 (코디세이 미션 2, 5일 과제)

## 형상 관리 (Git)

원격 저장소: <https://github.com/hyun02063185-AX-beginner/Quiz_game>

기능 단위로 브랜치를 나눠 작업하고 main에 병합하는 방식으로 진행했습니다.

### 커밋 이력

총 **20개**의 커밋이 있습니다. (`git rev-list --count HEAD`)

```
$ git log --oneline
d76b92d README에 git 커밋·브랜치·병합 이력 추가
f1cfaaf Merge branch 'feature/comments'
3ec0abe 코드 이해를 돕는 설명 주석 보강
f992b46 README에 제작 기간 추가
009e877 5일간 학습 기록 정리
b82f910 README 작성
43f5172 Ctrl+C 등 중단 상황에서 안전 종료 처리
329460a 최고 점수 기록 및 확인 기능 구현
be9ae83 state.json 저장 및 불러오기 구현
3d9ce2f 퀴즈 추가 기능 구현
de1631f 퀴즈 목록 기능 구현
774ba72 퀴즈 풀기 기능 구현
fb7f586 QuizGame 클래스로 메뉴 구조 정리
533904a test_quiz.py 추가: Quiz 클래스 동작 확인
058028e 아재 개그 기본 퀴즈 6개 작성~
a7ef514 숫자 입력 검증 함수 read_int 추가
2d9ff06 Day 1 학습 정리 추가
560539d 메뉴 반복 및 종료 기능 구현
f0b9009 메뉴 화면 출력 구현
12d80a8 저장소 초기 설정: gitignore, README 추가
```

커밋 메시지는 "무엇을 했는지"가 드러나도록 기능 단위로 끊어서 작성했습니다.

### 브랜치와 병합 이력

```
$ git log --graph --oneline --all --decorate
* d76b92d (HEAD -> main, origin/main, origin/HEAD) README에 git 커밋·브랜치·병합 이력 추가
*   f1cfaaf Merge branch 'feature/comments'
|\
| * 3ec0abe (origin/feature/comments, feature/comments) 코드 이해를 돕는 설명 주석 보강
|/
* f992b46 README에 제작 기간 추가
* 009e877 5일간 학습 기록 정리
* b82f910 README 작성
* 43f5172 (origin/feature/save) Ctrl+C 등 중단 상황에서 안전 종료 처리
* 329460a 최고 점수 기록 및 확인 기능 구현
* be9ae83 state.json 저장 및 불러오기 구현
* 3d9ce2f (origin/feature/play) 퀴즈 추가 기능 구현
* de1631f 퀴즈 목록 기능 구현
* 774ba72 퀴즈 풀기 기능 구현
* fb7f586 QuizGame 클래스로 메뉴 구조 정리
* 533904a (origin/feature/quiz-class) test_quiz.py 추가: Quiz 클래스 동작 확인
* 058028e 아재 개그 기본 퀴즈 6개 작성~
* a7ef514 숫자 입력 검증 함수 read_int 추가
* 2d9ff06 Day 1 학습 정리 추가
* 560539d 메뉴 반복 및 종료 기능 구현
* f0b9009 메뉴 화면 출력 구현
* 12d80a8 저장소 초기 설정: gitignore, README 추가
```

괄호 안이 브랜치 이름입니다. 각 브랜치가 어느 커밋을 가리키는지 그래프에서 바로 확인할 수 있습니다.

사용한 브랜치는 다음 4개이며, 모두 원격 저장소에 올라가 있고 main에 병합되었습니다.

| 브랜치 | 작업 내용 | 마지막 커밋 | 병합 방식 |
| --- | --- | --- | --- |
| `feature/quiz-class` | `Quiz` 클래스와 기본 퀴즈 데이터 (Day 3) | `533904a` | fast-forward |
| `feature/play` | 퀴즈 풀기 · 목록 · 추가 기능 (Day 4) | `3d9ce2f` | fast-forward |
| `feature/save` | `state.json` 저장/불러오기와 예외 처리 (Day 5) | `43f5172` | fast-forward |
| `feature/comments` | 코드 설명 주석 보강 | `3ec0abe` | `--no-ff` (병합 커밋 생성) |

```
$ git branch -r --merged main
  origin/feature/comments
  origin/feature/play
  origin/feature/quiz-class
  origin/feature/save
  origin/main
```

### 병합 커밋

```
$ git log --merges --pretty=format:"%h  %s"
f1cfaaf  Merge branch 'feature/comments'
```

```
commit f1cfaaf
Merge: f992b46 3ec0abe

    Merge branch 'feature/comments'

    코드 설명 주석 보강 작업을 main에 병합
```

`feature/quiz-class`, `feature/play`, `feature/save` 는 main이 그동안 앞서간 커밋이 없어서
git이 **fast-forward** 로 병합했습니다. 이 경우 브랜치 포인터만 앞으로 옮겨지기 때문에
별도의 병합 커밋이 남지 않고, 그래프에도 갈라진 선이 보이지 않습니다.

그래서 마지막 `feature/comments` 는 `--no-ff` 옵션을 붙여 병합 커밋을 남겼습니다.
위 그래프에서 갈라졌다가 다시 합쳐지는 부분이 그 병합입니다.

```bash
git checkout -b feature/comments      # 브랜치 생성
git commit -m "코드 이해를 돕는 설명 주석 보강"
git checkout main
git merge --no-ff feature/comments    # 병합 커밋을 남기며 병합
```

fast-forward 와 `--no-ff` 의 차이를 이번에 직접 확인했습니다.
기록을 남겨야 하는 병합이라면 `--no-ff` 를 쓰는 편이 나중에 이력을 읽기 좋다는 것을 배웠습니다.

### 실행 화면

터미널에서 `git log --graph --oneline --all --decorate` 를 실행한 화면입니다.

![git 그래프 출력](docs/git-graph.png)

GitHub 저장소의 커밋 목록입니다.

![GitHub 커밋 목록](docs/github-commits.png)

> 위 로그 출력은 이 문서를 커밋하기 직전 기준입니다.
> 문서를 갱신한 커밋이 뒤에 더해지므로 실제 커밋 수는 이보다 조금 많습니다.