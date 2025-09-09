import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector as myc
import random,string
from tkinter import scrolledtext
import keyword,re
import ast
con=myc.connect(host='localhost',user='root',password='dpss')
cur=con.cursor()
cur.execute('USE plancode')
table='''CREATE TABLE IF NOT EXISTS users(
username VARCHAR(15) UNIQUE NOT NULL, 
password VARCHAR(16) UNIQUE NOT NULL, 
user_id CHAR(8) PRIMARY KEY);'''
cur.execute(table)
con.commit()         

#MAIN WINDOW
GUI=tk.Tk()
GUI.geometry("6000x6000")
GUI.title('STATIC CODE ANALYSIS')
GUI.configure(bg="#0E2954")
font_heading=("Avenir Next",45,"bold")
font_heading2=("Sentinel Light",20,"bold","italic")
font_body=("Sentinel Light",14)
n_font=("Sentinel Light",10)
label=tk.Label(GUI,text="Static Code Analysis",font=font_body,background="#0E2954",foreground="#EFE1D1")
label.pack()
heading=tk.Label(GUI,text="Learn more about your code",font=font_heading,background="#0E2954",foreground="#EFE1D1")
heading.pack()
t=""" Code analysis is a popular software development practice performed in the early creation stages of development. 
In this process, developers examine the source code they’ve created before executing it. 
This software focuses mainly on program comprehension: understanding the program, calculating algorithmic efficiency, syntax errors, logical errors etc. 
A variable manager listing the variables used and their values is also maintained. 
Big O notation is calculated based on nested loops and recursive algorithms, which isn’t necessarily accurate and may not be able to calculate logarithmic efficiency.
There is no single code quality metric, and static code analysis usually requires multiple highly sophisticated tools. 
Here, this is done through syntactic parsing, which has its own limitations and is still being researched under computational linguistics and natural language processing.""" 

body=tk.Text(GUI,height=13,width=100,font=font_body,background="#0E2954",foreground="#DDE6ED",bd=0,wrap=tk.WORD)
body.insert(tk.END,t)
body.config(spacing1=7)  
body.config(spacing2=7)  
body.config(spacing3=7)  
body.pack()
heading2=tk.Label(GUI,text="Sign Up",font=font_heading2,background="#0E2954",foreground="#EFE1D1")
heading2.pack()
name=tk.StringVar()
code=tk.StringVar()
f=("Multiple Sans Pro Regular",16,"bold")
f2=("Multiple Sans Pro Regular",16)
n="Enter account credentials. Existing users will be logged in."
note=tk.Label(GUI,text=n,font=n_font,background="#0E2954",foreground="#A5C9CA")
note.pack()
message=scrolledtext.ScrolledText(GUI,font=font_body,background="#0E2954",foreground="#A5C9CA",bd=0,wrap=tk.WORD)

def password(p):
    N=name.get()
    C=code.get()
    upper=lower=num=sp=0
    if (len(C)>=6 and len(C)<=16)==False:
        t="\nPassword length must be between 6-16 characters."
        message.insert(tk.END,t)
        message.pack()
    for i in C:
        if i.isupper()==True:
            upper+=1 
        if i.islower()==True:
            lower+=1 
        if i.isdigit()==True:
            num+=1 
        if i in '@#!$%&*()_-+=;:""''?/':
            sp+=1 
        if upper>=1 and lower>=1 and sp>=1 and num>=1:
            v=True
            new_user(N,C)
            break
    else:
        v=False
    #Function within the Password function that checks the problem with the entered password,if any
    def verify(v):
        if v!=True:
            if upper==0:
                t=("\nPassword must include at least one uppercase character.")
                message.insert(tk.END,t)
                message.pack()
            if lower==0:
                t=("\nPassword must include at least one lowercase character.")
                message.insert(tk.END,t)
                message.pack()
            if sp==0: 
                t=("\nPassword must include at least one special character.")
                message.insert(tk.END,t)
                message.pack()
            if num==0:
                t=("\nPassword must include at least one digit.")
                message.insert(tk.END,t)
                message.pack()
            pa.delete(0,tk.END)
            na.delete(0,tk.END)       
    verify(v)
    
