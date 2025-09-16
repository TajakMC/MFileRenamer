import sys
sys.stdout.reconfigure(encoding='utf-8')
import os

def batch_rename_files(files, prefix, suffix, keep_name):
    # If only one file is selected and it's a directory, expand to all files in that directory
    if len(files) == 1 and os.path.isdir(files[0]):
        dir_path = files[0]
        files = [os.path.join(dir_path, f) for f in os.listdir(dir_path) if os.path.isfile(os.path.join(dir_path, f))]

    total_files = len(files)
    order_width = len(str(total_files))
    renamed = 0
    changed_files = []
    for idx, file_path in enumerate(files, 1):
        print(f"원본 파일 경로: {file_path}")
        dir_name, base = os.path.split(file_path)
        print(f"폴더명: {dir_name}, 파일명: {base}")
        name, ext = os.path.splitext(base)
        if keep_name:
            new_name = f"{prefix}{name}{suffix}{ext}"
        else:
            new_name = f"{prefix}{suffix}{ext}"
        if "{OrderNo}" in new_name:
            order_str = str(idx).zfill(order_width)
            new_name = new_name.replace("{OrderNo}", order_str)
        new_path = os.path.join(dir_name, new_name)
        print(f"변경될 파일명: {new_name}")
        print(f"변경될 전체 경로: {new_path}")
        try:
            os.rename(file_path, new_path)
            renamed += 1
            changed_files.append(f"{base} → {new_name}")
        except Exception as e:
            print(f"오류 발생: {e}")
            return f'오류: {e}', []
    return f'{renamed}개 파일 이름 변경 완료!', changed_files
