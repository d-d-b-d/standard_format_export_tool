def convert_Yolo(data: dict) -> str:
    """
    将标注 JSON 转换为 标准YOLO 格式 (txt 内容字符串)

    Args:
        data (dict): JSON 数据 (结构由实际情况决定)

    Returns:
        str: YOLO 格式的文本 (每行一个标注)
    """
    lines = []
    
    # 获取图像尺寸 
    # 注意：这里宽高都取得json中给的宽高，如果导入的时候对宽高的处理不是获取的原始宽高，则不能使用这里的数据，要去获取实际的宽高
    width = data["taskParams"]["record"]["metadata"]["size"]["width"]
    height = data["taskParams"]["record"]["metadata"]["size"]["height"]
  
    # 处理每个标注
    for slot_child in data["result"]["annotations"][0]["slotsChildren"]:
        # 获取类别值
        class_value = slot_child["children"][0]["input"]["value"]

        # 获取矩形框顶点
        origin_v_value = slot_child["slot"]["plane"]
        x_min = origin_v_value["topLeft"]["x"]
        x_max = origin_v_value["topRight"]["x"]
        y_min = origin_v_value["topLeft"]["y"]
        y_max = origin_v_value["bottomLeft"]["y"]

        # 计算中心坐标和宽高
        x_center = (x_min + x_max) / 2
        y_center = (y_min + y_max) / 2
        width_2D = x_max - x_min
        height_2D = y_max - y_min
        
        # 归一化坐标
        x_normalized = x_center / width
        y_normalized = y_center / height
        width_normalized = width_2D / width
        height_normalized = height_2D / height
        
        # 构建YOLO格式的行
        line = f"{class_value} {x_normalized} {y_normalized} {width_normalized} {height_normalized}"
        lines.append(line)
    
    return "\n".join(lines)



def convert_polyYolo(data: dict) -> str:
    """
    将标注 JSON 转换为 polyYOLO 格式 (txt 内容字符串)

    Args:
        data (dict): JSON 数据 (结构由实际情况决定)

    Returns:
        str: YOLO 格式的文本 (每行一个标注)
    """
    lines = []
    
    # 获取图像尺寸
    width = data["taskParams"]["record"]["metadata"]["size"]["width"]
    height = data["taskParams"]["record"]["metadata"]["size"]["height"]
    
    # 获取类别映射
    items = data["taskParams"]["operators"][0]["children"][0]["inputSpecification"]["items"]
    
    # 处理每个标注
    for slot_child in data["result"]["annotations"][0]["slotsChildren"]:
        # 获取类别值
        class_value = slot_child["children"][0]["input"]["value"]
        
        # 找到类别对应的索引
        class_index = -1
        for i, item in enumerate(items):
            if item["value"] == class_value:
                class_index = i
                break
        
        if class_index == -1:
            continue  # 如果找不到类别，跳过这个标注
        
        # 获取顶点坐标
        vertices = slot_child["slot"]["vertices"]
        
        # 归一化坐标
        normalized_coords = []
        for vertex in vertices:
            x_normalized = vertex["x"] / width
            y_normalized = vertex["y"] / height
            # 将每个顶点归一化后的坐标逐个添加到本行列表末尾
            normalized_coords.extend([x_normalized, y_normalized])
        
        # 构建YOLO格式的行
        line = f"{class_index} {' '.join(map(str, normalized_coords))}"
        lines.append(line)
    
    return "\n".join(lines)

