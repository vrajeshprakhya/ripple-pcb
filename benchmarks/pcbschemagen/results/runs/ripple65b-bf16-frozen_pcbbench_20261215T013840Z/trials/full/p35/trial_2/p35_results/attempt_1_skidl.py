from skidl import *

# ===================== Nets =====================
VDD3V3 = Net("VDD3V3")
GND    = Net("GND")

# Output interface nets
SPI      = Net("SPI")        # SPI1_SCK  (PA5)
SPI_MISO = Net("SPI_MISO")   # SPI1_MISO (PA6)
SPI_MOSI = Net("SPI_MOSI")   # SPI1_MOSI (PA7)
UART     = Net("UART")       # USART1_TX (PA9)
UART_RX  = Net("UART_RX")    # USART1_RX (PA10)
GPIO     = Net("GPIO")       # PB0

# Internal nets
NRST     = Net("NRST")
OSC_IN   = Net("OSC_IN")     # HSE in  (PD0)
OSC_OUT  = Net("OSC_OUT")    # HSE out (PD1)
OSC32_IN = Net("OSC32_IN")   # LSE in  (PC14)
OSC32_OUT= Net("OSC32_OUT")  # LSE out (PC15)
SWDIO    = Net("SWDIO")      # PA13
SWCLK    = Net("SWCLK")      # PA14

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== MCU =====================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# ---- Power rails ----
u1[1]  += VDD3V3    # VBAT
u1[9]  += VDD3V3    # VDDA
u1[24] += VDD3V3    # VDD_1
u1[36] += VDD3V3    # VDD_2
u1[48] += VDD3V3    # VDD_3
u1[8]  += GND       # VSSA
u1[23] += GND       # VSS_1
u1[35] += GND       # VSS_2
u1[47] += GND       # VSS_3

# ---- Boot mode: BOOT0 low -> boot from Flash ----
u1[44] += GND

# ---- Decoupling: 100nF on every VDD pin ----
c1 = C_0805(value="100nF"); c1[1] += u1[9];  c1[2] += GND
c2 = C_0805(value="100nF"); c2[1] += u1[24]; c2[2] += GND
c3 = C_0805(value="100nF"); c3[1] += u1[36]; c3[2] += GND
c4 = C_0805(value="100nF"); c4[1] += u1[48]; c4[2] += GND

# ---- Bulk decoupling ----
c5 = C_0805(value="10uF"); c5[1] += VDD3V3; c5[2] += GND

# ---- Reset: 10k pull-up on NRST ----
r1 = R_0805(value="10k")
r1[1] += u1[7]      # NRST
r1[2] += VDD3V3

# ---- HSE crystal (8 MHz) on PD0/PD1 ----
u1[5] += OSC_IN
u1[6] += OSC_OUT
c6 = C_0805(value="100nF"); c6[1] += OSC_IN;  c6[2] += GND
c7 = C_0805(value="100nF"); c7[1] += OSC_OUT; c7[2] += GND

# ---- LSE crystal (32.768 kHz) on PC14/PC15 ----
u1[3] += OSC32_IN
u1[4] += OSC32_OUT
c8 = C_0805(value="100nF"); c8[1] += OSC32_IN;  c8[2] += GND
c9 = C_0805(value="100nF"); c9[1] += OSC32_OUT; c9[2] += GND

# ---- SWD debug interface with pull-ups ----
u1[34] += SWDIO
u1[37] += SWCLK
r2 = R_0805(value="10k"); r2[1] += SWDIO;  r2[2] += VDD3V3
r3 = R_0805(value="10k"); r3[1] += SWCLK;  r3[2] += VDD3V3

# ---- UART (USART1) ----
u1[30] += UART      # PA9  TX
u1[31] += UART_RX   # PA10 RX

# ---- SPI (SPI1) ----
u1[15] += SPI       # PA5  SCK
u1[16] += SPI_MISO  # PA6  MISO
u1[17] += SPI_MOSI  # PA7  MOSI

# ---- GPIO ----
u1[18] += GPIO      # PB0

# ---- Unused pins -> NC ----
for pin in [2, 10, 11, 12, 13, 14,
            19, 20, 21, 22,
            25, 26, 27, 28, 29,
            32, 33,
            38, 39, 40, 41, 42, 43,
            45, 46]:
    u1[pin] += NC

ERC()
