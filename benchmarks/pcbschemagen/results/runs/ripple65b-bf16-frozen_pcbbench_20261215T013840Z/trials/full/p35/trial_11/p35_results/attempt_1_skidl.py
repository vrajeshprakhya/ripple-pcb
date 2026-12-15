from skidl import *

# ============================================================
# Nets
# ============================================================
vdd3v3 = Net("VDD3V3")
gnd    = Net("GND")

# Output interface nets
spi  = Net("SPI")
uart = Net("UART")
gpio = Net("GPIO")

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# MCU
# ============================================================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# ------------------------------------------------------------
# Power supply connections
# ------------------------------------------------------------
u1[1]  += vdd3v3   # VBAT
u1[8]  += gnd      # VSSA
u1[9]  += vdd3v3   # VDDA
u1[23] += gnd      # VSS_1
u1[24] += vdd3v3   # VDD_1
u1[35] += gnd      # VSS_2
u1[36] += vdd3v3   # VDD_2
u1[47] += gnd      # VSS_3
u1[48] += vdd3v3   # VDD_3

# ------------------------------------------------------------
# Decoupling capacitors (100nF per supply pin)
# ------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += u1[9]     # VDDA
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += u1[24]    # VDD_1
c2[2] += gnd

c3 = C_0805(value="100nF")
c3[1] += u1[36]    # VDD_2
c3[2] += gnd

c4 = C_0805(value="100nF")
c4[1] += u1[48]    # VDD_3
c4[2] += gnd

# Bulk decoupling capacitor on the 3.3V rail
c5 = C_0805(value="10uF")
c5[1] += vdd3v3
c5[2] += gnd

# ------------------------------------------------------------
# Reset circuit: 10k pull-up on NRST
# ------------------------------------------------------------
r1 = R_0805(value="10k")
r1[1] += u1[7]     # NRST
r1[2] += vdd3v3

# ------------------------------------------------------------
# Boot configuration: BOOT0 and BOOT1 tied low (boot from Flash)
# ------------------------------------------------------------
u1[44] += gnd      # BOOT0
u1[20] += gnd      # BOOT1

# ------------------------------------------------------------
# Crystal oscillator pins (external 8 MHz crystal reserved)
# No crystal component available in library -> NC
# ------------------------------------------------------------
u1[3] += NC        # PC14-OSC32_IN
u1[4] += NC        # PC15-OSC32_OUT
u1[5] += NC        # PD0-OSC_IN
u1[6] += NC        # PD1-OSC_OUT

# ------------------------------------------------------------
# SWD debug interface (PA13=SWDIO, PA14=SWCLK) -> GPIO net
# ------------------------------------------------------------
u1[34] += gpio     # PA13 - SWDIO
u1[37] += gpio     # PA14 - SWCLK

# ------------------------------------------------------------
# UART (USART1): PA9=TX, PA10=RX
# ------------------------------------------------------------
u1[30] += uart     # PA9  - USART1_TX
u1[31] += uart     # PA10 - USART1_RX

# ------------------------------------------------------------
# SPI1: PA4= NSS, PA5=SCK, PA6=MISO, PA7=MOSI
# ------------------------------------------------------------
u1[14] += spi      # PA4 - SPI1_NSS
u1[15] += spi      # PA5 - SPI1_SCK
u1[16] += spi      # PA6 - SPI1_MISO
u1[17] += spi      # PA7 - SPI1_MOSI

# ------------------------------------------------------------
# General purpose GPIO pins
# ------------------------------------------------------------
u1[2]  += gpio     # PC13
u1[10] += gpio     # PA0
u1[11] += gpio     # PA1
u1[12] += gpio     # PA2
u1[13] += gpio     # PA3
u1[18] += gpio     # PB0
u1[19] += gpio     # PB1
u1[21] += gpio     # PB10
u1[22] += gpio     # PB11
u1[25] += gpio     # PB12
u1[26] += gpio     # PB13
u1[27] += gpio     # PB14
u1[28] += gpio     # PB15
u1[29] += gpio     # PA8
u1[32] += gpio     # PA11
u1[33] += gpio     # PA12
u1[38] += gpio     # PA15
u1[39] += gpio     # PB3
u1[40] += gpio     # PB4
u1[41] += gpio     # PB5
u1[42] += gpio     # PB6
u1[43] += gpio     # PB7
u1[45] += gpio     # PB8
u1[46] += gpio     # PB9

ERC()
