# Soal 6 - Aplikasi Kuis Pilihan Ganda
# Teknik Pemrograman - Sistem Informasi Semester 1

questions = [
    ["Python", "Mudah", "Fungsi untuk menampilkan output?", ["A input()", "B print()", "C show()", "D echo()"], "B"],
    ["Python", "Mudah", "Tipe data bilangan desimal?", ["A int", "B str", "C float", "D bool"], "C"],
    ["Python", "Sedang", "Hasil dari 7 // 2?", ["A 3.5", "B 3", "C 4", "D 1"], "B"],
    ["Python", "Sulit", "Hasil len([1, [2, 3], 4])?", ["A 4", "B 2", "C 3", "D error"], "C"],
    ["Umum TI", "Mudah", "Kepanjangan CPU?", ["A Central Processing Unit", "B Computer Personal Unit", "C Central Program Utility", "D Control Processing Unit"], "A"],
    ["Umum TI", "Sedang", "1 byte = berapa bit?", ["A 4", "B 8", "C 16", "D 1024"], "B"],
    ["Umum TI", "Sedang", "Protokol web yang aman?", ["A FTP", "B HTTP", "C HTTPS", "D SMTP"], "C"],
    ["Umum TI", "Sulit", "Bilangan biner dari 13?", ["A 1101", "B 1011", "C 1110", "D 1001"], "A"]
]

players = []
wrong_count = [0] * len(questions)

def show_menu():
    print("\n===== MENU UTAMA =====")
    print("1. Mulai kuis")
    print("2. Papan peringkat")
    print("3. Tambah soal (admin)")
    print("4. Statistik soal (admin)")
    print("0. Keluar")

def get_number(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Masukkan angka {minimum}-{maximum}.")
        except ValueError:
            print("Input harus berupa angka.")

def get_name():
    while True:
        name = input("Nama: ").strip()
        if name:
            return name
        print("Nama tidak boleh kosong.")

def choose_category():
    print("\n1. Python")
    print("2. Umum TI")
    print("3. Semua")
    choice = get_number("Pilih kategori: ", 1, 3)
    return ["Python", "Umum TI", "Semua"][choice - 1]

def get_score(level):
    return {"Mudah": 10, "Sedang": 20, "Sulit": 30}[level]

def get_questions(category):
    if category == "Semua":
        return list(range(len(questions)))
    return [i for i, q in enumerate(questions) if q[0] == category]

def show_question(q, number, score):
    print(f"\nSoal {number}: [{q[0]} - {q[1]}]")
    print(q[2])
    for option in q[3]:
        print(option)
    print(f"Skor sementara: {score}")

def get_answer():
    while True:
        answer = input("Jawaban (A/B/C/D atau L untuk lewati): ").strip().upper()
        if answer in ["A", "B", "C", "D", "L"]:
            return answer
        print("Jawaban hanya A, B, C, D, atau L.")

def get_predicate(correct, total):
    if total == 0:
        return "Perlu Belajar Lagi"
    percentage = correct / total * 100
    if percentage >= 85:
        return "Luar Biasa"
    elif percentage >= 70:
        return "Bagus"
    elif percentage >= 50:
        return "Cukup"
    else:
        return "Perlu Belajar Lagi"

def play_quiz():
    name = get_name()
    category = choose_category()
    indexes = get_questions(category)
    score = 0
    correct = 0
    skipped = 0
    streak = 0

    for number, index in enumerate(indexes, 1):
        q = questions[index]
        show_question(q, number, score)

        while True:
            answer = get_answer()
            if answer == "L" and skipped >= 2:
                print("Batas lewati sudah 2 kali. Soal harus dijawab.")
                continue
            break

        if answer == "L":
            skipped += 1
            streak = 0
            print("DILEWATI")
            print("Kunci jawaban:", q[4])
            continue

        if answer == q[4]:
            points = get_score(q[1])
            score += points
            correct += 1
            streak += 1
            print(f"BENAR +{points}")
            if streak == 3:
                score += 15
                print("+15 bonus beruntun")
                streak = 0
        else:
            if q[1] == "Sulit":
                score -= 10
                print("SALAH -10")
            else:
                print("SALAH +0")
            wrong_count[index] += 1
            streak = 0
            print("Kunci jawaban:", q[4])

    total = len(indexes)
    percentage = correct / total * 100 if total else 0
    predicate = get_predicate(correct, total)
    players.append([name, category, score, correct, total])

    print("\n===== HASIL KUIS =====")
    print(f"Skor {score} | Benar {correct}/{total} ({percentage:.1f}%) | {predicate}")

def show_ranking():
    if not players:
        print("Belum ada data pemain.")
        return

    # Pengurutan manual, tanpa sort() / sorted()
    ranking = list(players)
    for i in range(len(ranking)):
        for j in range(i + 1, len(ranking)):
            if ranking[j][2] > ranking[i][2]:
                ranking[i], ranking[j] = ranking[j], ranking[i]

    print("\n===== PAPAN PERINGKAT =====")
    for i, player in enumerate(ranking[:5], 1):
        print(f"{i}. {player[0]} {player[1]} {player[2]} {player[3]}/{player[4]}")

def admin_login():
    for attempt in range(3):
        pin = input("PIN admin: ")
        if pin == "admin123":
            return True
        print("PIN salah.")
    print("Terlalu banyak percobaan.")
    return False

def add_question():
    category = input("Kategori: ").strip()
    level = input("Level (Mudah/Sedang/Sulit): ").strip().title()
    while level not in ["Mudah", "Sedang", "Sulit"]:
        print("Level tidak valid.")
        level = input("Level (Mudah/Sedang/Sulit): ").strip().title()

    question = input("Soal: ").strip()
    options = []
    for letter in ["A", "B", "C", "D"]:
        options.append(f"{letter} {input(f'Pilihan {letter}: ').strip()}")

    while True:
        answer = input("Kunci (A-D): ").strip().upper()
        if answer in ["A", "B", "C", "D"]:
            break
        print("Kunci harus A-D.")

    questions.append([category, level, question, options, answer])
    wrong_count.append(0)
    print("Soal berhasil ditambahkan.")

def show_statistics():
    if not questions:
        print("Belum ada soal.")
        return

    print("\n===== STATISTIK SOAL =====")
    highest = max(wrong_count)
    for i, q in enumerate(questions):
        print(f"Soal {i + 1}: salah {wrong_count[i]} kali")

    if highest == 0:
        print("Belum ada soal yang dijawab salah.")
        return

    for i, count in enumerate(wrong_count):
        if count == highest:
            print(f'Paling sering salah: Soal {i + 1} "{questions[i][2]}" ({count} kali)')
            break

def admin_menu():
    if not admin_login():
        return

    while True:
        print("\n===== MENU ADMIN =====")
        print("1. Tambah soal")
        print("2. Statistik soal")
        print("0. Kembali")
        choice = get_number("Pilih: ", 0, 2)

        if choice == 1:
            add_question()
        elif choice == 2:
            show_statistics()
        else:
            break

def main():
    while True:
        show_menu()
        choice = get_number("Pilih menu: ", 0, 4)

        if choice == 1:
            play_quiz()
        elif choice == 2:
            show_ranking()
        elif choice == 3:
            admin_menu()
        elif choice == 4:
            if admin_login():
                show_statistics()
        else:
            print("Program selesai.")
            break

if __name__ == "__main__":
    main()