#Adds new users to the table
def add_user(user,code):
    r=''.join(random.choices(string.ascii_uppercase +string.digits, k=8))
    data='''INSERT INTO users(username,password,user_id) VALUES('{}','{}','{}')'''.format(user,code,r)
    cur.execute(data)
    con.commit()
#Uses all previously created user-defined functions to check the validity and existence of the entered information, add the information to the table after making the required corrections and collect user data into an object(class). 
message2=tk.Text(GUI,font=font_body,background="#0E2954",foreground="#A5C9CA",bd=0,wrap=tk.WORD)
                 
def new_user(user,CODE):
    CODE=code.get()
    user=name.get()
    check1="SELECT 1 FROM users WHERE password='{}' AND username='{}'".format(CODE,user) 
    check2="SELECT 1 FROM users WHERE password='{}'".format(CODE)
    check3="SELECT 1 FROM users WHERE username='{}'".format(user)
    test=[(1,)]
    cur.execute(check1)
    a=cur.fetchall()
    if a==test:   
        login()
    else:
        cur.execute(check2)
        b=cur.fetchall()
        if b==test:
            t=("\nPassword is already in use. Enter another password.")
            message2.insert(tk.END,t)
            message2.pack()
        else:
            cur.execute(check3)
            c=cur.fetchall()
            if c==test:
                t=("\nAccount already exists. Log in to continue.")
                message2.insert(tk.END,t)
                message2.pack()
            else:
                add_user(user,CODE)
                login()

def message_handling():
    count=0
    new_1=name.get()
    new_2=code.get()
    if new_1.strip() and new_2.strip():
        count+=1
    if count>=1:
        a=len(message.get("1.0", 'end-1c'))
        b=len(message2.get("1.0", 'end-1c'))
        if a!=0:
            message.destroy()
        elif b!=0:
            message2.destroy()
        
def verification():
    C=code.get()
    password(C)
    message_handling()


def login():
     if IDE and IDE.winfo_exists():
        IDE.deiconify()
        messagebox.showinfo("Note","""This software calculates big O notation solely based on nested loops and 
                               recursion and does not consider slicing and indexing. Kindly use it as an educational
                               tool only.""")
        IDE.lift()
    
signup=tk.Frame(GUI,background="#0E2954",width=10,height=10)
n=ttk.Label(signup,text="Username",font=f,background="#0E2954",foreground="#EFE1D1")
na=ttk.Entry(signup,textvariable=name,font=f2,background="#0E2954",foreground="#27374D")
p=ttk.Label(signup,text="Password",font=f,background="#0E2954",foreground="#EFE1D1")
pa=ttk.Entry(signup,textvariable=code,font=f2,background="#0E2954",foreground="#27374D",show="*")
sb=tk.Button(signup,text="Submit",bg='#579672',fg='white',font=f,command=verification)
n.grid(row=0,column=0)
na.grid(row=0,column=1)
p.grid(row=1,column=0)
pa.grid(row=1,column=1)
sb.grid(row=2,column=0)
signup.pack()

IDE=tk.Tk()
IDE.geometry("6000x6000")
IDE.title('CODE PROFILE')
IDE.configure(bg="#091C3B") 
font_heading=("Times New Roman",20,"bold")
f=("DejaVu Sans Mono",14)
f1=('Times New Roman',12,'bold')
#IDE
heading=tk.Label(IDE,text="Static Code Analysis",font=font_heading,background="#091C3B",foreground="#EFE1D1")
program=scrolledtext.ScrolledText(IDE ,wrap=tk.WORD,font=f, background="#EFE1D1",foreground="black",width=6000,height=4000)

