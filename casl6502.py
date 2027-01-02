#!/usr/bin/env python3
# CASL2-ish / 6502-ish tiny emulator
# CASL: LD GR1,10 / ADDA GR1,GR2 / ST GR1,ANS / RET
# 6502: LDA #$0A / CLC / ADC #$05 / STA $0200 / BRK
import sys,re
class CPU:
    def __init__(self):
        self.gr=[0]*8; self.a=0; self.x=0; self.y=0; self.mem=[0]*65536; self.pc=0
    def run(self,lines):
        labels={}; prog=[]
        for raw in lines:
            s=raw.split(';')[0].strip()
            if not s: continue
            m=re.match(r'^(\w+):\s*(.*)$',s)
            if m: labels[m.group(1)]=len(prog); s=m.group(2)
            if s: prog.append(s)
        pc=0
        while pc<len(prog):
            s=prog[pc]; pc+=1
            parts=s.split(None,1); op=parts[0].upper(); arg=parts[1].strip() if len(parts)>1 else ''
            def val(t):
                t=t.strip()
                if t.startswith('#$'): return int(t[2:],16)
                if t.startswith('#'): return int(t[1:])
                if t.startswith('$'): return self.mem[int(t[1:],16)]
                if re.match(r'GR[0-7]$',t): return self.gr[int(t[2])]
                if t.isdigit(): return int(t)
                return self.mem[labels.get(t,0)]
            if op in ('RET','BRK','HLT'): break
            elif op=='LD': d,v=[x.strip() for x in arg.split(',')]; self.gr[int(d[2])]=val(v)
            elif op=='ST': d,v=[x.strip() for x in arg.split(',')]; self.mem[labels.get(v,0)]=self.gr[int(d[2])]
            elif op=='ADDA': d,v=[x.strip() for x in arg.split(',')]; self.gr[int(d[2])]+=val(v)
            elif op=='SUBA': d,v=[x.strip() for x in arg.split(',')]; self.gr[int(d[2])]-=val(v)
            elif op=='LDA': self.a=val(arg)
            elif op=='LDX': self.x=val(arg)
            elif op=='LDY': self.y=val(arg)
            elif op=='STA': self.mem[int(arg[1:],16) if arg.startswith('$') else labels.get(arg,0)]=self.a
            elif op=='ADC': self.a=(self.a+val(arg))&255
            elif op=='SBC': self.a=(self.a-val(arg))&255
            elif op=='INX': self.x=(self.x+1)&255
            elif op=='INY': self.y=(self.y+1)&255
            elif op=='CLC': pass
            elif op=='JMP': pc=labels[arg]
            elif op=='DC': pass
            else: print('unknown',s)
        print('GR',self.gr,'A',self.a,'X',self.x,'Y',self.y)
if __name__=='__main__':
    CPU().run(sys.stdin.read().splitlines())
