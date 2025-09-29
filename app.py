import streamlit as st
import json
import tempfile
import zipfile
from pathlib import Path

from converters import yolo
from utils.file_ops import make_zip, is_macos_metadata

st.set_page_config(page_title="导出工具", layout="wide")
# 创建三列布局，居中显示
left, center, right = st.columns([1, 2, 1])

with center:
    st.title("导出工具")

    # 选项卡模式
    tab1, tab2 = st.tabs(["单文件", "压缩包"])

    # ========== 单文件模式 ==========
    with tab1:
        st.subheader("单文件模式")

        uploaded_file = st.file_uploader("上传一个 JSON 文件", type=["json"], key="single_file")

        export_format = st.radio(
            "选择导出格式：",
            ("YOLO", "COCO (待实现)", "其他 (待实现)"),
            horizontal=True,
            key="single_export"
        )

        if export_format == "YOLO":
            yolo_export_format = st.radio(
                "选择 YOLO 导出格式：",
                ("标准yolo", "多边形"),
                horizontal=True,
                help="标准yolo一般用于目标检测任务，多边形一般用于实例分割任务",
                key="single_yolo_type"
            )

        if uploaded_file is not None and st.button("开始转换", key="single_start"):
            with st.spinner("正在转换，请稍候..."):
                data = json.load(uploaded_file)

                # 从 JSON 中取文件名
                txt_name = Path(data["taskParams"]["record"]["attachment"]["url"]).stem

                if export_format == "YOLO":
                    if yolo_export_format == "标准yolo":
                        txt_content = yolo.convert_Yolo(data)
                    else:
                        txt_content = yolo.convert_polyYolo(data)
                    file_name, mime_type = f"{txt_name}.txt", "text/plain"

                elif export_format == "COCO (待实现)":
                    txt_content = "xxxxxxxxxxx"
                    file_name, mime_type = "coco.json", "application/json"

                else:
                    txt_content = "xxxxxxxxxxx"
                    file_name, mime_type = "other.json", "application/json"

                st.download_button(
                    label=f"下载 {export_format} 文件",
                    data=txt_content,
                    file_name=file_name,
                    mime=mime_type,
                    key="single_download"
                )

            st.success(f"{export_format} 格式转换完成！")

    # ========== 批量模式 ==========
    with tab2:
        st.subheader("批量压缩包模式",help="上传这个压缩包需要是拆帧完成的所有任务的压缩包")

        uploaded_zip = st.file_uploader("上传需要导出的压缩包 (zip)", type=["zip"], key="batch_file")

        export_format = st.radio(
            "选择导出格式：",
            ("YOLO", "COCO (待实现)", "其他 (待实现)"),
            horizontal=True,
            key="batch_export"
        )

        if export_format == "YOLO":
            yolo_export_format = st.radio(
                "选择 YOLO 导出格式：",
                ("标准yolo", "多边形"),
                horizontal=True,
                help="标准yolo一般用于目标检测任务，多边形一般用于实例分割任务",
                key="batch_yolo_type"
            )

        if uploaded_zip is not None and st.button("开始批量转换", key="batch_start"):
            with st.spinner("正在解压并转换，请稍候..."):
                with tempfile.TemporaryDirectory() as tmpdir:
                    input_dir = Path(tmpdir) / "input"
                    output_dir = Path(tmpdir) / "output"
                    input_dir.mkdir(parents=True, exist_ok=True)
                    output_dir.mkdir(parents=True, exist_ok=True)

                    # 解压 zip
                    with zipfile.ZipFile(uploaded_zip, 'r') as zip_ref:
                        zip_ref.extractall(input_dir)

                    # 遍历所有 JSON
                    for filepath in input_dir.rglob("*.json"):
                        if is_macos_metadata(filepath.name):
                            continue

                        data = json.loads(filepath.read_text(encoding="utf-8"))

                        # 从 JSON 中取文件名
                        txt_name = Path(data["taskParams"]["record"]["attachment"]["url"]).stem

                        if export_format == "YOLO":
                            if yolo_export_format == "标准yolo":
                                txt_content = yolo.convert_Yolo(data)
                            else:
                                txt_content = yolo.convert_polyYolo(data)

                            # 保证输出目录结构
                            rel_path = filepath.relative_to(input_dir)
                            out_dir = (output_dir / rel_path).parent
                            out_dir.mkdir(parents=True, exist_ok=True)

                            out_file = out_dir / f"{txt_name}.txt"
                            out_file.write_text(txt_content, encoding="utf-8")

                    # 打包结果
                    zip_path = make_zip(str(output_dir))

                    # 提供下载
                    with open(zip_path, "rb") as f:
                        st.download_button(
                            label="下载转换结果",
                            data=f,
                            file_name="converted_results.zip",
                            mime="application/zip",
                            key="batch_download"
                        )

            st.success("批量转换完成！")
