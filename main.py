import os
import subprocess

# 配置路径
DCMDJPEG_EXE = r"E:\dcmtk-3.6.9-win64-dynamic\bin\dcmdjpeg.exe"  # 修改为你安装 dcmdjpeg.exe 的实际路径
INPUT_ROOT = r"E:\MedicalData_Cleaned"  # 原始压缩数据
TEMP_ROOT = r"E:\MedicalData_Uncompressed"  # 解压后的临时存放目录


def decompress_folder(src_folder, dst_folder):
    """
    使用 dcmdjpeg 递归解压文件夹
    注意：dcmdjpeg 通常处理单个文件，但我们可以用循环处理
    或者使用 dcmdjpeg 对整个文件夹的通配符支持（视版本而定，循环最稳妥）
    """
    if not os.path.exists(dst_folder):
        os.makedirs(dst_folder)

    files = [f for f in os.listdir(src_folder) if f.endswith('.dcm')]
    if not files:
        return

    print(f"正在解压: {src_folder} -> {dst_folder}")

    for f in files:
        src_file = os.path.join(src_folder, f)
        dst_file = os.path.join(dst_folder, f)

        # 构建命令: dcmdjpeg [输入文件] [输出文件]
        cmd = [DCMDJPEG_EXE, src_file, dst_file]

        # 执行解压
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            print(f"解压失败 {f}: {res.stderr}")


def main():
    for root, dirs, files in os.walk(INPUT_ROOT):
        # 计算对应的输出路径
        rel_path = os.path.relpath(root, INPUT_ROOT)
        target_dir = os.path.join(TEMP_ROOT, rel_path)

        # 检查是否包含 dcm 文件
        has_dcm = any(f.endswith('.dcm') for f in files)
        if has_dcm:
            decompress_folder(root, target_dir)


if __name__ == "__main__":
    main()