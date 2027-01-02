#!/usr/bin/env python3
# tiny OS shell
# casl A B   -> LD GR1,A / LD GR2,B / ADDA GR1,GR2  (actually computed)
# casl A - B -> LD GR1,A / LD GR2,B / SUBA GR1,GR2

def run_casl(a, op, b):
    gr = [0] * 8
    gr[1] = a          # LD GR1,a
    gr[2] = b          # LD GR2,b
    if op == "+":
        gr[1] += gr[2]  # ADDA GR1,GR2
    else:
        gr[1] -= gr[2]  # SUBA GR1,GR2
    return gr[1]

def main():
    print("tinyOS boot")
    print("commands: help echo casl exit")
    while True:
        try:
            s = input("> ").strip()
        except EOFError:
            break
        if s in ("exit", "quit"):
            break
        elif s == "help":
            print("help / echo TEXT / casl A B / casl A - B / exit")
        elif s.startswith("echo "):
            print(s[5:])
        elif s == "casl" or s.startswith("casl "):
            parts = s.split()[1:]
            try:
                if len(parts) == 2:
                    a, b = int(parts[0]), int(parts[1])
                    print(f"LD GR1,{a} / LD GR2,{b} / ADDA GR1,GR2 -> GR1={run_casl(a, '+', b)}")
                elif len(parts) == 3 and parts[1] in ("+", "-"):
                    a, b = int(parts[0]), int(parts[2])
                    opname = "ADDA" if parts[1] == "+" else "SUBA"
                    print(f"LD GR1,{a} / LD GR2,{b} / {opname} GR1,GR2 -> GR1={run_casl(a, parts[1], b)}")
                else:
                    print("usage: casl A B  /  casl A - B")
            except ValueError:
                print("usage: casl A B  /  casl A - B")
        elif s:
            print("unknown", s)

if __name__ == "__main__":
    main()
