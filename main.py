# import requests

# url = "https://jsonplaceholder.typicode.com/todos"

# response = requests.get(url)
# print("Status Code", response.status_code)

# data = response.json()

# print("응답 타입:", type(data))
# print("전체 할 일 개수:", len(data))

# first = data[0]

# print("\n[첫 번쨰 TODO]")
# print(first)

# print("\n[앞 5개의 제목만 출력]")

# for todo in data[:5]:
#     print(f"- (id={todo['id']}){todo['title']}")


# import requests

# url = "https://jsonplaceholder.typicode.com/todos"

# response = requests.get(url)

# todos = response.json()

# print("전체 개수:", len(todos))

# not_completed = [
#     todo
#     for todo in todos
#     if not todo["completed"]
# ]

# print("완료되지 않은 TODO 개수:", len(not_completed))

# print("\n[완료도지 않은 TODO 5개만 출력]")

# for todo in not_completed[:5]:
#     print(f"-(id={todo['id']}){todo['title']}")

# import requests

# url = "https://jsonplaceholder.typicode.com/posts"
# params = {"userId": 1}
# response = requests.get(url, params=params)
# posts = response.json()

# print("=== 'qui'가 포함된 제목 목록===")

# for post in posts:
#     if "qui" in post["title"]:
#         print(f"[id={post['id']}] {post['title']}")


