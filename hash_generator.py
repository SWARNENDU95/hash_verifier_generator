import hashlib  
def generate_hash(file_path, algorithm="sha256"):
    hash_object = hashlib.new(algorithm)
    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            hash_object.update(chunk)
    return hash_object.hexdigest()
if __name__ == "__main__":
    file = input("Enter file path: ")
    print("\nAvailable Algorithms")
    print("1. MD5")
    print("2. SHA1")
    print("3. SHA256")
    print("4. SHA512")
    choice = input("Choice: ")
    algorithms = {
        "1":"md5",
        "2":"sha1",
        "3":"sha256",
        "4":"sha512"
    }
    algo = algorithms.get(choice,"sha256")
    hash_value = generate_hash(file,algo)
    print("\nGenerated Hash")
    print(hash_value)