#formatting
def formatting(events):
    program.tag_configure("comments",background="#EFE1D1",foreground="#390A69")
    program.tag_configure("strings",background="#EFE1D1",foreground="#701A36")
    program.tag_configure("keywords",background="#EFE1D1",foreground="#0E3496")
    program.tag_configure("functions",background="#EFE1D1",foreground="#287250")
    program.tag_configure("user defined functions",background="#EFE1D1",foreground="#CB9200")
    code=program.get("1.0",tk.END)
    for tag in program.tag_names():
        program.tag_remove(tag, "1.0", "end")
    #Comments
    lines=re.findall(r'#.*', code)
    for j in lines:
       i=j.strip()
       start="1.0"
       while True:
           start=program.search(i,start,stopindex=tk.END)
           if not start:
               break
           end = f"{start}+{len(i)}c"
           program.tag_add("comments",start,end)
           start=end
           
    #Strings
    words=re.findall(r'\".*?\"',code)
    for j in words:
            i=j.strip()
            start="1.0"
            while True:
                start=program.search(i,start,stopindex=tk.END)
                if not start:
                    break
                end = f"{start}+{len(i)}c"
                program.tag_add("strings",start,end)
                start=end
    words=code.split()
    
    #Keywords
    for j in words:
        i=j.strip()
        if keyword.iskeyword(i)==True:
            r=re.findall(rf'\b{(i)}\b',i)
            start="1.0"
            while True:
                start=program.search(r,start,stopindex=tk.END)
                if not start:
                    break
                end = f"{start}+{len(i)}c"
                program.tag_add("keywords",start,end)
                start=end

    #Functions
    functions=['print','range','eval','int','str','input','any']
    for i in functions:
        r=re.findall(rf'\b{(i)}\b',code)
        if len(r)!=0:
            start="1.0"
            while True:
                start=program.search(r,start,stopindex=tk.END)
                if not start:
                    break
                end = f"{start}+{len(i)}c"
                program.tag_add("functions",start,end)
                start=end
    
    #User Defined Functions
    c=re.split(r"[^a-zA-Z0-9_]",code)
    for j in c:
        i=j.strip()
        if i=='def':
            a=c.index(i)
            name=c[a+1]
            pattern=re.findall(rf'\b{(name)}\b',code)
            start="1.0"
            while True:
                    start=program.search(pattern,start,stopindex=tk.END)
                    if not start:
                        break
                    end = f"{start}+{len(name)}c"
                    program.tag_add("user defined functions",start,end)
                    start=end
           
program.bind('<KeyRelease>',formatting)

def literal(i):
    #constant or variable value
    VAL=None
    TYPE=None
    if isinstance(i,ast.Constant): # Constant class has parameter value
        v=i.value
        VAL=v
        TYPE='constant'
    elif isinstance(i,ast.Name):
        v=i.id
        VAL=v
        TYPE='variable'
    return (VAL,TYPE)

def keywords(i):
    if isinstance(i,ast.keyword):
        key=[]
        a=i.value
        key.append(a)
    elif isinstance(i,ast.Call): 
        #Functions like len(<str>) belong to ast.Call class
        key=[]
        a=i.func.id
        b=i.args
        for arg in b:
            x=arg.id
            key.extend([a,x])
    return key

def check(i):
    if isinstance(i,ast.Name) or isinstance(i,ast.Constant):
        b=literal(i)
        return b
    elif isinstance(i,ast.Call):
        b=keywords(i)
        return b
    

def operators(w):
    ops={}
    if isinstance(w,ast.Compare): #Single Condition
        lit=check(w.left)
        comp=w.comparators
        c=check(comp)
        v1=(lit[0],lit[1])
        v2=()
        for c in comp:
            lit=check(c)
            if None not in v1:
                v2=v2+v1
                ops[v2]=lit
        ops[v1]=c.__class__.__name__
    elif isinstance(w,ast.BinOp):
        Op=w.op
        Op=Op.__class__.__name__
        lit=check(w.left)
        lit2=check(w.right)
        if lit is not None and lit2 is not None:
            num=(lit,lit2)
            ops[Op]=num
        #For multiple operations a-b-c
        if isinstance(w.left, ast.BinOp):
            left=operators(w.left)
            right=check(w.right)
            ops[Op]=(left,right)
        
    return ops

def Assignment(i):
    l={}
    if isinstance(i,ast.Assign) or isinstance(i,ast.Expr):
        t=i.targets
        v=i.value
        targets=()
        values=()
        for j in t:
            target=literal(j)
            targets=targets+target
            if isinstance(v,ast.Name) or isinstance(v,ast.Constant):
                value=literal(v)
                values=values+value
            elif isinstance(v,ast.BinOp):
                ops=operators(v)
                values=values+(ops,)
        l[targets]=values
    return l

