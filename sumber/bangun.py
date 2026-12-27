"""Merakit ulang ../index.html. Jalankan: python3 sumber/bangun.py (tanpa pustaka tambahan)."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open('app.py', encoding='utf-8').read())
exec(open('jadi.py', encoding='utf-8').read())
os.remove('SEPAHAM.dc.html')
print('Selesai: index.html')
