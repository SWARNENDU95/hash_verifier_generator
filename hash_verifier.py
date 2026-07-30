import hashlib

def generate_hash(file_path, algorithm):

    h = hashlib.new(algorithm)

    with open(file_path,"rb") as f:

        while chunk := f.read(4096):
            h.update(chunk)

    return h.hexdigest()


def verify(file_path, original_hash, algorithm):

    new_hash = generate_hash(file_path,algorithm)

    if new_hash.lower() == original_hash.lower():
        print("\nIntegrity Verified")
        print("File has NOT been modified.")

    else:
        print("\nIntegrity FAILED")
        print("File has been altered.")

    print("\nGenerated Hash:")
    print(new_hash)


if __name__ == "__main__":

    file = input("Enter File Path : ")

    original = input("Enter Original Hash : ")

    algorithm = input("Algorithm (md5/sha1/sha256/sha512): ")

    verify(file,original,algorithm)