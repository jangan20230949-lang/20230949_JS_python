import tkinter as tk  #tkinter 모듈을 tk라는 이름으로 불러옴
from tkinter import messagebox #경고창,안내창을 띄우기 위해 messagebox 모듈을 불러옴
 
MAX_TASKS = 10 #최대 할 일 개수(최대 10개)
MAX_LENGTH = 20 #등록 할 일의 최대 글자 수(최대 20자)
tasks = [] #할 일 목록을 저장하는 리스트
done = [] #완료 상태를 저장하는 리스트

def clean_text(text): #입력받은 문자열의 공백을 정리하는 함수
    return text.strip() #입력받은 문자열의 앞뒤 공백을 제거하고 반환
 
def add_task(): #할 일을 검사하고 목록에 추가하는 함수
    text = clean_text(entry.get()) #입력창의 내용을 가져와 공백을 제거한 후 text 변수에 저장
    if text == "": #입력창이 빈 문자열이니지 확인함
        messagebox.showwarning("경고", "할 일을 입력하세요.") #빈 입력을 할 경우 "할 일을 입력하세요"라는 경고창을 띄움
        return #함수를 종료하고 빈 내용이 추가 되지 않게 방지함
    if len(text) > MAX_LENGTH: #입력받은 문자열의 길이가 MAX_LENGTH보다 큰지 확인함
        messagebox.showinfo("알림", f"할 일은 {MAX_LENGTH}자 이내로 입력하세요.") #입력받은 문자열의 길이가 MAX_LENGTH보다 크면 "할 일은 20자 이내로 입력하세요."라는 안내창을 띄움
        return #함수를 종료하고 글씨 수를 초과한 내용이 추가 되지 않게 방지함
    if len(tasks) >= MAX_TASKS: #현재 등록된 할 일의 개수가 MAX_TASKS보다 많은지 확인함
        messagebox.showinfo("알림", f"할 일은 최대 {MAX_TASKS}개까지 가능합니다.") #현재 등록된 할 일의 개수가 MAX_TASKS보다 많으면 "할 일은 최대 10개까지 가능합니다."라는 안내창을 띄움
        return #함수를 종료하고 할 일의 개수가 초과되지 않게 방지함
    if text in tasks: #입력받은 문자열이 이미 tasks 리스트에 있는지 확인함
         messagebox.showinfo("알림", "이미 같은 할 일이 있습니다.")#입력받은 문자열이 이미 tasks 리스트에 있으면 "이미 같은 할 일이 있습니다."라는 안내창을 띄움
         return #함수를 종료하고 중복된 내용이 추가 되지 않게 방지함
    tasks.append(text) #조건에 만족한 입력받은 문자열을 tasks 리스트에 추가함
    done.append(False) #새로 추가한 할 일의 초기상태 미완료(false)로 저장함
    entry.delete(0, tk.END) #입력창의 첫 문자부터 마지막 문자까지 모두 삭제함
    refresh_list() #목록을 갱신하는 refresh_list() 함수를 호출함
 
def toggle_done():#할 일의 완료와 미완료 상태를 전환하는 함수
    selected = listbox.curselection() #toggle_done() 함수에서 선택된 항목의 인덱스를 튜플로 가져옴
    if not selected: #선택된 항목이 없는지 확인함
        messagebox.showwarning("경고", "완료할 항목을 선택하세요.") #선택된 항목이 없으면 "완료할 항목을 선택하세요."라는 경고창을 띄움
        return #함수를 종료하고 선택하지 않은 상태의 처리를 방지함
    index = selected[0] #선택된 항목의 인덱스를 index에 저장함
    done[index] = not done[index] #not 연산자를 사용하여 선택된 항목의 완료 상태를 전환함(완료->미완료, 미완료->완료)
    refresh_list() #함수에서 변경 완료 상태와 달성률을 화면에 반영함
 
def delete_task(): #할 일을 삭제하는 함수
    selected = listbox.curselection() #목록의 선택된 항목의 인덱스를 가져옴
    if not selected: #선택된 항목이 없는지 확인함
        messagebox.showwarning("경고", "삭제할 항목을 선택하세요.") #선택된 항목이 없으면 "삭제할 항목을 선택하세요."라는 경고창을 띄움
        return #함수를 종료하고 선택하지 않은 상태의 삭제를 방지함
    index = selected[0] #선택된 항목의 인덱스를 index에 저장함
    del tasks[index] #선택한 인덱스에 해당하는 할 일 tasks 리스트에서 삭제함

    del done[index] #해당 할 일의 완료 여부도 done 리스트에서 삭제함
    refresh_list() #삭제결과를 반영하도록 목록과 상태줄을 갱신함
 
def clear_done(): #완료된 할 일을 모두 삭제하는 함수
    i = len(tasks) - 1 #뒤부터 검사하기 위해 마지막 항목의 인덱스를 i에 저장함
    while i >= 0: #i가 0보다 크거나 같은 동안 반복함
        if done[i]: #done 리스트에서 해당 항목이 True(완료)인지 확인함
            del tasks[i] #완료된 할 일을 tasks 리스트에서 삭제함
            del done[i] #삭제된 할 일의 완료 여부도 done 리스트에서 삭제함
        i -= 1 #i를 1씩 감소시켜 이전 항목을 검사함
    refresh_list() #반복을 끝낸 후 남은 목록과 상태줄을 갱신함
 
