from skidl import *

# ===================== Nets =====================
vdd   = Net("VDD3V3")
gnd   = Net("GND")
n_rst = Net("NRST")
tim   = Net("TIM")
can   = Net("CAN")
spi   = Net("SPI")
gpio  = Net("GPIO")

# ===================== ICs ======================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
u2 = Part("test", "SN65HVD230",   footprint="test:SN65HVD230")

# ===================== Passives =================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== Power (STM32) ======================
u1[24] += vdd   # VDD_1
u1[36] += vdd   # VDD_2
u1[48] += vdd   # VDD_3
u1[9]  += vdd   # VDDA
u1[23] += gnd   # VSS_1
u1[35] += gnd   # VSS_2
u1[47] += gnd   # VSS_3
u1[8]  += gnd   # VSSA

# 100nF decoupling per supply group
c1 = C_0805(value="100nF"); c1[1] += vdd; c1[2] += gnd   # VDD_1
c2 = C_0805(value="100nF"); c2[1] += vdd; c2[2] += gnd   # VDD_2
c3 = C_0805(value="100nF"); c3[1] += vdd; c3[2] += gnd   # VDD_3 / VDDA

# ===================== Reset Circuit ======================
r1 = R_0805(value="10k")      # NRST pull-up
r1[1] += vdd
r1[2] += u1[7]                # NRST
c4 = C_0805(value="100nF")    # reset timing cap
c4[1] += u1[7]
c4[2] += gnd

# ===================== BOOT0 Configuration ======================
r2 = R_0805(value="10k")      # pull-up -> boot from Flash
r2[1] += vdd
r2[2] += u1[44]               # BOOT0

# ===================== SWD Debug ======================
u1[34] += Net("SWDIO")        # PA13
u1[37] += Net("SWCLK")        # PA14

# ===================== CAN Peripheral ======================
# MCU PA12 (CAN_TX) -> transceiver D (pin 1)
# MCU PA11 (CAN_RX) <- transceiver R (pin 4)
u1[33] += u2[1]               # PA12 CAN_TX -> D
u1[32] += u2[4]               # PA11 CAN_RX <- R

# Transceiver power / mode
u2[3] += vdd                  # VCC
u2[2] += gnd                  # GND
u2[8] += gnd                  # RS -> GND (high-speed mode)

# Transceiver decoupling + VREF bypass
c5 = C_0805(value="100nF"); c5[1] += vdd; c5[2] += gnd
c6 = C_0805(value="100nF"); c6[1] += u2[5]; c6[2] += gnd   # VREF bypass

# CAN bus outputs
u2[7] += Net("CANH")          # CAN high
u2[6] += Net("CANL")          # CAN low

# ===================== TIM ======================
u1[29] += tim                 # PA8 / TIM1_CH1

# ===================== SPI1 ======================
u1[15] += Net("SPI_SCK")      # PA5 / SPI1_SCK
u1[16] += Net("SPI_MISO")     # PA6 / SPI1_MISO
u1[17] += Net("SPI_MOSI")     # PA7 / SPI1_MOSI
u1[14] += Net("SPI_NSS")      # PA4 / SPI1_NSS

# ===================== GPIO ======================
u1[10] += gpio                # PA0
u1[11] += gpio                # PA1

# ===================== Unused Pins -> NC ======================
for pin in [1, 2, 3, 4, 5, 6, 12, 13, 18, 19, 20, 21, 22,
            25, 26, 27, 28, 30, 31, 38, 39, 40, 41, 42, 43, 45, 46]:
    u1[pin] += NC

ERC()
