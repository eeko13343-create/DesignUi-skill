import sys
def lum(h):
    c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4 for v in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def ratio(a,b):
    x,y=sorted([lum(a),lum(b)],reverse=True)
    return (x+0.05)/(y+0.05)
if len(sys.argv)!=2 or len(sys.argv[1].lstrip('#'))!=6:
    sys.exit('Pakai: python tokens.py "#e63946"')
a=sys.argv[1].lstrip('#').lower()
on=max(['ffffff','111111'],key=lambda t:ratio(a,t))
print(f""":root{{
  --bg:#fafaf9; --text:#18181b;
  --accent:#{a}; --on-accent:#{on};
  --space-1:4px; --space-2:8px; --space-3:16px; --space-4:32px;
  --radius:12px; --font-body:16px; --font-title:28px;
}}""")
print(f'/* kontras teks di aksen: {ratio(a,on):.2f}:1 */')
if ratio(a,'fafaf9')<4.5: print('/* PERINGATAN: jangan pakai aksen sebagai warna teks di latar terang */')