def check_input(i):
    if isinstance(i,ast.Assign):
        val=i.value
        tar=i.targets
        for t in tar:
            lit=literal(t)
            l=lit[0]
        if isinstance(val,ast.Call):
            att=val.func
            arg=val.args
            if att.id=='input':
                return (l,"input")
            else:
                for a in arg:
                    if isinstance(a,ast.Call):
                        return(l,val.func.id,a.func.id)
                    
def while_loop(i):
    #For while loops
    WHILE={}
    if isinstance(i,ast.While):
        w=i.test
        if isinstance(w,ast.Compare): #Single Condition
            ops=operators(w)
            WHILE['test']=ops
        elif isinstance(w,ast.BoolOp):
            a=w.values
            for j in a:
                ops=operators(j)
                WHILE['test']=ops
        a=ast.walk(i)
        for j in a:
            if isinstance(j,ast.Assign) or isinstance(j,ast.BoolOp):
                b=check(j)
                WHILE['condition']=b
    return WHILE

def for_loop(i):
    if isinstance(i,ast.For):
        FOR={}
        t=i.target
        it=i.iter
        lit=check(t)
        val=lit[0]
        FOR['targets']=val
        #iterate can be range or variable
        #if for loop iterates over a range
        if isinstance(it,ast.Call):
            if it.func.id=='range':
                l=[]
                for j in it.args:
                    if isinstance(j,ast.Call):
                        arg=check(j)
                        l.append(arg)
                        FOR['iter']=('range',l)
                    elif  isinstance(j,ast.BinOp):
                        arg=operators(j)
                        FOR['iter']=arg
                    else:
                        arg=literal(j)
                        a,b=arg[0],arg[1]
                        l.append(a)
                        FOR['iter']=('range',l)
                        FOR['iteration size']=b
        else:
            lit2=literal(it)
            l,m=lit2[0],lit2[1]
            FOR['iteration size']=m
            FOR['iter']=l
        return FOR
    
    
all_func=[]
def get_all(a):
    child=ast.iter_child_nodes(a)
    if child!=None:
        for x in child:
            if isinstance(x,ast.FunctionDef):
                all_func.append(x.name)
            get_all(x)
    return all_func

def function_def(a,i):
    all_func=get_all(a)
    if isinstance(i,ast.FunctionDef):
        functions={}
        arguments=[]
        calls=[]
        n=i.name
        a=i.args
        keyword=a.kwonlyargs
        kw_def=a.kw_defaults
        def_=a.defaults
        for j in a.args:
            arguments.append(j.arg)
        for j in keyword:
            arguments.append(j.arg)
        for j in kw_def:
            arguments.append(j.arg)
        for j in def_:
            z=literal(j)
            arguments.append(z)
        functions['Name']=n
        functions['Arguments']=arguments
        a=ast.walk(i)
        for j in a:
            if isinstance(j,ast.Call) and isinstance(j.func,ast.Name): #All function calls within a function
                func=j.func.id
                if func in all_func:
                    calls.append(func)
        functions['Function Calls']=calls      
        return functions

def visit_nodes(node,i):
    A={}
    if isinstance(i,ast.For):
        A=for_loop(i)
    elif isinstance(i,ast.While):
        A=while_loop(i)
    elif isinstance(i,ast.FunctionDef):
        A=function_def(node,i)
    if A!={}:
        return A
    
 
def traverse(node):
    hierarchy={}
    n=1
    child=ast.iter_child_nodes(node)
    if child!=None:
        for i in child:
            code_block=[]
            if isinstance(i,ast.For) or isinstance(i,ast.While) or isinstance(i,ast.FunctionDef):
                a=visit_nodes(node,i)
                if a:
                    code_block.append(a)
                hierarchy[n]=code_block
                n=n+1
                c=traverse(i)
                if c:
                    code_block.append(c)
            elif isinstance(i,ast.If):
                if_block = traverse(i)
                if if_block:
                    code_block.append(if_block)
                    hierarchy[n] = code_block
                    n += 1           
    return hierarchy

