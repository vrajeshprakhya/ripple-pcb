from skidl import *

# ===================== Nets =====================
VDD3V3 = Net("VDD3V3")
GND    = Net("GND")
NRST   = Net("NRST")
TIM    = Net("TIM")
CAN    = Net("CAN")
SPI    = Net("SPI")
GPIO   = Net("GPIO")
CANH   = Net("CANH")
CANL   = Net("CANL")
CAN_RX = Net("CAN_RX")
CAN_TX = Net("CAN_TX")
SWDIO  = Net("SWDIO")
SWCLK  = Net("SWCLK")

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== MCU =====================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# --- Power pins ---
u1[9]  += VDD3V3    # VDDA
u1[24] += VDD3V3    # VDD_1
u1[36] += VDD3V3    # VDD_2
u1[48] += VDD3V3    # VDD_3
u1[8]  += GND       # VSSA
u1[23] += GND       # VSS_1
u1[35] += GND       # VSS_2
u1[47] += GND       # VSS_3

# --- 100nF decoupling per supply pair ---
c1 = C_0805(value="100nF"); c1[1] += VDD3V3; c1[2] += GND   # VDDA
c2 = C_0805(value="100nF"); c2[1] += VDD3V3; c2[2] += GND   # VDD_1
c3 = C_0805(value="100nF"); c3[1] += VDD3V3; c3[2] += GND   # VDD_2
c4 = C_0805(value="100nF"); c4[1] += VDD3V3; c4[2] += GND   # VDD_3

# --- Reset circuit: 10k pull-up + 100nF to GND ---
r1 = R_0805(value="10k")
c5 = C_0805(value="100nF")
u1[7] += NRST
r1[1] += NRST
r1[2] += VDD3V3
c5[1] += NRST
c5[2] += GND

# --- BOOT0 low: boot from Flash ---
u1[44] += GND

# --- SWD debug interface ---
u1[34] += SWDIO     # PA13 / SWDIO
u1[37] += SWCLK     # PA14 / SWCLK

# --- TIM output (TIM4_CH1) ---
u1[42] += TIM       # PB6

# --- SPI output (SPI1_MOSI) ---
u1[17] += SPI       # PA7

# --- GPIO output ---
u1[18] += GPIO      # PB0

# --- CAN interface ---
u1[32] += CAN_RX    # PA11 / CAN_RX
u1[33] += CAN_TX    # PA12 / CAN_TX

# ===================== CAN Transceiver =====================
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")

u2[1] += CAN_TX     # D: TXD input from controller
u2[4] += CAN_RX     # R: RXD output to controller
u2[2] += GND        # GND
u2[3] += VDD3V3     # VCC
u2[5] += NC         # VREF (unused)
u2[6] += CANL       # CAN bus low
u2[7] += CANH       # CAN bus high
u2[8] += GND        # RS to GND = high-speed mode

# Transceiver decoupling
c6 = C_0805(value="100nF"); c6[1] += VDD3V3; c6[2] += GND

# ===================== Unused MCU pins -> NC =====================
for pin in [1, 2, 3, 4, 5, 6, 10, 11, 12, 13, 14, 15, 16,
            19, 20, 21, 22, 25, 26, 27, 28, 29, 30, 31,
            38, 39, 40, 41, 43, 45, 46]:
    u1[pin] += NC

ERC()
