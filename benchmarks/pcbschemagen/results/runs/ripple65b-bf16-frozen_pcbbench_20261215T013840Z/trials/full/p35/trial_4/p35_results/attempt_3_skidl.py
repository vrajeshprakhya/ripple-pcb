from skidl import *

# ============================================================
# STM32F103C8T6 Minimum System
# ============================================================

# ---------------- Power / Ground nets ----------------
vdd3v3 = Net("VDD3V3")
gnd    = Net("GND")

# ---------------- Output interface nets ----------------
spi_sck  = Net("SPI_SCK")
spi_mosi = Net("SPI_MOSI")
spi_miso = Net("SPI_MISO")
spi_nss  = Net("SPI_NSS")
uart_tx  = Net("UART_TX")
uart_rx  = Net("UART_RX")
gpio1    = Net("GPIO1")
gpio2    = Net("GPIO2")
gpio3    = Net("GPIO3")

# ---------------- Debug nets ----------------
swdio = Net("SWDIO")
swclk = Net("SWCLK")

# ---------------- Passive templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- MCU ----------------
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# ---- Power pins ----
u1[1]  += vdd3v3   # VBAT
u1[8]  += gnd      # VSSA
u1[9]  += vdd3v3   # VDDA
u1[23] += gnd      # VSS_1
u1[24] += vdd3v3   # VDD_1
u1[35] += gnd      # VSS_2
u1[36] += vdd3v3   # VDD_2
u1[47] += gnd      # VSS_3
u1[48] += vdd3v3   # VDD_3

# ---- 100 nF decoupling on every VDD pin ----
c_vbat = C_0805(value="100nF"); c_vbat[1] += u1[1];  c_vbat[2] += gnd
c_vdda = C_0805(value="100nF"); c_vdda[1] += u1[9];  c_vdda[2] += gnd
c_vdd1 = C_0805(value="100nF"); c_vdd1[1] += u1[24]; c_vdd1[2] += gnd
c_vdd2 = C_0805(value="100nF"); c_vdd2[1] += u1[36]; c_vdd2[2] += gnd
c_vdd3 = C_0805(value="100nF"); c_vdd3[1] += u1[48]; c_vdd3[2] += gnd

# ---- Reset circuit (NRST, pin 7) ----
r_nrst = R_0805(value="10k")
r_nrst[1] += u1[7]
r_nrst[2] += vdd3v3
c_nrst = C_0805(value="100nF")
c_nrst[1] += u1[7]
c_nrst[2] += gnd

# ---- BOOT0 (pin 44) tied low for normal boot from Flash ----
r_boot0 = R_0805(value="10k")
r_boot0[1] += u1[44]
r_boot0[2] += gnd

# ---- Crystal oscillator (HSE) with load capacitors ----
c_osc1 = C_0805(value="100nF")
c_osc1[1] += u1[5]   # PD0-OSC_IN
c_osc1[2] += gnd
c_osc2 = C_0805(value="100nF")
c_osc2[1] += u1[6]   # PD1-OSC_OUT
c_osc2[2] += gnd

# ---- SWD debug interface ----
u1[34] += swdio     # PA13 - SWDIO
u1[37] += swclk     # PA14 - SWCLK

# ---- SPI1 ----
u1[14] += spi_nss   # PA4 - SPI1_NSS
u1[15] += spi_sck   # PA5 - SPI1_SCK
u1[16] += spi_miso  # PA6 - SPI1_MISO
u1[17] += spi_mosi  # PA7 - SPI1_MOSI

# ---- UART1 ----
u1[30] += uart_tx   # PA9 - USART1_TX
u1[31] += uart_rx   # PA10 - USART1_RX

# ---- GPIO outputs ----
u1[18] += gpio1     # PB0
u1[19] += gpio2     # PB1
u1[20] += gpio3     # PB2

# ---- Unused pins -> NC ----
u1[2]  += NC   # PC13
u1[3]  += NC   # PC14
u1[4]  += NC   # PC15
u1[10] += NC   # PA0
u1[11] += NC   # PA1
u1[12] += NC   # PA2
u1[13] += NC   # PA3
u1[21] += NC   # PB10
u1[22] += NC   # PB11
u1[25] += NC   # PB12
u1[26] += NC   # PB13
u1[27] += NC   # PB14
u1[28] += NC   # PB15
u1[29] += NC   # PA8
u1[32] += NC   # PA11
u1[33] += NC   # PA12
u1[38] += NC   # PA15
u1[39] += NC   # PB3
u1[40] += NC   # PB4
u1[41] += NC   # PB5
u1[42] += NC   # PB6
u1[43] += NC   # PB7
u1[45] += NC   # PB8
u1[46] += NC   # PB9

ERC()