def variable_manager(node):
    assignment=[]
    INPUT=[]
    if isinstance(node,ast.Module):
        b=node.body
        for i in b:
            try:
                a=Assignment(i)
                if a:
                    assignment.append(a)
                b=check_input(i)
                if b:
                    INPUT.append(b)
            except AttributeError:
                continue
    return assignment,INPUT

def algorithms_functions(node):
    #Functions
    if 'Name' in node:
        n=node['Name']
        c=node['Function Calls']
        if n not in c:
            N='O(1)'
            return N
        if n in c: #Recursive Function
            N='O(n)'
            if len(c)==2 and c[0]==c[1]==n:
                N='O(2**n)' #Multiple Recursion
                return N
            else:
                return N
def algorithms_loops(node):
    #For Loops
    num=0
    if 'targets' in node:
        it=node['iter']
        if 'iteration size' in node:
            if node['iteration size']=='variable':
                num+=1
        if isinstance(it,dict):
            v=it.values()
            for i in v: #v is a tuple with a dictionary in it
                if isinstance(i,dict):
                    if 'variable' in i.values():
                        num+=1
                elif isinstance(i,tuple):
                    if 'variable' in i:
                        num+=1
    elif 'test' in node:
        it=node['test']
        if isinstance(it,dict):
            v=it.values()
            for i in v: #v is a tuple with a dictionary in it
                if isinstance(i,dict):
                    if 'variable' in i.values():
                        num+=1
    else:
        return None
    return num 



def big_O_notation(program):
    def nested_loops(hierarchy,depth=1):
        max_loops = 0
        if isinstance(hierarchy, dict):
            for record in hierarchy.values():
                for r in record:
                    if isinstance(r, dict):
                        condition = algorithms_loops(r)
                        if condition is not None:
                            if condition!=0:
                                max_loops = max(max_loops, depth+condition)
                            elif condition==0:
                                max_loops=0
                                continue
                            else:
                                max_loops=0
                        else:
                            child_loops = nested_loops(r,depth+1)
                            if child_loops is not None:
                                max_loops = max(max_loops, child_loops)
        return max_loops

    def user_defined_functions(hierarchy):
        complexity = 'O(1)'  # Default to O(1) if no functions or loops
        if isinstance(hierarchy, dict):
            for record in hierarchy.values():
                for r in record:
                    if isinstance(r, dict):
                        condition = algorithms_functions(r)
                        if condition is not None:
                            if condition == 'O(1)': 
                                complexity = condition
                            elif condition== 'O(2**n)':
                                complexity = condition
                                break
                            else:
                                complexity = f'{complexity} + {condition}'
                        else:
                            loops = nested_loops(r,depth=0)
                            if loops is not None:
                                if loops > 0:
                                    complexity = f'O(n**{loops})'
        return complexity

    # Get complexity from both functions and nested loops
    function_complexity = user_defined_functions(program)
    loop_complexity = nested_loops(program)
    
    # Combine complexities
    if function_complexity and loop_complexity:
        return [function_complexity]
    elif function_complexity:
        return [function_complexity]
    elif loop_complexity:
        return [f'O(n**{loop_complexity})']
    else:
        return ['O(1)']  # Default to O(1) if no loops or functions

def string_formatting(hierarchy,n=0):
    output=""
    if type(hierarchy)==dict:
        for key,value in hierarchy.items():
            output+='\n' + n * '\t' + ' ' + str(key)
            for j in value:
                if type(j)==dict:
                    for k in j.keys():
                        if type(k)!=int:
                            v=j[k]
                            if len(v)==0:
                                continue
                            output+='\n' + n * '\t' + ' ' + str(k) + ': ' + str(v)
                        else:
                            output+=string_formatting(j,n+1)
    return output
            
algorithms={
    'O(1)': 'Runtime remains constant with growth in input size',
    'O(n)': 'Runtime grows linearly with growth in input size',
    'O(n**k)': 'Runtime grows exponentially with growth in input size'}

