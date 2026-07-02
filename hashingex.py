import hashlib

message = input("Enter a message: ")

print("\nOriginal Message:")
print(message)

md5_hash = hashlib.md5(message.encode()).hexdigest()
print("\nMD5:")
print(md5_hash)

sha1_hash = hashlib.sha1(message.encode()).hexdigest()
print("\nSHA-1:")
print(sha1_hash)

sha256_hash = hashlib.sha256(message.encode()).hexdigest()
print("\nSHA-256:")
print(sha256_hash)
