from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

key = get_random_bytes(16)

def encrypt_message(message):
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(message.encode(), AES.block_size))
    return cipher.iv, ciphertext

def decrypt_message(iv, ciphertext):
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)
    return plaintext.decode()


sender_message = "I am Suraj"
print("Sender (Plain Text):", sender_message)

iv, ciphertext = encrypt_message(sender_message)
print("Encrypted Message:", ciphertext)

receiver_message = decrypt_message(iv, ciphertext)
print("Receiver (Decrypted):", receiver_message)
