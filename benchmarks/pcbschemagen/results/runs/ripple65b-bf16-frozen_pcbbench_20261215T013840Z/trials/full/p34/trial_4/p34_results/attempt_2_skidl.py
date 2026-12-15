from skidl import *

# ============================================================
# Nets
# ============================================================
vdd      = Net("VDD3V3")
gnd      = Net("GND")
nrst_in  = Net("NRST")

# Output interface nets
tim_out  = Net("TIM")
can_h    = Net("CANH")
can_l    = Net("CANL")
spi_sck  = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
spi_cs   = Net("SPI_CS")
gpio_out = Net("GPIO")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# MCU: STM32F103C8T6
# ============================================================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power pins
u1[9]  += vdd    # VDDA
u1[24] += vdd    # VDD_1
u1[36] += vdd    # VDD_2
u1[48] += vdd    # VDD_3
u1[8]  += gnd    # VSSA
u1[23] += gnd    # VSS_1
u1[35] += gnd    # VSS_2
u1[47] += gnd    # VSS_3

# 100nF decoupling for each VDD pin
c_vdda = C_0805(value="100nF"); c_vdda[1] += vdd; c_vdda[2] += gnd
c_vdd1 = C_0805(value="100nF"); c_vdd1[1] += vdd; c_vdd1[2] += gnd
c_vdd2 = C_0805(value="100nF"); c_vdd2[1] += vdd; c_vdd2[2] += gnd
c_vdd3 = C_0805(value="100nF"); c_vdd3[1] += vdd; c_vdd3[2] += gnd

# ============================================================
# Reset circuit: TPS3808 supervisory IC
# ============================================================
tps = Part("test", "TPS3808", footprint="test:TPS3808")
tps[6] += vdd        # VDD
tps[2] += gnd        # GND
tps[5] += vdd        # SENSE monitors 3.3V rail
tps[1] += u1[7]      # RESET (open-drain) -> MCU NRST
tps[3] += nrst_in    # MR <- external reset input (active low)

# CT delay programming capacitor
c_ct = C_0805(value="100nF")
tps[4] += c_ct[1]
c_ct[2] += gnd

# Decoupling for TPS3808
c_tps = C_0805(value="100nF")
tps[6] += c_tps[1]
c_tps[2] += gnd

# ============================================================
# BOOT0 configuration: tie low -> boot from Flash
# ============================================================
r_boot = R_0805(value="10k")
u1[44] += r_boot[1]
r_boot[2] += gnd

# ============================================================
# SWD debug interface (PA13/PA14 with pull-ups)
# ============================================================
r_swdio = R_0805(value="10k")
u1[34] += r_swdio[1]   # PA13 / SWDIO
r_swdio[2] += vdd

r_swclk = R_0805(value="10k")
u1[37] += r_swclk[1]   # PA14 / SWCLK
r_swclk[2] += vdd

# ============================================================
# CAN peripheral: SN65HVD230 transceiver
# ============================================================
can_trx = Part("test", "SN65HVD230", footprint="test:SN65HVD230")

u1[33] += can_trx[1]   # PA12 / CAN_TX -> D (TXD input)
u1[32] += can_trx[4]   # PA11 / CAN_RX <- R (RXD output)
can_trx[3] += vdd      # VCC
can_trx[2] += gnd      # GND

# RS pin: tie to GND for high-speed mode
r_rs = R_0805(value="10k")
can_trx[8] += r_rs[1]
r_rs[2] += gnd

# VREF bypass capacitor
c_vref = C_0805(value="100nF")
can_trx[5] += c_vref[1]
c_vref[2] += gnd

# CAN bus outputs
can_trx[7] += can_h    # CANH
can_trx[6] += can_l    # CANL

# Decoupling for SN65HVD230
c_can = C_0805(value="100nF")
can_trx[3] += c_can[1]
c_can[2] += gnd

# ============================================================
# SPI1 interface
# ============================================================
u1[15] += spi_sck      # PA5 / SPI1_SCK
u1[16] += spi_miso     # PA6 / SPI1_MISO
u1[17] += spi_mosi     # PA7 / SPI1_MOSI
u1[14] += spi_cs       # PA4 / SPI1_NSS

# SPI CS pull-up (10k to VDD)
r_cs = R_0805(value="10k")
u1[14] += r_cs[1]
r_cs[2] += vdd

# ============================================================
# TIM1_CH1 output
# ============================================================
u1[29] += tim_out      # PA8 / TIM1_CH1

# ============================================================
# GPIO output
# ============================================================
u1[18] += gpio_out     # PB0 as GPIO output

# ============================================================
# Unused MCU pins -> NC
# ============================================================
u1[1]  += NC           # VBAT
u1[2]  += NC           # PC13
u1[3]  += NC           # PC14-OSC32_IN
u1[4]  += NC           # PC15-OSC32_OUT
u1[5]  += NC           # PD0-OSC_IN
u1[6]  += NC           # PD1-OSC_OUT
u1[10] += NC           # PA0
u1[11] += NC           # PA1
u1[12] += NC           # PA2
u1[13] += NC           # PA3
u1[19] += NC           # PB1
u1[20] += NC           # PB2
u1[21] += NC           # PB10
u1[22] += NC           # PB11
u1[25] += NC           # PB12
u1[26] += NC           # PB13
u1[27] += NC           # PB14
u1[28] += NC           # PB15
u1[30] += NC           # PA9
u1[31] += NC           # PA10
u1[38] += NC           # PA15
u1[39] += NC           # PB3
u1[40] += NC           # PB4
u1[41] += NC           # PB5
u1[42] += NC           # PB6
u1[43] += NC           # PB7
u1[45] += NC           # PB8
u1[46] += NC           # PB9

# ============================================================
# Unused SN65HVD230 / TPS3808 pins -> NC
# ============================================================
# (SN65HVD230: all 8 pins used)
# (TPS3808: all 6 pins used)

ERC()
