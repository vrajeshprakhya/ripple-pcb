from skidl import *

# ============================================================
# Nets
# ============================================================
# Inputs
vdd3v3 = Net("VDD3V3")
gnd    = Net("GND")
nrst   = Net("NRST")

# Outputs
tim    = Net("TIM")
canh   = Net("CANH")     # CAN bus high line
canl   = Net("CANL")     # CAN bus low line
spi    = Net("SPI")
gpio   = Net("GPIO")

# Debug interface
swdio  = Net("SWDIO")
swclk  = Net("SWCLK")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# MCU: STM32F103C8T6
# ============================================================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# --- Power pins ---
u1[1]  += vdd3v3    # VBAT  (pin 1)
u1[8]  += gnd       # VSSA  (pin 8)
u1[9]  += vdd3v3    # VDDA  (pin 9)
u1[23] += gnd       # VSS_1 (pin 23)
u1[24] += vdd3v3    # VDD_1 (pin 24)
u1[35] += gnd       # VSS_2 (pin 35)
u1[36] += vdd3v3    # VDD_2 (pin 36)
u1[47] += gnd       # VSS_3 (pin 47)
u1[48] += vdd3v3    # VDD_3 (pin 48)

# --- Reset ---
u1[7] += nrst       # NRST (pin 7)

# --- BOOT configuration ---
r_boot0 = R_0805(value="10k")     # BOOT0 pull-down -> normal boot from Flash
r_boot0[1] += u1[44]
r_boot0[2] += gnd

r_boot1 = R_0805(value="10k")     # BOOT1 pull-up
r_boot1[1] += u1[20]
r_boot1[2] += vdd3v3

# --- SWD debug interface ---
u1[34] += swdio      # PA13 / SWDIO
u1[37] += swclk      # PA14 / SWCLK

# --- TIM output ---
u1[29] += tim        # PA8 / TIM1_CH1

# --- SPI1 interface ---
u1[14] += spi        # PA4 / SPI1_NSS
u1[15] += spi        # PA5 / SPI1_SCK
u1[16] += spi        # PA6 / SPI1_MISO
u1[17] += spi        # PA7 / SPI1_MOSI

# --- GPIO outputs ---
u1[18] += gpio       # PB0
u1[19] += gpio       # PB1

# --- CAN controller pins ---
u1[32] += Net("CAN_RX")   # PA11 / CAN_RX
u1[33] += Net("CAN_TX")   # PA12 / CAN_TX

# --- Unused pins marked NC ---
u1[2]  += NC   # PC13-TAMPER-RTC
u1[3]  += NC   # PC14-OSC32_IN
u1[4]  += NC   # PC15-OSC32_OUT
u1[5]  += NC   # PD0-OSC_IN
u1[6]  += NC   # PD1-OSC_OUT
u1[10] += NC   # PA0-WKUP
u1[11] += NC   # PA1
u1[12] += NC   # PA2
u1[13] += NC   # PA3
u1[21] += NC   # PB10
u1[22] += NC   # PB11
u1[25] += NC   # PB12
u1[26] += NC   # PB13
u1[27] += NC   # PB14
u1[28] += NC   # PB15
u1[30] += NC   # PA9
u1[31] += NC   # PA10
u1[38] += NC   # PA15
u1[39] += NC   # PB3
u1[40] += NC   # PB4
u1[41] += NC   # PB5
u1[42] += NC   # PB6
u1[43] += NC   # PB7
u1[45] += NC   # PB8
u1[46] += NC   # PB9

# ============================================================
# CAN transceiver: SN65HVD230
# ============================================================
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")

u2[1] += u1[33]      # D  = MCU CAN_TX (PA12)
u2[2] += gnd         # GND
u2[3] += vdd3v3      # VCC = 3.3V
u2[4] += u1[32]      # R  = MCU CAN_RX (PA11)
u2[5] += NC          # VREF (unused)
u2[6] += canl        # CANL bus line
u2[7] += canh        # CANH bus line
u2[8] += gnd         # RS = GND -> high-speed mode

# ============================================================
# Reset circuit: 10k pull-up + 100nF
# ============================================================
r_nrst = R_0805(value="10k")
r_nrst[1] += nrst
r_nrst[2] += vdd3v3

c_nrst = C_0805(value="100nF")
c_nrst[1] += nrst
c_nrst[2] += gnd

# ============================================================
# Power supply decoupling (100nF per supply pin)
# ============================================================
c1 = C_0805(value="100nF"); c1[1] += u1[9];  c1[2] += gnd   # VDDA  (pin 9)
c2 = C_0805(value="100nF"); c2[1] += u1[24]; c2[2] += gnd   # VDD_1 (pin 24)
c3 = C_0805(value="100nF"); c3[1] += u1[36]; c3[2] += gnd   # VDD_2 (pin 36)
c4 = C_0805(value="100nF"); c4[1] += u1[48]; c4[2] += gnd   # VDD_3 (pin 48)
c5 = C_0805(value="100nF"); c5[1] += u2[3];  c5[2] += gnd   # CAN transceiver VCC

ERC()
