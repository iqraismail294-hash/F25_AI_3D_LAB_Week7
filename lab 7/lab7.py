from collections import deque   
model = {"helpdesk": ["admin office","library","IT center"],"admin office": ["helpdesk","registration office","accounts office"],"library": ["helpdesk","student affairs"],"IT center": ["helpdesk"],"registration office": ["admin block","exam office"],"accounts office": ["admin block"],"student affairs": ["library"],"exam office": ['registration office'],}
help = {"registration office": (["registration","enrollment","admission"],"you can ask anything about registration steps as long as you have your student ID"),"accounts office": (["fees","scholarship"],"Take your fee challan and ask anything about scholarships or payment process and make sure you have your student id with you."),"IT Center": (["password","wifi","login","portal","email"],"you can describe the problem to IT center as long as you have your student ID."),"library": (["books","library","borrow"],"you can request to borrow books as long as you have your studentID."),"exam office": (["exams","results","datesheet"],"You can ask your queries about exams."),"student affairs": (["hostel","society","complaint"],"explain your problem to the student affairs department."),}
def tokenize(words):
    sorted = ""
    for ch in words.lower().replace("-", ""):      
        sorted += ch if ch.isalnum() else " "
    return sorted.split()
def sort(tokens):
    b_service = None
    b_score = 0
    for service in help:
        keywords = help[service][0]
        score = 0
        for word in tokens:
            if word in keywords:
                score += 1
        if score > b_score: 
            b_service = service
            b_score = score
    return b_service
def bfs(start, goal):
    queue = deque([[start]])                     
    visited = {start}
    while queue:
        path = queue.popleft()
        current = path[-1]
        if current == goal:
            return path
        for n in model[current]:
            if n not in visited:
                visited.add(n)
                queue.append(path + [n])
    return None
def answer(query):
    tokens = tokenize(query)
    print("tokens :", tokens)
    service = sort(tokens)
    if service is None:
        print("couldn't understand your query! Try asking about something else")
        return
    print("service:", service)
    print("route  :", " ".join(bfs("Helpdesk", service)))
    print("advice :", help[service][1])
    print("note   : This is an assistant, not official university advice.")
def main():
    while True:
         query = input("Your query: ").strip()
         if query.lower() == "end":
           print("thank you for your time")
           break
         answer(query)
if __name__ == "__main__":
    main()