def rotl32(x, r):
    r &= 31
    return ((x << r) | (x >> (32 - r))) & 0xFFFFFFFF

def mix32(x):
    x = (x ^ rotl32(x, 7)) & 0xFFFFFFFF
    x = (x + 0x9E3779B9) & 0xFFFFFFFF
    x = (x ^ (x >> 16)) & 0xFFFFFFFF
    x = (x * 0x85EBCA6B) & 0xFFFFFFFF
    x = (x ^ (x >> 13)) & 0xFFFFFFFF
    x = (x * 0xC2B2AE35) & 0xFFFFFFFF
    x = (x ^ (x >> 16)) & 0xFFFFFFFF
    return x

# من التاسك السابق، القيمة الصحيحة لـ KEY هي:
k = 0x449BC842
g_state = mix32(k ^ 0xDEADC0DE)

def compute_target(k):
    global g_state
    tbl = [0x1B873593, 0x85EBCA6B, 0xC2B2AE35, 0x27D4EB2F,
           0x165667B1, 0xD3A2646C, 0x9E3779B9, 0x94D049BB]
    acc = 0x31415926
    for i in range(8):
        t = tbl[i] ^ rotl32(k, i + 3)
        acc = (acc ^ mix32(t + (i * 0x1234))) & 0xFFFFFFFF
        acc = rotl32(acc, (acc ^ t) & 15)
        acc = (acc + 0x7F4A7C15) & 0xFFFFFFFF
    acc = (acc ^ mix32(g_state)) & 0xFFFFFFFF
    return acc

# Line 1: TGT_PRE_BRANCH
tgt = compute_target(k)
print(f"0x{tgt:08X}")

# Line 2: TGT_POST_BRANCH
if (tgt & 1) == 0:
    tgt ^= rotl32(k, 11)
else:
    tgt += (k ^ 0x00C0FFEE)
print(f"0x{tgt:08X}")

# Line 3: MASK
mask = mix32(k ^ 0x0BADF00D) & 0xFFFF
print(f"0x{mask:04X}")

# Line 4: SIG
sig = (tgt ^ mix32(tgt + 0xABCDEF01)) & 0xFFFF
print(f"0x{sig:04X}")