def count_done(): #완료된 할 일의 개수를 구하는 함수
    return done.count(True) #done 리스트에 저장된 True(완료)인 항목의 개수를 세어 반환함
 
def count_pending(): #미완료된 할 일의 개수를 구하는 함수
    return len(tasks) - count_done() #전체 할 일의 개수에서 완료된 할 일의 개수를 빼 미완료된 할 일의 개수를 반환함
 
def refresh_list(): #할 일 목록과 진행 상태를 갱신하는 refresh_list() 함수를 정의 
    listbox.delete(0, tk.END) #목록을 새로 표기하기 위해 기존 listbox의 모든 항목을 모두 삭제함
    done_count = count_done() #done_count 변수를 호출하여 완료된 항목 수를 저장함
    for i, task in enumerate(tasks): #enumerate()를 이용하여 각 할 일의 인덱스와 내용을 함꺼 가져오며 반복함
        mark = "[v]" if done[i] else "[ ]" #완료 상태가 True이면 "[v]"를, False이면 "[ ]"를 mark 변수에 저장함
        listbox.insert(tk.END, f"{mark} {task}") #문자열로 완료표시와 할 일의 내용을 결합하여 목록의 끝에 추가함
    rate = done_count / len(tasks) * 100 if tasks else 0 #완료 개수를 전체 개수로 나누고 100을 곱하며 항목이 없으면 달성률을 0으로 설정함
    status.config(text=f"전체 {len(tasks)}개 / 완료 {done_count}개 / 미완료 {count_pending()}개 / 달성률 {rate:.0f}%")#전체,완료,미완료 개수와 소수점 없는 달성률을 상태줄에 표시
 
root = tk.Tk() #tkinter의 Tk()를 사용하여 프로그램의 기본창을 생성함
root.title("할 일 관리 프로그램") #프로그램 창의 제목을 "할 일 관리 프로그램"으로 설정함
root.geometry("380x440") #프로그램의 초기 창 크기를 가로 380픽셀, 세로 440픽셀로 설정함
 
title_label = tk.Label(root, text="할 일 목록", font=("맑은 고딕", 14, "bold")) #프로그램 창에 "할 일 목록"이라는 제목 라벨을 생성하고 글꼴을 "맑은 고딕", 크기 14, 굵게 설정함
title_label.pack(pady=8) #pack을 사용하여 제목 라벨 배치 위 아래 여백 각각 8픽셀로 설정
 
entry = tk.Entry(root, width=30, font=("맑은 고딕", 11)) #할 일를 입력할 입력창 생성하고 너비를 30문자 단위글꼴을 맑은 고딕 11포인트로 설정
entry.pack(pady=4) #pack을 사용하여 입력창을 배치하고 위 아래 여백 각각 4픽셀로 설정
entry.bind("<Return>", lambda event: add_task()) #입력창에서 엔터키를 누르면 lambda 함수를 사용하여 add_task() 함수가 실행 되도록 이벤트를 연결함

 
button_frame = tk.Frame(root) #여러 버튼을 하나늬 영역에 배치하기 위해 Frame을 생성함
button_frame.pack(pady=4) #pack을 사용하여 버튼 프레임을 배치하고 위 아래 여백 각각 4픽셀로 설정
tk.Button(button_frame, text="추가", width=8, command=add_task).grid(row=0, column=0, padx=3)#너비 8인 추가버튼을 생성하고 add_task() 함수와 연결하여 0행0열에 좌 우 여백 각각 3픽셀로 배치함
tk.Button(button_frame, text="완료 표시", width=8, command=toggle_done).grid(row=0, column=1, padx=3) #너비 8인 완료표시 버튼을 생성하고 toggle_done() 함수와 연결하여 0행2열에 좌 우 여백 각각 3픽셀로 배치함
tk.Button(button_frame, text="삭제", width=8, command=delete_task).grid(row=0, column=2, padx=3) #너비 8인 삭제 버튼을 생성하고 delete_task() 함수와 연결하여 0행2열에 좌 우 여백 각각 3픽셀로 배치함
tk.Button(button_frame, text="완료 항목 지우기", width=18, command=clear_done).grid(row=1, column=0, columnspan=3, pady=4) #너비 18인 완료 항목 지우기 버튼을 생성하고 clear_done() 함수와 연결하여 1행0열부터 3개열에 걸쳐 위 아래 여백 각각 4픽셀로 배치
 
listbox = tk.Listbox(root, width=40, height=12, font=("맑은 고딕", 11))#할 일의 목록을 표시할 Listbox를 생성하고 너비를 40문자 단위, 높이를 12행, 글꼴을 맑은 고딕 11포인트로 설정
listbox.pack(pady=6) #pack을 사용하여 Listbox를 배치하고 위 아래 여백 각각 6픽셀로 설정
 
status = tk.Label(root, text="", font=("맑은 고딕", 10)) #진행 상태를 표시 할 빈 라벨을 생성하고 글꼴을 맑은 고딕 10포인트로 설정
status.pack(pady=4) #pack을 사용하여 상태 라벨을 배치하고 위 아래 여백 각각 4픽셀로 설정
 
refresh_list() #refresh_list() 함수를 호출하여 프로그램 시작 시 목록과 초기 상태를 표시함
root.mainloop() #mainloop()를 실행하여 프로그램 창을 유지하고 버튼 클릭,키보드 입력등의 이벤트를 처리함