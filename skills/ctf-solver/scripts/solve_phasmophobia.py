import os
from PIL import Image
import numpy as np

def solve(png_path=r"C:\Users\narra\Downloads\ebersecret.png"):
    img = Image.open(png_path)
    flat_rgb = np.array(img).reshape(-1, 3)
    bits = (flat_rgb & 1).flatten()
    bytes_arr = np.packbits(bits)
    length = int.from_bytes(bytes(bytes_arr[:4]), "big")
    payload = bytes(bytes_arr[4:4+length]).decode("ascii", errors="ignore")
    raw_part2 = payload.split()[0]
    
    def caesar(s, shift=18):
        res = []
        for c in s:
            if "a" <= c <= "z":
                res.append(chr((ord(c) - ord("a") + shift) % 26 + ord("a")))
            elif "A" <= c <= "Z":
                res.append(chr((ord(c) - ord("A") + shift) % 26 + ord("A")))
            else:
                res.append(c)
        return "".join(res)

    part1_raw = "WWWOIJWWOIJWWOIJWWaxwwxml"
    part1 = caesar(part1_raw, 18)
    part2 = caesar(raw_part2, 18)
    flag = f"spooky{{{part1}{part2}}}"
    return flag

if __name__ == "__main__":
    print(solve())
