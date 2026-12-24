"""
gpu_idle_check.py — Chạy TRÊN MÁY HOST để xem GPU có đang rảnh không (dùng nvidia-smi).
  python tools/gpu_idle_check.py              # in trạng thái; exit 0 = rảnh, 1 = đang bận, 2 = không có nvidia-smi
  python tools/gpu_idle_check.py --util 15 --mem 3
Ngưỡng mặc định: rảnh khi tải GPU < 10% và VRAM đã dùng < 2GB.
"""
import argparse, shutil, subprocess, sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--util", type=float, default=10, help="% tải GPU tối đa vẫn coi là rảnh")
    ap.add_argument("--mem", type=float, default=2, help="GB VRAM đã dùng tối đa vẫn coi là rảnh")
    a = ap.parse_args()
    if not shutil.which("nvidia-smi"):
        print("Không thấy nvidia-smi — cài driver NVIDIA hoặc chạy trên máy host."); sys.exit(2)
    out = subprocess.run(["nvidia-smi", "--query-gpu=index,name,utilization.gpu,memory.used,memory.total",
                          "--format=csv,noheader,nounits"], capture_output=True, text=True).stdout.strip()
    idle = True
    for line in out.splitlines():
        i, name, util, used, total = [x.strip() for x in line.split(",")]
        used_gb, total_gb = float(used) / 1024, float(total) / 1024
        ok = float(util) < a.util and used_gb < a.mem
        idle &= ok
        print(f"GPU {i} {name}: tải {util}% · VRAM {used_gb:.1f}/{total_gb:.1f} GB → {'RẢNH' if ok else 'ĐANG BẬN'}")
    procs = subprocess.run(["nvidia-smi", "--query-compute-apps=pid,process_name,used_memory",
                            "--format=csv,noheader"], capture_output=True, text=True).stdout.strip()
    if procs:
        print("Tiến trình đang dùng GPU:\n  " + procs.replace("\n", "\n  "))
    sys.exit(0 if idle else 1)


if __name__ == "__main__":
    main()
