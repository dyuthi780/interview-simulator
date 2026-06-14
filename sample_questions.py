import sqlite3
conn=sqlite3.connect("databases/questions.db")
cursor=conn.cursor()

questions = [

(
    "Python",
    "Which keyword is used to define a function in Python?",
    "func",
    "define",
    "def",
    "function",
    "C",
    "Functions are defined using the def keyword."
),

(
    "Python",
    "Which data type is used to store True or False values?",
    "Integer",
    "Boolean",
    "String",
    "List",
    "B",
    "Boolean data type stores True or False."
),

(
    "Python",
    "What is the output of len('Python')?",
    "5",
    "6",
    "7",
    "8",
    "B",
    "The string 'Python' contains 6 characters."
),

(
    "Python",
    "Which symbol is used for comments in Python?",
    "//",
    "/*",
    "#",
    "--",
    "C",
    "Single-line comments start with #."
),

(
    "Python",
    "Which of the following is a mutable data type?",
    "Tuple",
    "String",
    "List",
    "Integer",
    "C",
    "Lists can be modified after creation."
),

(
    "Python",
    "Which function is used to get user input?",
    "scan()",
    "get()",
    "input()",
    "read()",
    "C",
    "input() reads input from the user."
),

(
    "Python",
    "What is the output type of 5/2 in Python?",
    "int",
    "float",
    "string",
    "bool",
    "B",
    "Division using / returns a float."
),

(
    "Python",
    "Which keyword is used to create a class in Python?",
    "object",
    "class",
    "struct",
    "new",
    "B",
    "Classes are defined using the class keyword."
),

(
    "Python",
    "Which of the following is used to import a module?",
    "include",
    "using",
    "import",
    "require",
    "C",
    "Modules are imported using import."
),

(
    "Python",
    "Which collection stores unique elements only?",
    "List",
    "Tuple",
    "Dictionary",
    "Set",
    "D",
    "Sets do not allow duplicate elements."
)  ,
(
    "OS",
    "What is a process?",
    "Program in execution",
    "File",
    "Memory block",
    "Compiler",
    "A",
    "A process is a program in execution."
),

(
    "OS",
    "Which scheduling algorithm follows First Come First Serve?",
    "FCFS",
    "Round Robin",
    "Priority",
    "SJF",
    "A",
    "FCFS executes processes in the order they arrive."
),

(
    "OS",
    "What is a deadlock?",
    "CPU idle state",
    "Memory leak",
    "Processes waiting indefinitely for resources",
    "Process termination",
    "C",
    "Deadlock occurs when processes wait forever for resources held by each other."
),

(
    "OS",
    "Which memory management technique uses pages?",
    "Paging",
    "Spooling",
    "Scheduling",
    "Buffering",
    "A",
    "Paging divides memory into fixed-size pages."
),

(
    "OS",
    "What is the main purpose of an operating system?",
    "Compile programs",
    "Manage computer resources",
    "Design hardware",
    "Create databases",
    "B",
    "An OS manages hardware and software resources."
),

(
    "OS",
    "Which of the following is not an operating system?",
    "Linux",
    "Windows",
    "Oracle",
    "macOS",
    "C",
    "Oracle is primarily a database company/product, not an OS."
),

(
    "OS",
    "What is virtual memory?",
    "Physical RAM",
    "Secondary memory used as an extension of RAM",
    "Cache memory",
    "CPU register memory",
    "B",
    "Virtual memory allows the system to use disk space as additional memory."
),

(
    "OS",
    "Which scheduling algorithm assigns a fixed time slice to each process?",
    "FCFS",
    "SJF",
    "Round Robin",
    "Priority Scheduling",
    "C",
    "Round Robin uses a time quantum for process execution."
),

(
    "OS",
    "What is thrashing?",
    "CPU overheating",
    "Excessive paging causing performance degradation",
    "Disk formatting",
    "Process creation",
    "B",
    "Thrashing occurs when the system spends more time swapping pages than executing processes."
),

(
    "OS",
    "Which of the following is a synchronization mechanism?",
    "Semaphore",
    "Compiler",
    "Loader",
    "Assembler",
    "A",
    "Semaphores are used to synchronize processes and threads."
) ,
(
    "Python",
"What is a list?",
"Mutable collection",
"Immutable collection",
"Function",
"Module",
"A",
"Lists are mutable."
),
(
"DBMS",
"What is a Primary Key?",
"Duplicate value",
"Unique identifier",
"Foreign key",
"Index",
"B",
"Primary key uniquely identifies records."
),

(
"OS",
"What is a process?",
"Program in execution",
"File",
"Memory block",
"Compiler",
"A",
"A process is a program in execution."
),
(
    "DBMS",
    "What does DBMS stand for?",
    "Data Backup Management System",
    "Database Management System",
    "Data Building Management System",
    "Database Mapping System",
    "B",
    "DBMS stands for Database Management System."
),

(
    "DBMS",
    "Which language is used to query databases?",
    "HTML",
    "Python",
    "SQL",
    "C",
    "C",
    "SQL is used to manage and query relational databases."
),

(
    "DBMS",
    "What is a Primary Key?",
    "Duplicate value",
    "Unique identifier",
    "Foreign key",
    "Index",
    "B",
    "A primary key uniquely identifies each record in a table."
),

(
    "DBMS",
    "Which normal form removes partial dependency?",
    "1NF",
    "2NF",
    "3NF",
    "BCNF",
    "B",
    "2NF eliminates partial dependency."
),

(
    "DBMS",
    "What is a Foreign Key?",
    "A unique identifier",
    "A key used to link two tables",
    "A duplicate key",
    "An index",
    "B",
    "Foreign keys establish relationships between tables."
),

(
    "DBMS",
    "Which SQL command is used to retrieve data?",
    "INSERT",
    "UPDATE",
    "SELECT",
    "DELETE",
    "C",
    "SELECT is used to retrieve records from a table."
),

(
    "DBMS",
    "Which SQL clause is used to filter rows?",
    "ORDER BY",
    "GROUP BY",
    "WHERE",
    "HAVING",
    "C",
    "WHERE filters rows based on specified conditions."
),

(
    "DBMS",
    "What is normalization?",
    "Increasing redundancy",
    "Organizing data to reduce redundancy",
    "Deleting records",
    "Creating backups",
    "B",
    "Normalization reduces redundancy and improves data integrity."
),

(
    "DBMS",
    "Which join returns matching rows from both tables?",
    "LEFT JOIN",
    "RIGHT JOIN",
    "INNER JOIN",
    "FULL JOIN",
    "C",
    "INNER JOIN returns rows with matching values in both tables."
),

(
    "DBMS",
    "What is a transaction in DBMS?",
    "A database backup",
    "A logical unit of work",
    "A database table",
    "A query optimizer",
    "B",
    "A transaction is a sequence of operations performed as a single logical unit."
),
(
    "HR",
    "What is the best way to answer 'Tell me about yourself'?",
    "Talk only about hobbies",
    "Give a structured introduction covering education, skills, and goals",
    "Discuss personal problems",
    "Mention only your marks",
    "B",
    "A structured introduction highlighting education, skills, and career goals is preferred."
),

(
    "HR",
    "Why do interviewers ask about your strengths?",
    "To reject candidates",
    "To understand your self-awareness and suitability",
    "To test memory",
    "To check handwriting",
    "B",
    "Interviewers assess whether your strengths match the role."
),

(
    "HR",
    "What is the best response when discussing weaknesses?",
    "Claim you have none",
    "Mention a weakness and explain how you're improving it",
    "List many weaknesses",
    "Refuse to answer",
    "B",
    "Interviewers value honesty and self-improvement."
),

(
    "HR",
    "How should you answer 'Why should we hire you?'",
    "Because I need a job",
    "Because my friends work here",
    "By connecting your skills and achievements to the role",
    "Because I have no other offers",
    "C",
    "Show how your abilities can contribute to the company."
),

(
    "HR",
    "What should you do if you do not know the answer to a question?",
    "Guess randomly",
    "Stay silent",
    "Admit it politely and explain your thought process",
    "Change the topic",
    "C",
    "Honesty and logical thinking are appreciated."
),

(
    "HR",
    "What is the purpose of asking about teamwork experience?",
    "To evaluate collaboration skills",
    "To test technical knowledge",
    "To check attendance",
    "To assess typing speed",
    "A",
    "Companies want employees who can work effectively with others."
),

(
    "HR",
    "How should you explain a project during an interview?",
    "Only state the project title",
    "Describe the problem, your role, technologies used, and outcome",
    "Read the project report",
    "Talk only about team members",
    "B",
    "A clear explanation demonstrates understanding and contribution."
),

(
    "HR",
    "What is the best way to answer 'Where do you see yourself in 5 years?'",
    "I don't know",
    "Running my own company next year",
    "Discuss realistic professional growth and learning goals",
    "Retired",
    "C",
    "Interviewers look for ambition and commitment."
),

(
    "HR",
    "What is a good reason for wanting to join a company?",
    "The office is close to my home",
    "The company offers opportunities to learn and contribute",
    "I had no other options",
    "My friend forced me",
    "B",
    "Employers value candidates motivated by growth and contribution."
),

(
    "HR",
    "What is the most important thing to remember during an HR interview?",
    "Use complicated words",
    "Memorize answers exactly",
    "Be honest, confident, and professional",
    "Speak as fast as possible",
    "C",
    "Authenticity and professionalism leave a positive impression."
),
(
    "Web",
    "What does HTML stand for?",
    "Hyper Text Markup Language",
    "High Text Machine Language",
    "Hyper Transfer Markup Language",
    "Hyperlink Text Markup Language",
    "A",
    "HTML stands for Hyper Text Markup Language."
),

(
    "Web",
    "Which HTML tag is used to create a hyperlink?",
    "<link>",
    "<a>",
    "<href>",
    "<url>",
    "B",
    "The <a> tag is used to create hyperlinks."
),

(
    "Web",
    "Which CSS property is used to change text color?",
    "background-color",
    "font-style",
    "text-color",
    "color",
    "D",
    "The color property changes the text color."
),

(
    "Web",
    "Which language is primarily used to add interactivity to web pages?",
    "HTML",
    "CSS",
    "JavaScript",
    "SQL",
    "C",
    "JavaScript is used to make web pages interactive."
),

(
    "Web",
    "Which HTML tag is used to insert an image?",
    "<img>",
    "<image>",
    "<picture>",
    "<src>",
    "A",
    "The <img> tag is used to display images."
),

(
    "Web",
    "Which CSS property is used to make text bold?",
    "font-weight",
    "font-style",
    "text-decoration",
    "font-size",
    "A",
    "font-weight: bold makes text bold."
),

(
    "Web",
    "Which JavaScript keyword is used to declare a variable?",
    "var",
    "define",
    "int",
    "string",
    "A",
    "var is a JavaScript variable declaration keyword."
),

(
    "Web",
    "What does CSS stand for?",
    "Creative Style Sheets",
    "Computer Style Sheets",
    "Cascading Style Sheets",
    "Colorful Style Sheets",
    "C",
    "CSS stands for Cascading Style Sheets."
),

(
    "Web",
    "Which HTML tag is used for the largest heading?",
    "<heading>",
    "<h6>",
    "<h1>",
    "<head>",
    "C",
    "h1 represents the largest heading."
),

(
    "Web",
    "Which JavaScript function displays a popup message box?",
    "print()",
    "popup()",
    "alert()",
    "show()",
    "C",
    "alert() displays a popup message box."
),
(
    "C",
    "Who developed the C programming language?",
    "Dennis Ritchie",
    "Bjarne Stroustrup",
    "James Gosling",
    "Guido van Rossum",
    "A",
    "C was developed by Dennis Ritchie at Bell Labs."
),

(
    "C",
    "Which header file is required for printf()?",
    "stdlib.h",
    "string.h",
    "stdio.h",
    "math.h",
    "C",
    "printf() is declared in stdio.h."
),

(
    "C",
    "Which symbol is used to terminate a statement in C?",
    ".",
    ",",
    ";",
    ":",
    "C",
    "Every statement in C ends with a semicolon."
),

(
    "C",
    "Which of the following is a valid C data type?",
    "integer",
    "real",
    "float",
    "decimal",
    "C",
    "float is a valid built-in data type in C."
),

(
    "C",
    "What is the size of char in C?",
    "1 byte",
    "2 bytes",
    "4 bytes",
    "8 bytes",
    "A",
    "A char occupies 1 byte."
),

(
    "C",
    "Which loop executes at least once?",
    "for",
    "while",
    "do-while",
    "nested for",
    "C",
    "The condition is checked after execution in a do-while loop."
),

(
    "C",
    "Which operator is used to get the address of a variable?",
    "*",
    "&",
    "%",
    "#",
    "B",
    "The & operator returns the memory address of a variable."
),

(
    "C",
    "What is the correct way to declare a pointer to an integer?",
    "int ptr;",
    "pointer int ptr;",
    "int *ptr;",
    "ptr int*;",
    "C",
    "Pointers are declared using the * symbol."
),

(
    "C",
    "Which function is used to read formatted input from the keyboard?",
    "printf()",
    "scanf()",
    "gets()",
    "read()",
    "B",
    "scanf() is used to read formatted input."
),

(
    "C",
    "What is recursion?",
    "A loop inside a loop",
    "A function calling itself",
    "A variable inside a function",
    "A pointer to a function",
    "B",
    "Recursion occurs when a function calls itself."
)
]

cursor.executemany(
"INSERT INTO questions (subject, question, option_a, option_b, option_c, option_d, correct_answer, explanation) VALUES (?, ?, ?, ?, ?, ?, ?, ?)", questions
)
conn.commit()
conn.close()
print("Sample questions inserted into the database!")