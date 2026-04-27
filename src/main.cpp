#include <TFT_eSPI.h> // 引入TFT_eSPI库
#include <SPI.h>
#include "esp32_img.h" // 包含图片数据

TFT_eSPI tft = TFT_eSPI(); // 创建TFT对象

uint16_t evacolor = tft.color565(0,0,0); //rgb

const int maxDrops = 30;
int dropX[maxDrops];
int dropY [maxDrops];
char randomC[maxDrops];
int dropSpeed [maxDrops];

void setup() {
  // put your setup code here, to run once:
  tft.init();//初始化屏幕
  tft.setRotation(0);//屏幕旋转方向
  tft.fillScreen(evacolor);//屏幕底色
  tft.setTextSize(1); //文本大小
  tft.setTextColor(TFT_DARKGREEN);//文字深绿色
  tft.setCursor(10,10);//设置打印文字位置

  randomSeed(analogRead(0));
  for (int i= 0; i < maxDrops; i++) {
  dropX[i] = random(0, tft.width());
  dropY[i] = -random(0, tft.height());
  randomC[i] = char(random(32,126));
  dropSpeed[i] = random(1,5);
  }
}

void loop() {
  tft.fillScreen(evacolor);//屏幕底色
  for (int i= 0; i< maxDrops; i++){
    tft.setCursor(dropX[i], dropY[i]);
    tft.println(randomC[i]);
    dropY[i] = dropY[i] + dropSpeed[i];
    if (dropY[i] > tft.height()){
      dropY[i] = -random(0, tft.height());
      dropX[i] = random(0, tft.width());
      randomC[i] = char(random(32,126));
    }
  }
  
  delay(30); //延迟100毫秒，0.1秒
}