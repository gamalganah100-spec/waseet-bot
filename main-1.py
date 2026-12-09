# -*- coding: utf-8 -*-
# loader: يشغّل أكبر ملف waseet_bot*.txt في نفس الفولدر
import glob, os, sys
d = os.path.dirname(os.path.abspath(__file__))
fs = glob.glob(os.path.join(d, "waseet_bot*.txt")) + glob.glob(os.path.join(d, "waseet_bot*.py"))
if not fs:
    print("مفيش ملف waseet_bot*.txt جنب main.py", flush=True); sys.exit(1)
f = max(fs, key=os.path.getsize)
print("بشغّل الملف:", os.path.basename(f), flush=True)
src = open(f, encoding="utf-8").read()
g = {"__name__": "__main__", "__file__": f}
exec(compile(src, f, "exec"), g)
