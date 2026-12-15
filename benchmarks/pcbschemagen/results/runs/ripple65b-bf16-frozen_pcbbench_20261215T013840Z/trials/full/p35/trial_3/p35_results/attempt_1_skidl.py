from skidl import *

# ---------------- Top-level nets ----------------
VDD3V3   = Net("VDD3V3")
GND      = Net("GND")
NRST     = Net("NRST")
OSC_IN   = Net("OSC_IN")
OSC_OUT  = Net("OSC_OUT")
SWDIO    = Net("SWDIO")
SWCLK    = Net("SWCLK")
UART_TX  = Net("UART_TX")
UART_RX  = Net("UART_RX")
SPI_SCK  = Net("SPI_SCK")
SPI_MISO = Net("SPI_MISO")
SPI_MOSI = Net("SPI_MOSI")
SPI_NSS  = Net("SPI_NSS")
GPIO1    = Net("GPIO1")
GPIO2    = Net("GPIO2")

# ---------------- MCU ----------------
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power inputs
u1[1]  += VDD3V3    # VBAT
u1[9]  += VDD3V3    # VDDA
u1[24] += VDD3V3    # VDD_1
u1[36] += VDD3V3    # VDD_2
u1[48] += VDD3V3    # VDD_3

# Ground returns
u1[8]  += GND       # VSSA
u1[23] += GND       # VSS_1
u1[35] += GND       # VSS_2
u1[47] += GND       # VSS_3

# Reset / boot
u1[7]  += NRST      # NRST
u1[44] += GND       # BOOT0 tied low (boot from Flash)

# Crystal oscillator (HSE)
u1[5]  += OSC_IN    # PD0-OSC_IN
u1[6]  += OSC_OUT   # PD1-OSC_OUT

# SWD debug
u1[34] += SWDIO     # PA13
u1[37] += SWCLK     # PA14

# UART (USART1)
u1[30] += UART_TX   # PA9
u1[31] += UART_RX   # PA10

# SPI (SPI1)
u1[14] += SPI_NSS   # PA4
u1[15] += SPI_SCK   # PA5
u1[16] += SPI_MISO  # PA6
u1[17] += SPI_MOSI  # PA7

# GPIO
u1[18] += GPIO1     # PB0
u1[19] += GPIO2     # PB1

# Unused pins (only pins that exist on LQFP-48)
u1[2]  += NC
u1[3]  += NC
u1[4]  += NC
u1[10] += NC
u1[11] += NC
u1[12] += NC
u1[13] += NC
u1[20] += NC
u1[21] += NC
u1[22] += NC
u1[25] += NC
u1[26] += NC
u1[27] += NC
u1[28] += NC
u1[29] += NC
u1[32] += NC
u1[33] += NC
u1[38] += NC
u1[39] += NC
u1[40] += NC
u1[41] += NC
u1[42] += NC
u1[43] += NC
u1[45] += NC
u1[46] += NC

# ---------------- Passives ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Reset pull-up (10k) and reset timing cap (100nF)
r1 = R_0805(value="10k")
r1[1] += NRST
r1[2] += VDD3V3

c_reset = C_0805(value="100nF")
c_reset[1] += NRST
c_reset[2] += GND

# Crystal load capacitors on OSC_IN / OSC_OUT
c_osc1 = C_0805(value="100nF")
c_osc1[1] += OSC_IN
c_osc1[2] += GND

c_osc2 = C_0805(value="100nF")
c_osc2[1] += OSC_OUT
c_osc2[2] += GND

# Power decoupling: 100nF on every VDD pin to GND
c1 = C_0805(value="100nF")   # VBAT
c1[1] += VDD3V3
c1[2] += GND

c2 = C_0805(value="100nF")   # VDDA
c2[1] += VDD3V3
c2[2] += GND

c3 = C_0805(value="100nF")   # VDD_1
c3[1] += VDD3V3
c3[2] += GND

c4 = C_0805(value="100nF")   # VDD_2
c4[1] += VDD3V3
c4[2] += GND

c5 = C_0805(value="100nF")   # VDD_3
c5[1] += VDD3V3
c5[2] += GND

ERC()
