#!/usr/bin/env python3
# tiny OS shell
def main():
    print("tinyOS boot")
    print("commands: help echo casl exit")
    while True:
        try: s=input("> ").strip()
        except EOFError: break
        if s in ("exit","quit"): break
        elif s=="help": print("help echo casl exit")
        elif s.startswith("echo "): print(s[5:])
        elif s=="casl": print("GR1=15")
        elif s: print("unknown",s)
if __name__=="__main__": main()
