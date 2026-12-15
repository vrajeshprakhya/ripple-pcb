from skidl import *

# =========================================================
# Nets
# =========================================================
vdd     = Net("VDD3V3")     # 3.3V input supply
gnd     = Net("GND")        # Ground
spi     = Net("SPI")        # SPI output node
uart    = Net("UART")       # UART output node
gpio    = Net("GPIO")       # GPIO output node
swdio   = Net("SWDIO")      # SWD data (PA13)
swclk   = Net("SWCLK")      # SWD clock (PA14)
osc_in  = Net("OSC_IN")     # HSE oscillator input (PD0)
osc_out = Net("OSC_OUT")    # HSE oscillator output (PD1)

# =========================================================
# Templates
# =========================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# =========================================================
# MCU
# =========================================================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# --- Power pins ---
u1[1]  += vdd      # VBAT
u1[8]  += gnd      # VSSA
u1[9]  += vdd      # VDDA
u1[23] += gnd      # VSS_1
u1[24] += vdd      # VDD_1
u1[35] += gnd      # VSS_2
u1[36] += vdd      # VDD_2
u1[47] += gnd      # VSS_3
u1[48] += vdd      # VDD_3

# --- Power supply decoupling (100nF per VDD pin) ---
c1 = C_0805(value="100nF")
c1[1] += u1[24]
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += u1[36]
c2[2] += gnd

c3 = C_0805(value="100nF")
c3[1] += u1[48]
c3[2] += gnd

c4 = C_0805(value="100nF")
c4[1] += u1[9]
c4[2] += gnd

# --- Bulk decoupling ---
c5 = C_0805(value="10uF")
c5[1] += vdd
c5[2] += gnd

# =========================================================
# Reset circuit: 10k pull-up + 100nF RC delay on NRST
# =========================================================
r_reset = R_0805(value="10k")
r_reset[1] += vdd
r_reset[2] += u1[7]        # NRST

c_reset = C_0805(value="100nF")
c_reset[1] += u1[7]        # NRST
c_reset[2] += gnd

# =========================================================
# BOOT0 pull-down (boot from Flash)
# =========================================================
r_boot0 = R_0805(value="10k")
r_boot0[1] += gnd
r_boot0[2] += u1[44]       # BOOT0

# =========================================================
# SWD debug interface
# =========================================================
u1[34] += swdio            # PA13 / SWDIO
u1[37] += swclk            # PA14 / SWCLK

# =========================================================
# Crystal oscillator (HSE)
# =========================================================
u1[5] += osc_in            # PD0 / OSC_IN
u1[6] += osc_out           # PD1 / OSC_OUT

# =========================================================
# UART1 interface
# =========================================================
u1[30] += uart             # PA9 / USART1_TX
u1[31] += uart             # PA10 / USART1_RX

# =========================================================
# SPI1 interface
# =========================================================
u1[14] += spi              # PA4 / SPI1_NSS
u1[15] += spi              # PA5 / SPI1_SCK
u1[16] += spi              # PA6 / SPI1_MISO
u1[17] += spi              # PA7 / SPI1_MOSI

# =========================================================
# GPIO outputs
# =========================================================
u1[10] += gpio             # PA0
u1[11] += gpio             # PA1
u1[12] += gpio             # PA2

# =========================================================
# Unused pins -> NC
# =========================================================
for pin in [2, 3, 4, 13, 18, 19, 20, 21, 22,
            25, 26, 27, 28, 29, 32, 33,
            38, 39, 40, 41, 42, 43, 45, 46]:
    u1[pin] += NC

ERC()
