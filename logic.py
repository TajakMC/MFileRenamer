import sys
sys.stdout.reconfigure(encoding='utf-8')
import os

def batch_rename_files(files, prefix, suffix, keep_name, replace_from, replace_to):
    # If only one file is selected and it's a directory, expand to all files in that directory
    if len(files) == 1 and os.path.isdir(files[0]):
        dir_path = files[0]
        files = [os.path.join(dir_path, f) for f in os.listdir(dir_path) if os.path.isfile(os.path.join(dir_path, f))]

    total_files = len(files)
    order_width = len(str(total_files))
    renamed = 0
    changed_files = []
    for idx, file_path in enumerate(files, 1):
        dir_name, base = os.path.split(file_path)
        name, ext = os.path.splitext(base)
        if replace_from:
            name = name.replace(replace_from, replace_to)
        if keep_name:
            new_name = f"{prefix}{name}{suffix}{ext}"
        else:
            new_name = f"{prefix}{suffix}{ext}"
        if "{OrderNo}" in new_name:
            order_str = str(idx).zfill(order_width)
            new_name = new_name.replace("{OrderNo}", order_str)
        new_path = os.path.join(dir_name, new_name)
        try:
            os.rename(file_path, new_path)
            renamed += 1
            changed_files.append(f"{base} → {new_name}")
        except Exception as e:
            return f'오류: {e}', []
    return f'{renamed}개 파일 이름 변경 완료!', changed_files
