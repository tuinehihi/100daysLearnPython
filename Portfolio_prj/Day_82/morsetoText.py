import time
import keyboard   # pip install keyboard

MORSE_CODE_DICT = {
    '.-': 'A', '-...': 'B', '-.-.': 'C',
    '-..': 'D', '.': 'E', '..-.': 'F',
    '--.': 'G', '....': 'H', '..': 'I',
    '.---': 'J', '-.-': 'K', '.-..': 'L',
    '--': 'M', '-.': 'N', '---': 'O',
    '.--.': 'P', '--.-': 'Q', '.-.': 'R',
    '...': 'S', '-': 'T', '..-': 'U',
    '...-': 'V', '.--': 'W', '-..-': 'X',
    '-.--': 'Y', '--..': 'Z',
    '-----': '0', '.----': '1', '..---': '2',
    '...--': '3', '....-': '4', '.....': '5',
    '-....': '6', '--...': '7', '---..': '8',
    '----.': '9'
}

DOT_THRESHOLD = 0.25   # <=0.25s = dot
DASH_THRESHOLD = 0.6   # >0.25s & <=0.6s = dash
LETTER_GAP = 0.8       # >=0.8s pause => end of letter
WORD_GAP = 1.5         # >=1.5s pause => end of word

def morse_decoder():
    print("Morse Decoder (SPACE = gõ tín hiệu, Ctrl+C để thoát)")
    print(" - Tap ngắn = '.' | Giữ lâu = '-'")
    print(" - Dừng ngắn = hết ký tự | Dừng dài = hết từ")
    print(" - Nhập '......' để xóa ký tự gần nhất\n")

    sequence = ""   # .-.- của 1 ký tự
    message = ""    # chuỗi kết quả
    press_time = None
    last_release = time.time()

    try:
        while True:
            # Kiểm tra nhấn SPACE
            if keyboard.is_pressed("space"):
                if press_time is None:
                    press_time = time.time()  # bắt đầu nhấn
            else:
                # Nếu vừa thả phím
                if press_time is not None:
                    duration = time.time() - press_time
                    press_time = None
                    last_release = time.time()

                    if duration <= DOT_THRESHOLD:
                        sequence += "."
                        print(".", end="", flush=True)
                    elif duration <= DASH_THRESHOLD:
                        sequence += "-"
                        print("-", end="", flush=True)
                    else:
                        print(" (nhấn quá dài, bỏ qua) ")

                # Kiểm tra khoảng nghỉ để phân tách ký tự/từ
                gap = time.time() - last_release
                if sequence and gap >= LETTER_GAP:
                    # Nếu là mã đặc biệt xóa
                    if sequence == "......":
                        if message.strip():
                            removed = message[-1]
                            message = message[:-1]
                            print(f" [XÓA {removed}] ", flush=True)
                        else:
                            print(" [Không có gì để xóa] ", flush=True)
                        sequence = ""
                        continue

                    # Bình thường thì giải mã
                    char = MORSE_CODE_DICT.get(sequence, "?")
                    message += char
                    print(f" -> {char}", flush=True)
                    sequence = ""

                if gap >= WORD_GAP and (not sequence):
                    if message and not message.endswith(" "):
                        message += " "
                        print(" [SPACE]", flush=True)

            time.sleep(0.01)  # giảm CPU load

    except KeyboardInterrupt:
        print("\nKết quả cuối cùng:", message)


if __name__ == "__main__":
    morse_decoder()