h="""Nested loops and recursion is integral to performance consideration and are fundamental 
programming techniques.
Nested loops are used in traversal of complex s, pattern generation, combianotorial problems,
searching and sorting algorithms and matrix problems.
Recursion allows user-defined functions to call themselves within the function body. Recursive functions are
mainly used in mathematical problems like fibonacci series of factorials, divide-and-conquer algorithms,
traversing complex s, etc."""

manager="A list of variables and their values of function calls helps keep track of multiple variables used."

def generate_report():
    code=program.get("1.0",tk.END)
    font_heading=("Times New Roman",20,"bold")
    f2=('Times New Roman',20,'bold')
    fmain=('Times New Roman',40,'bold')
    report=tk.Toplevel()
    report.geometry("6000x6000")
    report.title('CODE REPORT')
    report.configure(bg="#091C3B")
    heading=tk.Label(report,text="Code Report",font=font_heading,background="#091C3B",foreground="#EFE1D1")
    
    notebook=ttk.Notebook(report)
    frame1=tk.Frame(notebook,height=4500,width=4500,bg="#091C3B")
    txt=tk.Text(frame1,font=f2,background="#579672",foreground="white",bd=0,wrap=tk.WORD)
    answer=tk.Text(frame1,font=fmain,background="#579672",foreground="white",bd=0,wrap=tk.WORD)
    
    frame2=tk.Frame(notebook,height=4500,width=4500,bg="#091C3B")
    record=scrolledtext.ScrolledText(frame2,font=f2,background="#701A36",foreground="white",bd=0,wrap=tk.WORD)
    
    frame3=tk.Frame(notebook,height=4500,width=4500,bg="#091C3B")
    variables=scrolledtext.ScrolledText(frame3,font=f2,background="#390A69",foreground="white",bd=0,wrap=tk.WORD)
    error=tk.Text(report,font=f2,background="#091C3B",foreground="#EFE1D1",bd=0,height=10,width=20)
    heading.pack(padx=10,pady=10)
    error=tk.Text(report,font=f2,background="#091C3B",foreground="#EFE1D1",bd=0,height=10,width=20)
    try:
        tree=ast.parse(code)
        hierarchy=traverse(tree)
        big_O=big_O_notation(hierarchy)
        txt.insert(tk.END,"Big O Notation\n")
        txt.insert(tk.END, f"{algorithms}\n")
        answer.insert(tk.END,big_O)
        structure=string_formatting(hierarchy)
        record.insert(tk.END, "Code Hierarchy\n")
        record.insert(tk.END, h)
        record.insert(tk.END, structure)
        variables.insert(tk.END, "Variable Manager\n")
        variables.insert(tk.END, manager)
        var=variable_manager(tree)
        for l in var:
            for e in l:
                if type(e)==dict:
                    v=''
                    for i in e.keys():
                        key=str(i)
                        value=str(e[i])
                        if len(value)==0:
                            v='\n'+key
                        else:
                            v='\n'+key+": "+value
                        variables.insert(tk.END,v)
                elif type(e)==tuple:
                    v='\n'+str(e)
                    variables.insert(tk.END,v)
                
        txt.pack()
        answer.pack()
        record.pack()
        variables.pack()
    except Exception as e:
        err=str(e)
        E=f'{err}'
        error.insert(tk.END,E)
        error.pack()
    frame1.pack(fill='both',expand=True)
    frame2.pack(fill='both',expand=True)
    frame3.pack(fill='both',expand=True)
    notebook.add(frame1,text="Big O Notation")
    notebook.add(frame2,text="Code Hierarchy")
    notebook.add(frame3,text="Variable Manager")
    notebook.pack()
    

button = tk.Button(IDE, text="Generate Report",bg='#579672',fg='white',font=f1,command=generate_report)
heading.grid(column=0, row=0, pady=10, padx=10)
program.grid(column = 0, row=1, pady = 10, padx = 10, sticky='nsew')
button.grid(row=2,column=0,sticky='s')
IDE.grid_rowconfigure(1, weight=1)
IDE.grid_columnconfigure(0, weight=1)
program.focus()
IDE.withdraw()        

GUI.mainloop()
