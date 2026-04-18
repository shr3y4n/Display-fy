#include <WiFiS3.h>
#include <ArduinoHttpClient.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

char ssid[] = "ENTER YOUR OWN";
char pass[] = "ENTER YOUR OWN";

WiFiClient wifi;
HttpClient client = HttpClient(wifi, "ENTER YOUR OWN IP", 5000); // YOUR PC IP

Adafruit_SSD1306 display(128, 64, &Wire);

void setup() {
  Serial.begin(115200);

  WiFi.begin(ssid, pass);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
  }

  display.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  display.clearDisplay();
}

void loop() {
  client.get("/line");

  String text = client.responseBody();

  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(0, 0);

  display.println(text);
  display.display();

  delay(300); // fast refresh = better sync
}
