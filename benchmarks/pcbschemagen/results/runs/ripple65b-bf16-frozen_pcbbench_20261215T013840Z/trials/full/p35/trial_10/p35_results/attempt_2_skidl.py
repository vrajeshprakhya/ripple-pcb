from skidl import *

# ============================================================
# Nets
# ============================================================
VDD3V3 = Net("VDD3V3")
GND    = Net("GND")
SPI    = Net("SPI")
UART   = Net("UART")
GPIO   = Net("GPIO")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# MCU: STM32F103C8T6 (LQFP-48)
# ============================================================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# --- Power pins ---
u1[1]  += VDD3V3   # VBAT (battery backup, tied to VDD3V3)
u1[8]  += GND      # VSSA (analog ground)
u1[9]  += VDD3V3   # VDDA (analog supply)
u1[23] += GND      # VSS_1
u1[24] += VDD3V3   # VDD_1
u1[35] += GND      # VSS_2
u1[36] += VDD3V3   # VDD_2
u1[47] += GND      # VSS_3
u1[48] += VDD3V3   # VDD_3

# --- Power supply decoupling: 100nF per VDD pin to GND ---
c1 = C_0805(value="100nF"); c1[1] += u1[9];  c1[2] += GND   # VDDA decoupling
c2 = C_0805(value="100nF"); c2[1] += u1[24]; c2[2] += GND   # VDD_1 decoupling
c3 = C_0805(value="100nF"); c3[1] += u1[36]; c3[2] += GND   # VDD_2 decoupling
c4 = C_0805(value="100nF"); c4[1] += u1[48]; c4[2] += GND   # VDD_3 decoupling

# --- Reset circuit ---
r1 = R_0805(value="10k"); r1[1] += u1[7]; r1[2] += VDD3V3   # NRST pull-up

# --- Boot mode strapping ---
u1[44] += GND   # BOOT0 = 0 -> boot from main Flash
u1[20] += GND   # BOOT1 = 0 -> main Flash memory

# --- Crystal oscillator (HSE) with load caps ---
c5 = C_0805(value="100nF"); c5[1] += u1[5]; c5[2] += GND   # OSC_IN load cap
c6 = C_0805(value="100nF"); c6[1] += u1[6]; c6[2] += GND   # OSC_OUT load cap

# --- SWD debug interface pull-ups ---
r2 = R_0805(value="10k"); r2[1] += u1[34]; r2[2] += VDD3V3   # PA13 / SWDIO
r3 = R_0805(value="10k"); r3[1] += u1[37]; r3[2] += VDD3V3   # PA14 / SWCLK

# --- UART (USART1) ---
u1[30] += UART   # PA9  / USART1_TX
u1[31] += UART   # PA10 / USART1_RX

# --- SPI1 ---
u1[14] += SPI    # PA4 / SPI1_NSS
u1[15] += SPI    # PA5 / SPI1_SCK
u1[16] += SPI    # PA6 / SPI1_MISO
u1[17] += SPI    # PA7 / SPI1_MOSI

# --- GPIO output ---
u1[2] += GPIO    # PC13 / GPIO

# ============================================================
# Unused pins -> NC
# ============================================================
u1[3]  += NC
u1[4]  += NC
u1[10] += NC
u1[11] += NC
u1[12] += NC
u1[13] += NC
u1[18] += NC
u1[19] += NC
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

ERC()
