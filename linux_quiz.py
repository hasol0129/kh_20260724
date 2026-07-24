import random

question_list = [
    ["현재 작업 중인 디렉토리를 확인하는 명령어는?", "pwd"],
    ["현재 디렉토리의 파일 목록을 확인하는 명령어는?", "ls"],
    ["새로운 디렉토리를 만드는 명령어는?", "mkdir"],
    ["파일을 삭제하는 명령어는?", "rm"],
    ["파일을 복사하는 명령어는?", "cp"],
    ["파일이나 디렉토리의 이름을 변경하거나 이동하는 명령어는?", "mv"],
    ["현재 로그인한 사용자를 확인하는 명령어는?", "whoami"],
    ["관리자 권한으로 실행하는 명령어는?", "sudo"],
    ["화면을 깨끗하게 지우는 명령어는?", "clear"],
    ["파일의 내용을 출력하는 명령어는?", "cat"]
]

while True:
    print("""
===========================
💡 리눅스 명령어 퀴즈 💡
===========================
1. 게임 시작
2. 종료 ❌
===========================
""")

    menu = input("선택 : ")

    if menu == "2":
        check = input("정말 종료하시겠습니까? (Y/N) : ").lower()

        if check == "y":
            print("👋 안녕히 가세요!")
            break

        elif check == "n":
            print("메뉴로 돌아갑니다.")
            continue

        else:
            print("Y 또는 N만 입력하세요.")

    elif menu == "1":
        print("게임을 시작합니다.")

        score = 0

        quiz = random.sample(question_list, 3)

        for question, answer in quiz:
            print(f"\n❓ {question}")

            user_answer = input("정답 : ").lower()

            if user_answer == answer.lower():
                print("⭕ 정답입니다!")
                score += 1
            else:
                print("❌ 오답입니다.")
                print(f"정답은 {answer}였습니다.")

        print(f"\n총 점수 : {score}/3")

        if score == 3:
            print("🏆 등급 : A")
        elif score == 2:
            print("🥈 등급 : B")
        elif score == 1:
            print("🥉 등급 : C")
        else:
            print("💀 등급 : F")

        while True:
            retry = input("\n다시 하시겠습니까? (Y/N) : ").lower()

            if retry == "y":
                print("게임을 다시 시작합니다!")
                break

            elif retry == "n":
                print("👋게임을 종료합니다.")
                exit()

            else:
                print("⚠ Y 또는 N만 입력하세요.")

    else:
        print("⚠ 잘못 입력했습니다.")