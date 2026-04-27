我将为您提供[MatrixPanel_I2S_DMA](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-VirtualMatrixPanel_T.hpp#L48-L365)类中各个绘制方法的详细使用说明。

### 绘制基本形状的方法：

1. **[fillRect](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L556-L567)** - 绘制填充矩形
   ```cpp
   fillRect(int16_t x, int16_t y, int16_t w, int16_t h, uint16_t color)
   ```
   - `x`：矩形左上角的X坐标
   - `y`：矩形左上角的Y坐标
   - `w`：矩形宽度
   - `h`：矩形高度
   - `color`：填充颜色，使用[color565](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-VirtualMatrixPanel_T.hpp#L353-L354)函数生成，如 `display.color565(255, 0, 0)` 表示红色
   - 示例：`display.fillRect(10, 10, 20, 15, display.color565(255, 0, 0))` 绘制一个红色矩形

2. **[drawRect](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L439-L446)** - 绘制矩形边框
   ```cpp
   drawRect(int16_t x, int16_t y, int16_t w, int16_t h, uint16_t color)
   ```
   - 参数与[fillRect](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L556-L567)相同，但只绘制边框，不填充内部
   - 示例：`display.drawRect(10, 10, 20, 15, display.color565(0, 255, 0))` 绘制一个绿色矩形边框

3. **[fillCircle](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L489-L495)** - 绘制填充圆形
   ```cpp
   fillCircle(int16_t x, int16_t y, int16_t r, uint16_t color)
   ```
   - `x`：圆心的X坐标
   - `y`：圆心的Y坐标
   - `r`：圆的半径
   - `color`：填充颜色
   - 示例：`display.fillCircle(32, 32, 10, display.color565(0, 0, 255))` 绘制一个蓝色填充圆

4. **[drawCircle](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L482-L487)** - 绘制圆形边框
   ```cpp
   drawCircle(int16_t x, int16_t y, int16_t r, uint16_t color)
   ```
   - 参数与[fillCircle](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L489-L495)相同，但只绘制圆的边框
   - 示例：`display.drawCircle(32, 32, 10, display.color565(255, 255, 0))` 绘制一个青色圆边框

5. **[drawLine](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L466-L472)** - 绘制直线
   ```cpp
   drawLine(int16_t x0, int16_t y0, int16_t x1, int16_t y1, uint16_t color)
   ```
   - `x0`, `y0`：直线起点坐标
   - `x1`, `y1`：直线终点坐标
   - `color`：线条颜色
   - 示例：`display.drawLine(0, 0, 63, 63, display.color565(255, 0, 255))` 绘制一条紫色对角线

6. **[drawPixel](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L432-L437) / [drawPixelRGB888](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L504-L507)** - 绘制单个像素点
   ```cpp
   drawPixel(int16_t x, int16_t y, uint16_t color)
   drawPixelRGB888(int16_t x, int16_t y, uint8_t r, uint8_t g, uint8_t b)
   ```
   - `x`, `y`：像素点坐标
   - `color`：颜色值（[drawPixel](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L432-L437)）
   - `r`, [g](file://c:\Users\ghost.DESKTOP-9AG7KSR\Documents\PlatformIO\Projects\hub75_test\src\img\test64-esp.jpg), `b`：RGB颜色分量（[drawPixelRGB888](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L504-L507)）
   - 示例：`display.drawPixel(10, 10, display.color565(255, 255, 255))` 或 `display.drawPixelRGB888(10, 10, 255, 255, 255)`

7. **[fillScreen](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L474-L479)** - 填充整个屏幕
   ```cpp
   fillScreen(uint16_t color)
   ```
   - `color`：填充颜色
   - 示例：`display.fillScreen(display.color565(0, 0, 0))` 清屏为黑色

8. **[fillScreenRGB888](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L501-L502)** - 使用RGB888值填充整个屏幕
   ```cpp
   fillScreenRGB888(uint8_t r, uint8_t g, uint8_t b)
   ```
   - `r`, [g](file://c:\Users\ghost.DESKTOP-9AG7KSR\Documents\PlatformIO\Projects\hub75_test\src\img\test64-esp.jpg), `b`：RGB颜色分量
   - 示例：`display.fillScreenRGB888(64, 64, 64)` 填充为中等亮度的白色

9. **[drawFastVLine](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L530-L538)** - 绘制垂直线（快速）
   ```cpp
   drawFastVLine(int16_t x, int16_t y, int16_t h, uint16_t color)
   ```
   - `x`, `y`：垂直线起点坐标
   - `h`：垂直线高度
   - `color`：线条颜色
   - 示例：`display.drawFastVLine(10, 0, 64, display.color565(255, 0, 0))` 绘制一条从(10,0)开始高度为64的红色垂直线

10. **[drawFastHLine](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L541-L549)** - 绘制水平线（快速）
    ```cpp
    drawFastHLine(int16_t x, int16_t y, int16_t w, uint16_t color)
    ```
    - `x`, `y`：水平线起点坐标
    - `w`：水平线宽度
    - `color`：线条颜色
    - 示例：`display.drawFastHLine(0, 10, 64, display.color565(0, 255, 0))` 绘制一条从(0,10)开始宽度为64的绿色水平线

### 文本显示方法：

11. **[print](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-VirtualMatrixPanel_T.hpp#L264-L265)** - 打印文本
    ```cpp
    print("text")
    ```
    - 用于在设置的光标位置显示文本
    - 示例：`display.print("Hello World")`

12. **[setCursor](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L585-L586)** - 设置文本光标位置
    ```cpp
    setCursor(int16_t x, int16_t y)
    ```
    - `x`, `y`：文本显示的起始坐标
    - 示例：`display.setCursor(5, 50)` 设置文本起始位置为(5, 50)

13. **[setTextColor](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L588-L589)** - 设置文本颜色
    ```cpp
    setTextColor(uint16_t color)
    ```
    - `color`：文本颜色
    - 示例：`display.setTextColor(display.color565(255, 255, 255))` 设置白色文本

14. **[setTextSize](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L591-L592)** - 设置文本大小
    ```cpp
    setTextSize(uint8_t size)
    ```
    - `size`：文本大小倍数（如1为正常大小，2为2倍大小）
    - 示例：`display.setTextSize(1)` 设置正常大小文本

### 颜色处理方法：

15. **[color565](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-VirtualMatrixPanel_T.hpp#L353-L354)** - 将RGB888转换为RGB565颜色格式
    ```cpp
    color565(uint8_t r, uint8_t g, uint8_t b)
    ```
    - `r`, [g](file://c:\Users\ghost.DESKTOP-9AG7KSR\Documents\PlatformIO\Projects\hub75_test\src\img\test64-esp.jpg), `b`：RGB颜色分量，范围0-255
    - 返回：RGB565格式的颜色值
    - 示例：`display.color565(255, 0, 0)` 返回红色的RGB565值

16. **[color444](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-VirtualMatrixPanel_T.hpp#L351-L352)** - 生成444颜色格式
    ```cpp
    color444(uint8_t r, uint8_t g, uint8_t b)
    ```
    - `r`, [g](file://c:\Users\ghost.DESKTOP-9AG7KSR\Documents\PlatformIO\Projects\hub75_test\src\img\test64-esp.jpg), `b`：RGB颜色分量，范围0-15（4位颜色）
    - 返回：RGB444格式的颜色值
    - 示例：`display.color444(15, 0, 0)` 返回红色的RGB444值

### 控制方法：

17. **[clearScreen](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-VirtualMatrixPanel_T.hpp#L247-L247)** - 清空屏幕
    ```cpp
    clearScreen()
    ```
    - 清空显示内容，通常等同于填充黑色
    - 示例：`display.clearScreen()`

18. **[setBrightness](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L415-L416)** - 设置亮度
    ```cpp
    setBrightness(uint8_t b)
    ```
    - `b`：亮度值，范围0-255
    - 示例：`display.setBrightness(100)` 设置中等亮度

### 使用数组表示图像的方法

除了使用[fillRect](file:///c%3A/Users/ghost.DESKTOP-9AG7KSR/Documents/PlatformIO/Projects/hub75_test/lib/ESP32-HUB75-MatrixPanel-I2S-DMA.h#L556-L567)绘制图像外，您还可以使用数组格式来表示图像数据：

11. **数组转图像** - 使用预定义的数组来绘制图像
    ```cpp
    // 假设你有一个Img类型的数组
    extern Img imgArray[IMG_ARRAY_SIZE];
    extern int IMG_ARRAY_SIZE;
    
    // 绘制数组表示的图像
    void drawArrayAsImage(Img* imgArray, int count) {
      for (int i = 0; i < count; i++) {
        display.drawPixel(imgArray[i].getX(), imgArray[i].getY(), imgArray[i].getColor());
      }
    }
    ```

    - `imgArray`：包含图像数据的数组
    - `count`：数组中的元素数量
    - 示例：`drawArrayAsImage(imgArray, IMG_ARRAY_SIZE)` 绘制整个数组表示的图像

12. **压缩数组转图像** - 使用仅包含非黑色像素的压缩数组
    ```cpp
    // 使用压缩数组（仅包含非黑色像素）
    extern Img compressedImgArray[COMPRESSED_IMG_ARRAY_SIZE];
    extern int COMPRESSED_IMG_ARRAY_SIZE;
    
    // 绘制压缩数组表示的图像
    drawArrayAsImage(compressedImgArray, COMPRESSED_IMG_ARRAY_SIZE);
    ```

    - `compressedImgArray`：包含非黑色像素的压缩数组
    - 优点：节省内存空间，特别是对于大部分是黑色背景的图像

### 图像转换工具

项目中提供了Python脚本用于将图像文件转换为适用于HUB75 LED矩阵的格式：

1. **convert_image_array.py** - 将图像转换为fillRect命令
    ```bash
    python convert_image_array.py input.jpg output.txt
    python convert_image_array.py input.jpg output.txt --optimized  # 优化版本
    python convert_image_array.py input.jpg output.txt --scale 0.5 # 缩放图像
    ```

2. **convert_img_to_array.py** - 将图像转换为数组格式（新功能）
    ```bash
    python convert_img_to_array.py input.jpg output.h
    python convert_img_to_array.py input.jpg output.h --compressed  # 压缩版本
    ```

这些方法都是基于Adafruit GFX库实现的，但经过了优化以适应HUB75 LED矩阵面板的特性。在使用这些方法时，请注意坐标系统，(0,0)通常位于左上角，x轴向右递增，y轴向下递增。


## 图片转换像素点
python convert_image.py src/img/fenzheng.png src/img/test64-esp_converted.txt --optimized
python convert_image.py src/img/esp32-img.jpg src/img/test64-esp_converted.txt

python split_gif.py src/img/esp32.gif src/img/gif output.txt