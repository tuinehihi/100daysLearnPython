import json 

MAPPING_FILE = "MorseCodeDict.json"
def load_mapping():
    """Load Morse mapping from JSON file"""
    try:
        with open(MAPPING_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("morse_map", {})
    except FileNotFoundError:
        print(f"[!] Không tìm thấy {MAPPING_FILE}")
        return {}
    
def convertToMorse(text, morse_map):
    """Convert a string into Morse code using the provided mapping"""
    morse_code = []
    for char in text.upper():
        if char in morse_map:
            morse_code.append(morse_map[char])
        else:
            morse_code.append('?')  # Unknown characters
    return ' '.join(morse_code)

if __name__ == "__main__":
    morse_map = load_mapping()

    if not morse_map:
        print("[!] Mapping rỗng, hãy kiểm tra file JSON.")
    else:
        user_input = input("Nhập văn bản để chuyển sang Morse: ")
        result = convertToMorse(user_input, morse_map)
        print("\nMorse Code:\n", result)