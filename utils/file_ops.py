from pathlib import Path
from typing import Union
import zipfile

def make_zip(output_dir: Union[str, Path]) -> Path:
    """把文件夹打包成 zip"""
    output_dir = Path(output_dir)
    zip_path = output_dir.with_suffix(".zip")
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for file in output_dir.rglob("*"):
            if file.is_file():
                arcname = file.relative_to(output_dir)
                zipf.write(file, arcname)
    return zip_path

def is_macos_metadata(path: Union[str, Path]) -> bool:
    """判断是否为 macOS 元数据文件"""
    path = Path(path)
    return (
        "__MACOSX" in path.parts or
        path.name.startswith("._") or
        path.name == ".DS_Store"
    )
