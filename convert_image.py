#!/usr/bin/env python3
"""
将 JPG/PNG 图片转换为 TFT_eSPI 可用的 C 数组格式 (RGB565)
使用方法: python convert_image.py <image_file> <output_header_file>
例如: python convert_image.py esp32-img.jpg esp32_img.h
"""

import sys
from PIL import Image
import struct

def rgb_to_rgb565(r, g, b):
    """将 RGB888 转换为 RGB565"""
    r = (r >> 3) & 0x1F
    g = (g >> 2) & 0x3F
    b = (b >> 3) & 0x1F
    return (r << 11) | (g << 5) | b

def convert_image(input_file, output_file, target_width=None, target_height=None):
    """转换图片为 C 数组"""
    # 打开图片
    img = Image.open(input_file)
    
    # 转换为 RGB 模式
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    # 如果指定了目标尺寸，进行缩放
    if target_width and target_height:
        img = img.resize((target_width, target_height), Image.LANCZOS)
        print(f"图片已缩放至: {target_width}x{target_height}")
    else:
        # 获取原始尺寸
        width, height = img.size
        print(f"图片原始尺寸: {width}x{height}")
    
    # 获取最终尺寸
    width, height = img.size
    
    # 转换为 RGB565
    pixels = []
    for y in range(height):
        for x in range(width):
            r, g, b = img.getpixel((x, y))
            rgb565 = rgb_to_rgb565(r, g, b)
            pixels.append(rgb565)
    
    # 生成 C 头文件
    import os
    var_name = os.path.basename(output_file).replace('.h', '').replace('-', '_').replace('.', '_')
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"#ifndef {var_name.upper()}_H\n")
        f.write(f"#define {var_name.upper()}_H\n\n")
        f.write(f"#include <pgmspace.h>\n\n")
        f.write(f"#define IMG_WIDTH {width}\n")
        f.write(f"#define IMG_HEIGHT {height}\n\n")
        f.write(f"// 图片数据 (RGB565 格式)\n")
        f.write(f"const uint16_t {var_name}[] PROGMEM = {{\n")
        
        # 每行 12 个数据
        for i, pixel in enumerate(pixels):
            if i % 12 == 0:
                f.write("  ")
            f.write(f"0x{pixel:04X}")
            if i < len(pixels) - 1:
                f.write(", ")
            if (i + 1) % 12 == 0:
                f.write("\n")
        
        f.write("\n};\n\n")
        f.write(f"#endif // {var_name.upper()}_H\n")
    
    print(f"转换完成！输出文件: {output_file}")
    print(f"数组大小: {len(pixels)} 像素 ({len(pixels) * 2} 字节)")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("用法: python convert_image.py <input_image> <output_header> [width] [height]")
        print("例如: python convert_image.py esp32-img.jpg esp32_img.h 240 240")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    # 解析目标尺寸（可选）
    target_width = int(sys.argv[3]) if len(sys.argv) > 3 else None
    target_height = int(sys.argv[4]) if len(sys.argv) > 4 else None
    
    try:
        convert_image(input_file, output_file, target_width, target_height)
    except Exception as e:
        print(f"错误: {e}")
        sys.exit(1)
