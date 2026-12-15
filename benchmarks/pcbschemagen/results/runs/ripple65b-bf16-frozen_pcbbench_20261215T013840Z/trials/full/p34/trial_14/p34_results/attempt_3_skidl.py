from skidl import *

# ---------- Nets ----------
vdd   = Net("VDD3V3")     # 3.3 V input rail
gnd   = Net("GND")        # system ground
nrst  = Net("NRST")       # reset input

tim_net  = Net("TIM")     # TIM output
can_h    = Net("CANH")    # CAN high bus line
can_l    = Net("CANL")    # CAN low bus line
spi_net  = Net("SPI")     # SPI output
gpio_net = Net("GPIO")    # GPIO output

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Main MCU ----------
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power rails
u1[9]  += vdd    # VDDA
u1[24] += vdd    # VDD_1
u1[36] += vdd    # VDD_2
u1[48] += vdd    # VDD_3

u1[8]  += gnd    # VSSA
u1[23] += gnd    # VSS_1
u1[35] += gnd    # VSS_2
u1[47] += gnd    # VSS_3

# 100 nF decoupling per VDD pin
for i in range(4):
    c = C_0805(value="100nF")
    c[1] += vdd
    c[2] += gnd

# ---------- Reset circuit ----------
r_reset = R_0805(value="10k")
r_reset[1] += vdd
r_reset[2] += nrst
u1[7]   += nrst                     # NRST pin

c_reset = C_0805(value="100nF")
c_reset[1] += nrst
c_reset[2] += gnd

# ---------- BOOT configuration (boot from Flash) ----------
r_boot0 = R_0805(value="10k")
r_boot0[1] += u1[44]                # BOOT0
r_boot0[2] += gnd

r_boot1 = R_0805(value="10k")
r_boot1[1] += u1[20]                # PB2 / BOOT1
r_boot1[2] += gnd

# ---------- SWD debug interface ----------
r_swdio = R_0805(value="10k")
r_swdio[1] += vdd
r_swdio[2] += u1[34]                # PA13 / SWDIO

r_swclk = R_0805(value="10k")
r_swclk[1] += vdd
r_swclk[2] += u1[37]                # PA14 / SWCLK

# ---------- CAN peripheral ----------
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u2[3] += vdd                        # VCC
u2[2] += gnd                        # GND
u2[1] += u1[33]                     # D  <- MCU PA12 (CAN_TX)
u2[4] += u1[32]                     # R  -> MCU PA11 (CAN_RX)
u2[8] += gnd                        # RS = GND -> high-speed mode
u2[6] += can_l                      # CANL (differential low)
u2[7] += can_h                      # CANH (differential high)
c_vref = C_0805(value="100nF")
c_vref[1] += u2[5]                  # VREF
c_vref[2] += gnd

# ---------- Output nodes ----------
u1[29] += tim_net                   # PA8 / TIM1_CH1
u1[14] += spi_net                   # PA4 / SPI1_NSS
u1[15] += spi_net                   # PA5 / SPI1_SCK
u1[16] += spi_net                   # PA6 / SPI1_MISO
u1[17] += spi_net                   # PA7 / SPI1_MOSI
u1[18] += gpio_net                  # PB0 / GPIO

# ---------- Unused MCU pins -> NC ----------
u1[1]  += NC    # VBAT
u1[2]  += NC    # PC13
u1[3]  += NC    # PC14
u1[4]  += NC    # PC15
u1[5]  += NC    # PD0 / OSC_IN
u1[6]  += NC    # PD1 / OSC_OUT
u1[10] += NC    # PA0
u1[11] += NC    # PA1
u1[12] += NC    # PA2
u1[13] += NC    # PA3
u1[19] += NC    # PB1
u1[21] += NC    # PB10
u1[22] += NC    # PB11
u1[25] += NC    # PB12
u1[26] += NC    # PB13
u1[27] += NC    # PB14
u1[28] += NC    # PB15
u1[30] += NC    # PA9
u1[31] += NC    # PA10
u1[38] += NC    # PA15
u1[39] += NC    # PB3
u1[40] += NC    # PB4
u1[41] += NC    # PB5
u1[42] += NC    # PB6
u1[43] += NC    # PB7
u1[45] += NC    # PB8
u1[46] += NC    # PB9

ERC()
