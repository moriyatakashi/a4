#!/usr/bin/env python3
# 日本語 <-> ふっかつのじゅもん風 (可逆)
KANA="あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをん"
def encode(s):
    out=[]
    for b in s.encode('utf-8'):
        out.append(KANA[b//len(KANA)]); out.append(KANA[b%len(KANA)])
    return ''.join(out)
def decode(s):
    bs=bytearray()
    for i in range(0,len(s),2):
        bs.append(KANA.index(s[i])*len(KANA)+KANA.index(s[i+1]))
    return bs.decode('utf-8')
if __name__=='__main__':
    import sys
    if len(sys.argv)>2 and sys.argv[1]=='-d': print(decode(sys.argv[2]))
    else: print(encode(sys.argv[1] if len(sys.argv)>1 else 'こんにちは'))
