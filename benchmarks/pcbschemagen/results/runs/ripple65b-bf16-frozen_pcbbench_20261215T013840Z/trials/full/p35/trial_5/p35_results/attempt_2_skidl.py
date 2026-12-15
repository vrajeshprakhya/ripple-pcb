from skidl import *

# ==================== Nets ====================
vdd      = Net("VDD3V3")
gnd      = Net("GND")
nreset   = Net("NRST")
osc      = Net("OSC")
swdio    = Net("SWDIO")
swclk    = Net("SWCLK")
uart_tx  = Net("UART_TX")
uart_rx  = Net("UART_RX")
spi_sck  = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
spi_nss  = Net("SPI_NSS")
gpio1    = Net("GPIO1")
gpio2    = Net("GPIO2")

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==================== MCU ====================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# ---- Power pins ----
u1[1]  += vdd    # VBAT
u1[9]  += vdd    # VDDA
u1[24] += vdd    # VDD_1
u1[36] += vdd    # VDD_2
u1[48] += vdd    # VDD_3
u1[8]  += gnd    # VSSA
u1[23] += gnd    # VSS_1
u1[35] += gnd    # VSS_2
u1[47] += gnd    # VSS_3

# ---- Decoupling: 100nF per VDD pin + 10uF bulk ----
c1 = C_0805(value="100nF"); c1[1] += u1[9];  c1[2] += gnd
c2 = C_0805(value="100nF"); c2[1] += u1[24]; c2[2] += gnd
c3 = C_0805(value="100nF"); c3[1] += u1[36]; c3[2] += gnd
c4 = C_0805(value="100nF"); c4[1] += u1[48]; c4[2] += gnd
c5 = C_0805(value="10uF");  c5[1] += vdd;    c5[2] += gnd

# ---- Reset circuit: 10k pull-up + 100nF ----
r1  = R_0805(value="10k");  r1[1] += u1[7]; r1[2] += vdd
c6  = C_0805(value="100nF"); c6[1] += u1[7]; c6[2] += gnd

# ---- BOOT0: tie low for normal boot from Flash ----
u1[44] += gnd

# ---- 8 MHz HSE crystal with 12pF load caps ----
xtal = Part("test", "CRYSTAL", footprint="test:CRYSTAL")
xtal[1] += u1[5]   # OSC_IN / PD0
xtal[2] += u1[6]   # OSC_OUT / PD1
cl1 = C_0805(value="12pF"); cl1[1] += u1[5]; cl1[2] += gnd
cl2 = C_0805(value="12pF"); cl2[1] += u1[6]; cl2[2] += gnd

# ---- SWD debug: 10k pull-ups ----
r2 = R_0805(value="10k"); r2[1] += u1[34]; r2[2] += vdd   # SWDIO / PA13
r3 = R_0805(value="10k"); r3[1] += u1[37]; r3[2] += vdd   # SWCLK / PA14

# ---- UART (USART1) ----
u1[30] += uart_tx   # PA9  / USART1_TX
u1[31] += uart_rx   # PA10 / USART1_RX

# ---- SPI1 ----
u1[14] += spi_nss   # PA4 / SPI1_NSS
u1[15] += spi_sck   # PA5 / SPI1_SCK
u1[16] += spi_miso  # PA6 / SPI1_MISO
u1[17] += spi_mosi  # PA7 / SPI1_MOSI

# ---- GPIO outputs ----
u1[18] += gpio1     # PB0
u1[19] += gpio2     # PB1

# ---- Unused pins -> NC ----
for pin in [2, 3, 4, 10, 11, 12, 13, 20, 21, 22, 25, 26, 27, 28,
            29, 32, 33, 38, 39, 40, 41, 42, 43, 45, 46]:
    u1[pin] += NC

ERC()
