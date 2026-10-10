#include <Wire.h>
#include <Adafruit_ADS1X15.h>
#include <math.h>

Adafruit_ADS1115 ads;


// ======================================================
// OUTPUT MODE
// ======================================================
//
// 0 = CSV mode for Python logger
// 1 = human-readable Arduino Serial Monitor mode
//

#define HUMAN_READABLE 0


// ======================================================
// CURRENT SENSOR
// ======================================================

const float LEM_SENSITIVITY = 0.008;   // 8 mV/A
const float UOUT_DIVIDER = 2.0;        // undo 10k/10k divider


// ======================================================
// THERMISTOR
// ======================================================

const int THERM_PIN = 16;              // Teensy pin 16 = A2

const float R_FIXED = 100000.0;        // 100k fixed resistor
const float R0 = 100000.0;             // thermistor resistance at 25 C
const float BETA = 3950.0;
const float T0 = 298.15;               // 25 C in Kelvin

const float ADC_MAX = 4095.0;          // Teensy 12-bit ADC


// ======================================================
// SETUP
// ======================================================

void setup() {

  Serial.begin(115200);

  // Teensy ADC for thermistor
  analogReadResolution(12);

  // ADS1115 for current sensor
  if (!ads.begin(0x48)) {
    Serial.println("ERROR: ADS1115 not found");
    while (1);
  }

  ads.setGain(GAIN_ONE);

  delay(1000);

#if HUMAN_READABLE == 0
  Serial.println("time_s,current_A,temp_C");
#endif
}


// ======================================================
// READ CURRENT
// ======================================================

float readCurrent(float &uout, float &uref) {

  float totalUout = 0.0;
  float totalUref = 0.0;

  for (int i = 0; i < 20; i++) {

    int16_t adcUout =
        ads.readADC_SingleEnded(0);

    int16_t adcUref =
        ads.readADC_SingleEnded(1);


    // A0 sees Uout after 10k/10k divider
    float dividedUout =
        ads.computeVolts(adcUout);

    // Undo the divider
    float measuredUout =
        dividedUout * UOUT_DIVIDER;

    // Uref goes directly to A1
    float measuredUref =
        ads.computeVolts(adcUref);


    totalUout += measuredUout;
    totalUref += measuredUref;
  }

  uout = totalUout / 20.0;
  uref = totalUref / 20.0;

  return (uout - uref) / LEM_SENSITIVITY;
}


// ======================================================
// READ TEMPERATURE
// ======================================================

float readTemperature() {

  float raw = 0.0;

  for (int i = 0; i < 20; i++) {
    raw += analogRead(THERM_PIN);
    delayMicroseconds(200);
  }

  raw /= 20.0;


  if (raw <= 0 || raw >= ADC_MAX) {
    return NAN;
  }


  // Wiring:
  //
  // 3.3V
  //   |
  // 100k fixed
  //   |
  //   +---- pin 16 / A2
  //   |
  // thermistor
  //   |
  // GND

  float resistance =
      R_FIXED * raw / (ADC_MAX - raw);


  float tempK =
      1.0 /
      (
        (1.0 / T0) +
        (1.0 / BETA) *
        log(resistance / R0)
      );


  return tempK - 273.15;
}


// ======================================================
// LOOP
// ======================================================

void loop() {

  float uout;
  float uref;

  float current =
      readCurrent(uout, uref);

  float tempC =
      readTemperature();

  float time_s =
      millis() / 1000.0;


#if HUMAN_READABLE

  // ----------------------------------------------------
  // Arduino Serial Monitor mode
  // ----------------------------------------------------

  Serial.print("Time: ");
  Serial.print(time_s, 2);
  Serial.print(" s");

  Serial.print("   Uout: ");
  Serial.print(uout, 4);
  Serial.print(" V");

  Serial.print("   Uref: ");
  Serial.print(uref, 4);
  Serial.print(" V");

  Serial.print("   Current: ");
  Serial.print(current, 3);
  Serial.print(" A");

  Serial.print("   Temp: ");
  Serial.print(tempC, 2);
  Serial.println(" C");


#else

  // ----------------------------------------------------
  // CSV mode for Python
  // ----------------------------------------------------

  Serial.print(time_s, 3);
  Serial.print(",");

  Serial.print(current, 3);
  Serial.print(",");

  Serial.println(tempC, 2);

#endif


  delay(500);
}