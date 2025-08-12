import os
import base64

# 🔐 შიფრაციის ფუნქცია
def otp_encrypt(plaintext: str) -> tuple[str, str]:
    plaintext_bytes = plaintext.encode('utf-8')
    key = os.urandom(len(plaintext_bytes))
    ciphertext = bytes([b ^ k for b, k in zip(plaintext_bytes, key)])
    ciphertext_b64 = base64.b64encode(ciphertext).decode('utf-8')
    key_b64 = base64.b64encode(key).decode('utf-8')
    return ciphertext_b64, key_b64

# 🔓 გაშიფვრის ფუნქცია
def otp_decrypt(ciphertext_b64: str, key_b64: str) -> str:
    ciphertext = base64.b64decode(ciphertext_b64)
    key = base64.b64decode(key_b64)

    if len(ciphertext) != len(key):
        raise ValueError("Key length must match ciphertext length")

    decrypted_bytes = bytes([c ^ k for c, k in zip(ciphertext, key)])
    return decrypted_bytes.decode('utf-8')

# 📥 მთავარი პროგრამა
def main():
    print("🔐 One-Time Pad (OTP) შიფრაცია / გაშიფვრა")
    choice = input("აირჩიე მოქმედება (1 = შიფრაცია, 2 = გაშიფვრა): ")

    if choice == '1':
        plaintext = input("შეიყვანე ტექსტი შიფრაციისთვის: ")
        encrypted, key = otp_encrypt(plaintext)
        print("\n✅ დაშიფრული ტექსტი (base64):", encrypted)
        print("🗝️ კლავიში (base64):", key)

    elif choice == '2':
        ciphertext_b64 = input("შეიყვანე დაშიფრული ტექსტი (base64): ")
        key_b64 = input("შეიყვანე კლავიში (base64): ")
        try:
            decrypted = otp_decrypt(ciphertext_b64, key_b64)
            print("\n✅ გაშიფრული ტექსტი:", decrypted)
        except Exception as e:
            print("❌ შეცდომა:", e)
    else:
        print("⛔ არასწორი არჩევანი.")

if __name__ == "__main__":
    main()
