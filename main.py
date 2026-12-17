"""Night Shift Operator mission patch: one square picture for the judge."""
import os, shutil, struct
HERE=os.path.dirname(os.path.abspath(__file__))
SOURCE=os.path.join(HERE,'patch.png')
def check(path):
    size=os.path.getsize(path); assert 0<size<=1048576,size
    with open(path,"rb") as h: head=h.read(24)
    assert head[:8]==b"\x89PNG\r\n\x1a\n"
    assert struct.unpack(">II",head[16:24])==(1024,1024)
    return size
def outdir():
    try:
        os.makedirs("/output",exist_ok=True)
        probe="/output/.writable"; open(probe,"w").write("ok"); os.remove(probe); return "/output"
    except OSError:
        os.makedirs("output",exist_ok=True); return "output"
if __name__=="__main__":
    n=check(SOURCE); dest=os.path.join(outdir(),"entry.png"); shutil.copyfile(SOURCE,dest)
    print(dest,check(dest),"bytes")
