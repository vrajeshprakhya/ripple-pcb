from skidl import *

# ============================================================
# Nets
# ============================================================
vdd   = Net("VDD3V3")
gnd   = Net("GND")
spi   = Net("SPI")
uart  = Net("UART")
gpio  = Net("GPIO")
swdio = Net("SWDIO")
swclk = Net("SWCLK")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# MCU
# ============================================================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# --- Power pins ---
u1[1]  += vdd   # VBAT
u1[8]  += gnd   # VSSA
u1[9]  += vdd   # VDDA
u1[23] += gnd   # VSS_1
u1[24] += vdd   # VDD_1
u1[35] += gnd   # VSS_2
u1[36] += vdd   # VDD_2
u1[47] += gnd   # VSS_3
u1[48] += vdd   # VDD_3

# --- 100nF decoupling on every VDD pin ---
c_vdda = C_0805(value="100nF"); c_vdda[1] += u1[9];  c_vdda[2] += gnd
c_vdd1 = C_0805(value="100nF"); c_vdd1[1] += u1[24]; c_vdd1[2] += gnd
c_vdd2 = C_0805(value="100nF"); c_vdd2[1] += u1[36]; c_vdd2[2] += gnd
c_vdd3 = C_0805(value="100nF"); c_vdd3[1] += u1[48]; c_vdd3[2] += gnd

# --- Reset circuit: 10k pull-up + 100nF ---
r_nrst = R_0805(value="10k");  r_nrst[1] += u1[7]; r_nrst[2] += vdd
c_nrst = C_0805(value="100nF"); c_nrst[1] += u1[7]; c_nrst[2] += gnd

# --- BOOT0 pull-down (normal boot from Flash) ---
r_boot = R_0805(value="10k"); r_boot[1] += u1[44]; r_boot[2] += gnd

# --- HSE crystal load capacitors on PD0/PD1 ---
c_osc1 = C_0805(value="100nF"); c_osc1[1] += u1[5]; c_osc1[2] += gnd
c_osc2 = C_0805(value="100nF"); c_osc2[1] += u1[6]; c_osc2[2] += gnd

# --- SWD debug interface ---
r_swdio = R_0805(value="10k"); r_swdio[1] += u1[34]; r_swdio[2] += vdd
r_swclk = R_0805(value="10k"); r_swclk[1] += u1[37]; r_swclk[2] += vdd
u1[34] += swdio
u1[37] += swclk

# --- UART (USART1) ---
u1[30] += uart   # PA9  USART1_TX
u1[31] += uart   # PA10 USART1_RX
r_rx   = R_0805(value="10k"); r_rx[1] += u1[31]; r_rx[2] += vdd

# --- SPI1 ---
u1[14] += spi    # PA4  SPI1_NSS
u1[15] += spi    # PA5  SPI1_SCK
u1[16] += spi    # PA6  SPI1_MISO
u1[17] += spi    # PA7  SPI1_MOSI

# --- GPIO output ---
u1[10] += gpio   # PA0
u1[18] += gpio   # PB0

# ============================================================
# Unused pins -> NC
# ============================================================
for p in [2, 3, 4, 11, 12, 13, 19, 20, 21, 22, 25, 26, 27, 28, 29,
          32, 33, 38, 39, 40, 41, 42, 43, 45, 46]:
    u1[p] += NC

ERC()
