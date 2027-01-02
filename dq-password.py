#!/usr/bin/env python3
# 日本語をふっかつのじゅもん風に変換
KANA="あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをん"
def encode(s):
    b=s.encode('utf-8')
    return ''.join(KANA[x%len(KANA)] for x in b)
def decode(s):
    # 簡易版：長さだけ復元不可、表示用
    return f"({len(s)}文字のじゅもん)"
if __name__=='__main__':
    import sys
    print(encode(sys.argv[1] if len(sys.argv)>1 else 'こんにちは'))
