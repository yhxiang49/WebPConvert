import sys
import os
import traceback
try:
    from PIL import Image
except ImportError:
    print("错误：未检测到 Pillow 库，请运行 'pip install Pillow'")
    os.system("pause")
    sys.exit()

def convert_to_webp(input_path):
    try:
        # 支持的图片格式：PNG, JPG, JPEG
        supported_formats = ['.png', '.jpg', '.jpeg']
        file_ext = os.path.splitext(input_path)[1].lower()
        
        if file_ext not in supported_formats:
            print(f"跳过不支持的文件格式: {input_path}")
            return

        output_path = os.path.splitext(input_path)[0] + ".webp"
        
        with Image.open(input_path) as img:
            img.save(output_path, "WEBP", quality=80)
            print(f"转换成功: {output_path}")
            
    except Exception as e:
        print(f"发生错误: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # 遍历所有传入的文件路径
        for file_path in sys.argv[1:]:
            convert_to_webp(file_path)
    else:
        print("未接收到文件路径参数")
    
    # 保持窗口开启，方便看报错
    print("\n任务结束，请按任意键退出...")
    #os.system("pause")