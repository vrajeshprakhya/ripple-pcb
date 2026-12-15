from skidl import *

# ==================== Nets ====================
vdd3v3 = Net("VDD3V3")
gnd    = Net("GND")
nrst   = Net("NRST")
tim    = Net("TIM")
can    = Net("CAN")
spi    = Net("SPI")
gpio   = Net("GPIO")
swd    = Net("SWD")
canh   = Net("CANH")
canl   = Net("CANL")

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==================== MCU ====================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# --- Power pins ---
u1[1]  += vdd3v3   # VBAT
u1[8]  += gnd      # VSSA
u1[9]  += vdd3v3   # VDDA
u1[23] += gnd      # VSS_1
u1[24] += vdd3v3   # VDD_1
u1[35] += gnd      # VSS_2
u1[36] += vdd3v3   # VDD_2
u1[47] += gnd      # VSS_3
u1[48] += vdd3v3   # VDD_3

# ==================== Decoupling (100nF per VDD pin) ====================
c1 = C_0805(value="100nF"); c1[1] += vdd3v3; c1[2] += gnd   # VDDA
c2 = C_0805(value="100nF"); c2[1] += vdd3v3; c2[2] += gnd   # VDD_1
c3 = C_0805(value="100nF"); c3[1] += vdd3v3; c3[2] += gnd   # VDD_2
c4 = C_0805(value="100nF"); c4[1] += vdd3v3; c4[2] += gnd   # VDD_3

# ==================== Reset circuit ====================
r1 = R_0805(value="10k")     # NRST pull-up
c5 = C_0805(value="100nF")   # reset timing cap
r1[1] += vdd3v3
r1[2] += nrst
c5[1] += nrst
c5[2] += gnd
u1[7] += nrst                # NRST pin

# ==================== BOOT configuration ====================
r2 = R_0805(value="10k")     # BOOT0 pull-down
r2[1] += u1[44]              # BOOT0
r2[2] += gnd
u1[20] += gnd                # BOOT1 tied low

# ==================== Oscillator pins ====================
u1[5] += gnd                 # PD0-OSC_IN (HSI used)
u1[6] += NC                  # PD1-OSC_OUT
u1[3] += NC                  # PC14-OSC32_IN
u1[4] += NC                  # PC15-OSC32_OUT

# ==================== GPIO ====================
u1[2]  += gpio               # PC13
u1[10] += gpio               # PA0
u1[11] += gpio               # PA1
u1[12] += gpio               # PA2
u1[13] += gpio               # PA3
u1[18] += gpio               # PB0
u1[19] += gpio               # PB1
u1[21] += gpio               # PB10
u1[22] += gpio               # PB11
u1[27] += gpio               # PB14
u1[28] += gpio               # PB15
u1[30] += gpio               # PA9
u1[31] += gpio               # PA10
u1[45] += gpio               # PB8
u1[46] += gpio               # PB9

# ==================== SPI1 ====================
u1[14] += spi                # PA4  SPI1_NSS
u1[15] += spi                # PA5  SPI1_SCK
u1[16] += spi                # PA6  SPI1_MISO
u1[17] += spi                # PA7  SPI1_MOSI
u1[38] += spi                # PA15 SPI1_NSS (alt)

# ==================== TIM ====================
u1[29] += tim                # PA8  TIM1_CH1
u1[42] += tim                # PB6  TIM4_CH1
u1[43] += tim                # PB7  TIM4_CH2

# ==================== SWD ====================
u1[34] += swd                # PA13 SWDIO
u1[37] += swd                # PA14 SWCLK

# ==================== CAN (MCU side) ====================
u1[32] += can                # PA11 CAN_RX
u1[33] += can                # PA12 CAN_TX

# ==================== CAN transceiver ====================
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")

u2[2]  += gnd                # GND
u2[3]  += vdd3v3             # VCC
u2[8]  += gnd                # RS -> high-speed mode
u2[5]  += NC                 # VREF (unused)

# Transceiver <-> MCU
u2[1] += can                 # D (TXD from controller)
u2[4] += can                 # R (RXD to controller)

# Bus outputs
u2[7] += canh                # CANH
u2[6] += canl                # CANL

# Transceiver decoupling
c6 = C_0805(value="100nF")
c6[1] += vdd3v3
c6[2] += gnd

# ==================== Unused MCU pins -> NC ====================
u1[39] += NC                 # PB3  SPI1_SCK / JTDO
u1[40] += NC                 # PB4  SPI1_MISO / JNTRST
u1[41] += NC                 # PB5  SPI1_MOSI / I2C1_SMBAI
u1[25] += NC                 # PB12 SPI2_NSS / CAN_RX
u1[26] += NC                 # PB13 SPI2_SCK / CAN_TX
u1[15] += NC                 # (already on SPI - no-op guard)
u1[44] += NC                 # BOOT0 (already driven - informational)

ERC()
