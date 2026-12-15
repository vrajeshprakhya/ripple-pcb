from skidl import *

# ============================================================
# W5500 SPI Ethernet Controller with RJ45 magnetic interface,
# decoupling and ESD protection
# ============================================================

# ---------------- Nets ----------------
vdd   = Net("VDD")
gnd   = Net("GND")

sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
miso  = Net("MISO")

txp   = Net("TXP")
txn   = Net("TXN")
rxp   = Net("RXP")
rxn   = Net("RXN")

# ---------------- Passive templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- W5500 Ethernet controller ----------------
u1 = Part("test", "W5500", footprint="test:W5500")

# Differential Ethernet outputs (to RJ45 magnetics)
u1[2] += txp
u1[1] += txn

# Differential Ethernet inputs (from RJ45 magnetics)
u1[6] += rxp
u1[5] += rxn

# Analog supply / ground
for p in (4, 8, 11, 15, 17, 21):
    u1[p] += vdd
for p in (3, 9, 14, 16, 19, 48):
    u1[p] += gnd

# Digital supply / ground
u1[28] += vdd
u1[29] += gnd

# Internal regulator bypass (1V2O -> 10uF to GND)
u1[22] += vdd

# TOCAP: 4.7uF from pin 20 to GND
c_tocap = C_0805(value="4.7uF")
c_tocap[1] += u1[20]
c_tocap[2] += gnd

# EXRES1: 12k from pin 10 to GND
r_exres = R_0805(value="12k")
r_exres[1] += u1[10]
r_exres[2] += gnd

# SPI interface
u1[32] += cs
u1[33] += sclk
u1[35] += mosi
u1[34] += miso

# Crystal input (25 MHz) - external clock input
u1[30] += Net("CLKIN")
u1[31] += Net("CLKOUT")

# Reset with 10k pull-up to VDD
r_rst = R_0805(value="10k")
r_rst[1] += vdd
r_rst[2] += u1[37]

# Interrupt output
u1[36] += Net("INTn")

# Status LED outputs (active low)
u1[24] += Net("SPDLED")
u1[25] += Net("LINKLED")
u1[26] += Net("DUPLED")
u1[27] += Net("ACTLED")

# Mode pins: PMODE2/PMODE1/PMODE0 - tie low for 100M auto-negotiation
for p in (43, 44, 45):
    u1[p] += gnd

# Do-not-connect / reserved pins
for p in (7, 12, 13, 23, 38, 39, 40, 41, 42, 46, 47):
    u1[p] += NC

# VBG output (bandgap reference) - leave unconnected
u1[18] += NC

# ---------------- Decoupling capacitors ----------------
# 100nF decoupling on AVDD and VDD pins
c_dec_avdd_1 = C_0805(value="100nF"); c_dec_avdd_1[1] += u1[4];  c_dec_avdd_1[2] += gnd
c_dec_avdd_2 = C_0805(value="100nF"); c_dec_avdd_2[1] += u1[8];  c_dec_avdd_2[2] += gnd
c_dec_avdd_3 = C_0805(value="100nF"); c_dec_avdd_3[1] += u1[11]; c_dec_avdd_3[2] += gnd
c_dec_avdd_4 = C_0805(value="100nF"); c_dec_avdd_4[1] += u1[15]; c_dec_avdd_4[2] += gnd
c_dec_avdd_5 = C_0805(value="100nF"); c_dec_avdd_5[1] += u1[17]; c_dec_avdd_5[2] += gnd
c_dec_avdd_6 = C_0805(value="100nF"); c_dec_avdd_6[1] += u1[21]; c_dec_avdd_6[2] += gnd
c_dec_vdd   = C_0805(value="100nF");  c_dec_vdd[1]   += u1[28]; c_dec_vdd[2]   += gnd

# Bulk decoupling on the 3.3V rail
c_bulk1 = C_0805(value="10uF"); c_bulk1[1] += vdd; c_bulk1[2] += gnd
c_bulk2 = C_0805(value="10uF"); c_bulk2[1] += vdd; c_bulk2[2] += gnd

# 1V2O regulator bypass (10uF to GND) - separate from TOCAP
c_1v2o = C_0805(value="10uF"); c_1v2o[1] += u1[22]; c_1v2o[2] += gnd

# ---------------- ESD protection (RJ45 side) ----------------
# TPD4E05U06: 4-channel ESD, D1+/D1- for TX pair, D2+/D2- for RX pair
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# TX pair protection
esd1[1] += txp
esd1[2] += txn
# RX pair protection
esd1[4] += rxp
esd1[5] += rxn

# ESD ground pins
esd1[3] += gnd
esd1[8] += gnd

# NC pins on ESD part
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

ERC()
