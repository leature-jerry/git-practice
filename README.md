# todo-api

할 일을 저장하는 작은 API 예제.

사용법: python3 app.py
개수 보기: python3 app.py

## 기여
브랜치를 만들어 작업한다.

## 확인
사용법대로 실행해 본다.

## 동료 메모
원격 저장소에서 받아 쓴다.

통계에는 완료한 개수(done)도 들어 있다.

## 완료 표시
mark_done 으로 할 일을 완료로 표시한다.
undone 으로 완료 표시를 되돌린다.

## 커밋 메시지
첫 줄은 `type: 요약` 으로 쓴다 (feat · fix · docs · chore).
본문은 빈 줄 다음에 쓰고, 꼬리말(`Co-authored-by` · `Refs`)은 맨 끝에 둔다.

## 훅
커밋 전에 git 이 공백 오류를 검사한다.

Run the tests with `python3 -m unittest`.

## 서명 확인하는 법

`git log --show-signature` 로 서명을 보고, `git verify-commit <커밋>` 으로 확인한다.
서명한 키는 `allowed_signers` 파일에 적힌 사람의 것이어야 한다.
