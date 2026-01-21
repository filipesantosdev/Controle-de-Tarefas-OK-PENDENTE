task_lista = []
def take_value(mensagem ="Digite o nome da tarefa: "):
    try:
        return input(mensagem).strip()
    except ValueError:
        return None

def validar_value_str(take_value):
    if take_value is None:
        print("Invalid task")
    elif take_value == '':
        print("Invalid task")
    else:
        return True

def add_lista(validar_value,value):
    if validar_value is True:
        task_lista.append({"Task": value, "Status": False})
    else:
        pass

def listar_task():
    for i, task in enumerate(task_lista,start=1):
        if task["Status"] is False:
            status = "PENDENTE"
        else:
            status = "OK"
        print(f"{i}- {task["Task"]} [{status}]")

def take_value_int():
    try:
       return int(input("Digite qual task deseja alterar: "))
    except ValueError:
        return None

def validar_value_int(take_value_int,minimo = 0,maximo = 9999999):
    if take_value_int is None:
        print("Invalid option")
    elif take_value_int < minimo or take_value_int > maximo:
        print(f"O valor deve ser maior que {minimo} e menor que {maximo}")
    else:
        return True
    
def report():
    OK = 0
    PEND = 0
    for task in task_lista:
        if task["Status"] == False:
            PEND += 1
        else:
            OK += 1
    print(f""" *-------- Task Report -----------*
            Total de tarefas: {len(task_lista)}
            Quantas concluídas: {OK}
            Quantas pendentes: {PEND}""")

while True:
    print("""
             1 - Adicionar tarefa
             2 - Listar tarefas
             3 - Marcar tarefa como concluída
             4 - Relatório
             0 - Sair
""")
    try:
        option = int(input("Digite a opção: "))
    except:
        print("Invalid option, please int number!")
        continue

    if option == 1:
        valor = take_value()
        add_lista(validar_value_str(valor),valor)

    elif option == 2:
        if len(task_lista) == 0:
            print("No task add, add task first!!")
        else:
            listar_task()
    
    elif option == 3:
        quantidade = len(task_lista)
        if quantidade == 0:
            print("No task add, add task first!!")
        else:
            listar_task()
            escolha = take_value_int()-1
            validacao = validar_value_int(escolha,0,quantidade)
            if validacao is True:
                if escolha >= 0 or escolha <= quantidade:
                    task_lista[escolha]["Status"] = True
                else:
                    print(f"Invalid option, please press a number entre 1 e {quantidade} ")
            else:
                print(f"Invalid option, please press a number entre 1 e {quantidade} ")
    
    elif option == 4:
        report()

    elif option == 0:
        break

    else:
        print("Option invalid, please press a number entre 0 a 4")
    






    


        
    
    
    