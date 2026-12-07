import os
LINE="Recalculating. I don't know where you are or where I am, but in 200 meters, turn left like we planned this."
out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(out,exist_ok=True)
open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(LINE)
