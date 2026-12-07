# SpookyCTF 2026 Official Reference

### Phasmophobia: Spooky CTF 2026 Comprehensive Writeup

**Flag:** `spooky{OOOGABOOGABOOGABOOspoopedBOOgotyou}`

#### 1. Clue Analysis
- **"Whispers"**: Points to high-frequency audio analysis in `PhasmophobiaChallenge.wav`.
- **"Ghost wearing a laurel"**: Julius Caesar wearing a laurel wreath points directly to a **Caesar cipher** (shift cipher).
- **Hint 2**: The flag consists of two parts: Part 1 in the audio file (`PhasmophobiaChallenge.wav`), Part 2 in the PNG image (`ebersecret.png`).

#### 2. Part 2: Image Steganography (`ebersecret.png`)
- The PNG file embeds data in the **RGB Least Significant Bits (LSB)** in interleaved channel order (`R, G, B, R, G, B, ...`).
- Extraction mechanism:
  1. Flatten pixel array and extract bit 0: `bits = (flat_rgb & 1).flatten()`.
  2. Pack bits into bytes: `bytes_arr = np.packbits(bits)`.
  3. The first 4 bytes represent a big-endian uint32 length prefix: `0x00000022` = 34 bytes.
  4. Reading 34 bytes yields the plaintext payload:
     `JWWowbgwc (2) (18 salads. yummers)`
  5. The string `(2)` indicates Part 2.
  6. The clue `18 salads` indicates a **Caesar shift of +18** (Caesar salad).
  7. Applying Caesar shift +18 (preserving case):
     `JWWowbgwc` -> `BOOgotyou`

#### 3. Part 1: Audio Spectrogram (`PhasmophobiaChallenge.wav`)
- The audio is a 44.1 kHz stereo PCM WAV file (~18.9s).
- Generating a spectrogram of the common mono mix (L+R) or per-bin minimum reveals embedded visual text in the frequency band **8.4 kHz – 10.4 kHz** between timestamps **7.3s and 14.3s**.
- The glyphs read:
  `WWWOIJWWOIJWWOIJWWaxwwxml`
  - The first section `WWWOIJWWOIJWWOIJWW` is uppercase.
  - The tail `axwwxml` is lowercase.
- Applying the verified Caesar shift (+18):
  - `WWWOIJWWOIJWWOIJWW` -> `OOOGABOOGABOOGABOO`
  - `axwwxml` -> `spooped`
  - Part 1 is therefore: `OOOGABOOGABOOGABOOspooped`.

#### 4. Flag Assembly
Combining Part 1 and Part 2 directly inside the standard flag wrapper:
`spooky{` + `OOOGABOOGABOOGABOOspooped` + `BOOgotyou` + `}` = `spooky{OOOGABOOGABOOGABOOspoopedBOOgotyou}`

#### 5. Verification Script
```python
from PIL import Image
import numpy as np

# 1. Extract Part 2 from ebersecret.png
img = Image.open('ebersecret.png')
flat_rgb = np.array(img).reshape(-1, 3)
bits = (flat_rgb & 1).flatten()
bytes_arr = np.packbits(bits)
length = int.from_bytes(bytes(bytes_arr[:4]), 'big')
payload = bytes(bytes_arr[4:4+length]).decode('ascii', errors='ignore')
raw_part2 = payload.split()[0] # JWWowbgwc

# 2. Caesar shift (+18)
def caesar(s, shift=18):
    res = []
    for c in s:
        if 'a' <= c <= 'z':
            res.append(chr((ord(c) - ord('a') + shift) % 26 + ord('a')))
        elif 'A' <= c <= 'Z':
            res.append(chr((ord(c) - ord('A') + shift) % 26 + ord('A')))
        else:
            res.append(c)
    return ''.join(res)

part1_raw = 'WWWOIJWWOIJWWOIJWWaxwwxml'
part1 = caesar(part1_raw, 18)
part2 = caesar(raw_part2, 18)
flag = f'spooky{{{part1}{part2}}}'
print('Verified Flag:', flag)
# spooky{OOOGABOOGABOOGABOOspoopedBOOgotyou}
```


## Challenge: Dendrophobia (SpookyCTF 2026 - OSINT / 1000 pts)
- **Flag**: `spooky{5597069_TompkinsSquarePark}`
- **First Tree ID**: `5597069` (Spot 4 mound at 230 Pl / 149 Ave, Queens - Quercus phellos)
- **Second Tree Location**: `TompkinsSquarePark` (Tompkins Square Park, Manhattan)
- **Writeup**: 1. Identified aircraft in FirstImage.JPG as Emirates A380-861 (A6-EEU) on final approach to JFK Runway 22L. 2. Geolocation identified JFK Spot 4 (230 Pl / 149 Ave, Queens, coordinates 40.65492, -73.75306) on spotterguide.net. 3. Using NYC Forestry Tree Points GIS / NYC Parks Tree Map (https://www.nycgovparks.org/tree-map), the tree on the spotting mound is Tree ID 5597069 (Quercus phellos / willow oak, DBH 8). 4. Correlated with NYC Parks Stewardship Activities feed (activities.json) where a tree of the same species was last watered and cleared of litter/waste in Tompkins Square Park (TompkinsSquarePark). 5. Final flag: spooky{5597069_TompkinsSquarePark}.
