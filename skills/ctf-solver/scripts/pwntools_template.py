#!/usr/bin/env python3
"""
Universal Pwntools Exploit Template
Usage:
  python3 solve.py LOCAL
  python3 solve.py REMOTE target.host port
"""
import sys
from pwn import *

context.binary = elf = ELF('./chall', checksec=False)
context.terminal = ['tmux', 'splitw', '-h']

def start():
    if args.LOCAL:
        return process([elf.path])
    elif args.GDB:
        return gdb.debug([elf.path], gdbscript="""
            init-pwndbg
            b *main
            continue
        """)
    else:
        host = sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1'
        port = int(sys.argv[2]) if len(sys.argv) > 2 else 1337
        return remote(host, port)

p = start()

# Exploit logic here:
# offset = 40
# payload = flat({offset: elf.symbols['win']})
# p.sendline(payload)

p.interactive()
