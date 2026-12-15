from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd   = Net("VDD3V3")
gnd   = Net("GND")
nrst  = Net("NRST")

# Output interface nets
tim   = Net("TIM")
can_h = Net("CANH")
can_l = Net("CANL")
spi   = Net("SPI")
gpio  = Net("GPIO")

# Debug interface nets
swdio = Net("SWDIO")
swclk = Net("SWCLK")

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# MCU
# ------------------------------------------------------------------
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# --- Power pins ---------------------------------------------------
u1[1]  += vdd   # VBAT
u1[8]  += gnd   # VSSA
u1[9]  += vdd   # VDDA
u1[23] += gnd   # VSS_1
u1[24] += vdd   # VDD_1
u1[35] += gnd   # VSS_2
u1[36] += vdd   # VDD_2
u1[47] += gnd   # VSS_3
u1[48] += vdd   # VDD_3

# --- Decoupling capacitors (100nF per supply pin pair) ------------
c1 = C_0805(value="100nF"); c1[1] += vdd; c1[2] += gnd   # VDDA
c2 = C_0805(value="100nF"); c2[1] += vdd; c2[2] += gnd   # VDD_1
c3 = C_0805(value="100nF"); c3[1] += vdd; c3[2] += gnd   # VDD_2
c4 = C_0805(value="100nF"); c4[1] += vdd; c4[2] += gnd   # VDD_3

# --- Reset circuit (10k pull-up on NRST) --------------------------
r1 = R_0805(value="10k")
r1[1] += nrst
r1[2] += vdd
u1[7] += nrst   # NRST

# --- BOOT0 strap: 10k to GND => boot from Flash -------------------
r2 = R_0805(value="10k")
r2[1] += u1[44]   # BOOT0
r2[2] += gnd

# --- SWD debug interface ------------------------------------------
r3 = R_0805(value="1k")     # SWDIO series
r3[1] += u1[34]             # PA13 / SWDIO
r3[2] += swdio

r4 = R_0805(value="1k")     # SWCLK series
r4[1] += u1[37]             # PA14 / SWCLK
r4[2] += swclk

r5 = R_0805(value="10k")    # SWDIO pull-up
r5[1] += swdio
r5[2] += vdd

# --- CAN peripheral (PA11 = RX, PA12 = TX) ------------------------
u1[32] += u2_r_placeholder if False else None  # (placeholder removed below)

# ------------------------------------------------------------------
# CAN transceiver
# ------------------------------------------------------------------
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")

u2[1] += u1[33]   # D  <- CAN_TX (PA12)
u2[2] += gnd      # GND
u2[3] += vdd      # VCC
u2[4] += u1[32]   # R  -> CAN_RX (PA11)
u2[5] += vref     # VREF
u2[6] += can_l    # CANL
u2[7] += can_h    # CANH
u2[8] += gnd      # RS = GND => high-speed mode

# CAN transceiver decoupling
c5 = C_0805(value="100nF"); c5[1] += vdd;  c5[2] += gnd   # VCC
c6 = C_0805(value="100nF"); c6[1] += vref; c6[2] += gnd   # VREF

# ------------------------------------------------------------------
# Output interface pins
# ------------------------------------------------------------------
u1[42] += tim     # PB6 / TIM4_CH1
u1[15] += spi     # PA5 / SPI1_SCK
u1[2]  += gpio    # PC13

# ------------------------------------------------------------------
# Unused MCU pins -> NC
# ------------------------------------------------------------------
for pin in [3, 4, 5, 6, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21,
            22, 25, 26, 27, 28, 29, 30, 31, 38, 39, 40, 41, 43, 45, 46]:
    u1[pin] += NC

ERC()
