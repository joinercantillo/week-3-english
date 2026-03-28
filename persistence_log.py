print('welcome to a Team Daily Status')
status_map = {
    1: 'identify', 2: 'in analysis', 3: 'waiting for a third party',
    4: 'scaled', 5: 'workaround', 6: 'resolved'
}

while True:
    # 1. Entrada del bloqueador
    dayly = input('\nenter the daily blocker (or type "exit" to quit): ').strip()
    if dayly.lower() == 'exit':
        break
    if not dayly:
        print(">> Error: blocker name cannot be empty")
        continue

    # 2. Entrada del estado con validación
    try:
        print("1:identify | 2:in analysis | 3:waiting | 4:scaled | 5:workaround | 6:resolved")
        status_input = int(input('enter status number: '))
        
        if status_input not in status_map:
            print(">> Error: select a number between 1 and 6")
            continue
    except ValueError:
        print(">> Error: you must enter a NUMBER")
        continue

    status_text = status_map[status_input]

    # 3. Escritura inmediata (Uso de 'with' asegura el guardado/flush)
    with open('database.txt', 'a', encoding='utf-8') as file:
        file.write(f"blocker: {dayly} | status: {status_text}\n")
    
    print("✓ Saved successfully")

    # 4. Lectura para confirmar
    print("\n--- Current Database Content ---")
    try:
        with open('database.txt', 'r', encoding='utf-8') as files:
            print(files.read())
    except FileNotFoundError:
        print("Database file not found yet.")

#The implementation effectively uses the 'with' statement for context management,ensuring that 'database.txt' is automatically closed after each read and write operation, preventing data corruption. By utilizing the 'a' (append) mode, the application maintains persistent storage of daily blockers without overwriting previous records. This approach follows Python best practices for file handling and ensures data integrity during terminal-based communication and status tracking. 





