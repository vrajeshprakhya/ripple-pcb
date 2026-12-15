from skidl import *

# ============================================================
# 4-Channel Isolated Data Acquisition System
#   - 4x ADS7042 SAR ADCs (isolated side)
#   - ISO7741 x2 SPI isolators (bidirectional bridge)
#   - NXE1S0303MC isolated 3.3V DC-DC
#   - REF3033 precision reference
# ============================================================

# ---------- Nets: Primary side ----------
vdd   = Net("VDD")        # 3.3V primary supply (input)
gnd   = Net("GND")        # primary ground
sclk  = Net("SCLK")       # SPI clock (input)
mosi  = Net("MOSI")       # SPI MOSI (input)
cs    = Net("CS")         # SPI chip select (input)
miso  = Net("MISO")       # SPI MISO (output)

# ---------- Nets: Secondary (isolated) side ----------
vdd2  = Net("VDD2")       # isolated 3.3V from DC-DC
gnd2  = Net("GND2")       # isolated ground
vref  = Net("VREF")       # precision reference (REF3033 OUT)

# ---------- Nets: Isolated SPI (secondary side) ----------
sclk_sec = Net("SCLK_SEC")
mosi_sec = Net("MOSI_SEC")
cs_sec   = Net("CS_SEC")
miso_sec = Net("MISO_SEC")

# ---------- Analog input nets ----------
ain1 = Net("AIN1")
ain2 = Net("AIN2")
ain3 = Net("AIN3")
ain4 = Net("AIN4")

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Isolated DC-DC: NXE1S0303MC
#   pin1 = -VIN, pin3 = +VIN, pin7 = -VOUT, pin8 = +VOUT, pin14 = NC
# ============================================================
u_dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u_dcdc[1]  += gnd      # -VIN
u_dcdc[3]  += vdd      # +VIN
u_dcdc[7]  += gnd2     # -VOUT
u_dcdc[8]  += vdd2     # +VOUT
u_dcdc[14] += NC       # NC

# ============================================================
# ISO7741 #1: primary -> secondary (SCLK, MOSI, CS)
#   pins 2-7 = INA..INF (side 1 inputs)
#   pins 10-15 = OUTF..OUTA (side 2 outputs)
# ============================================================
u_iso1 = Part("test", "ISO7741", footprint="test:ISO7741")
u_iso1[1]  += vdd      # Vcc1
u_iso1[2]  += sclk     # INA  -> SCLK_SEC
u_iso1[3]  += mosi     # INB  -> MOSI_SEC
u_iso1[4]  += cs       # INC  -> CS_SEC
u_iso1[5]  += NC       # IND
u_iso1[6]  += NC       # INE
u_iso1[7]  += NC       # INF
u_iso1[8]  += gnd      # GND1
u_iso1[9]  += gnd2     # GND2
u_iso1[10] += NC       # OUTF
u_iso1[11] += NC       # OUTE
u_iso1[12] += NC       # OUTD
u_iso1[13] += NC       # OUTC
u_iso1[14] += mosi_sec # OUTB  -> MOSI_SEC   (FIXED: was NC)
u_iso1[15] += sclk_sec # OUTA  -> SCLK_SEC
u_iso1[16] += vdd2     # Vcc2

# ============================================================
# ISO7741 #2: secondary -> primary (MISO return path)
#   "side 1" = isolated side, "side 2" = primary side
# ============================================================
u_iso2 = Part("test", "ISO7741", footprint="test:ISO7741")
u_iso2[1]  += vdd2     # Vcc1 (isolated side supply)
u_iso2[2]  += miso_sec # INA  <- MISO_SEC
u_iso2[3]  += NC       # INB
u_iso2[4]  += NC       # INC
u_iso2[5]  += NC       # IND
u_iso2[6]  += NC       # INE
u_iso2[7]  += NC       # INF
u_iso2[8]  += gnd2     # GND1 (isolated side)
u_iso2[9]  += gnd      # GND2 (primary side)
u_iso2[10] += NC       # OUTF
u_iso2[11] += NC       # OUTE
u_iso2[12] += NC       # OUTD
u_iso2[13] += NC       # OUTC
u_iso2[14] += NC       # OUTB
u_iso2[15] += miso     # OUTA -> MISO (primary)
u_iso2[16] += vdd      # Vcc2 (primary side supply)

# ============================================================
# REF3033 precision reference
#   pin1 = IN, pin2 = OUT, pin3 = GND
# ============================================================
u_ref = Part("test", "REF3033", footprint="test:REF3033")
u_ref[1] += vdd2   # IN  (isolated 3.3V)
u_ref[2] += vref   # OUT (precision 3.3V reference)
u_ref[3] += gnd2   # GND

# ============================================================
# Four ADS7042 SAR ADCs
#   pin1=DVDD, pin2=SCLK, pin3=SDO, pin4=CS,
#   pin5=AINM, pin6=AINP, pin7=AVDD, pin8=GND
# ============================================================
u_adc1 = Part("test", "ADS7042", footprint="test:ADS7042")
u_adc1[1] += vdd2      # DVDD
u_adc1[2] += sclk_sec  # SCLK
u_adc1[3] += miso_sec  # SDO
u_adc1[4] += cs_sec    # CS
u_adc1[5] += gnd2      # AINM (single-ended)
u_adc1[6] += ain1      # AINP
u_adc1[7] += vref      # AVDD
u_adc1[8] += gnd2      # GND

u_adc2 = Part("test", "ADS7042", footprint="test:ADS7042")
u_adc2[1] += vdd2
u_adc2[2] += sclk_sec
u_adc2[3] += miso_sec
u_adc2[4] += cs_sec
u_adc2[5] += gnd2
u_adc2[6] += ain2
u_adc2[7] += vref
u_adc2[8] += gnd2

u_adc3 = Part("test", "ADS7042", footprint="test:ADS7042")
u_adc3[1] += vdd2
u_adc3[2] += sclk_sec
u_adc3[3] += miso_sec
u_adc3[4] += cs_sec
u_adc3[5] += gnd2
u_adc3[6] += ain3
u_adc3[7] += vref
u_adc3[8] += gnd2

u_adc4 = Part("test", "ADS7042", footprint="test:ADS7042")
u_adc4[1] += vdd2
u_adc4[2] += sclk_sec
u_adc4[3] += miso_sec
u_adc4[4] += cs_sec
u_adc4[5] += gnd2
u_adc4[6] += ain4
u_adc4[7] += vref
u_adc4[8] += gnd2

# ============================================================
# CS_SEC pull-up (10k to isolated VDD2, idle = high)
# ============================================================
r_cs = R_0805(value="10k")
r_cs[1] += vdd2
r_cs[2] += cs_sec

# ============================================================
# Decoupling capacitors (100nF) for every IC
# ============================================================

# NXE1S0303MC primary side
c_dcdc_pri = C_0805(value="100nF")
c_dcdc_pri[1] += vdd
c_dcdc_pri[2] += gnd

# NXE1S0303MC secondary side (VDD2 <-> GND2)
c_dcdc_sec = C_0805(value="100nF")
c_dcdc_sec[1] += vdd2
c_dcdc_sec[2] += gnd2

# ISO7741 #1 primary side
c_iso1_pri = C_0805(value="100nF")
c_iso1_pri[1] += vdd
c_iso1_pri[2] += gnd

# ISO7741 #1 secondary side
c_iso1_sec = C_0805(value="100nF")
c_iso1_sec[1] += vdd2
c_iso1_sec[2] += gnd2

# ISO7741 #2 isolated side
c_iso2_sec = C_0805(value="100nF")
c_iso2_sec[1] += vdd2
c_iso2_sec[2] += gnd2

# ISO7741 #2 primary side
c_iso2_pri = C_0805(value="100nF")
c_iso2_pri[1] += vdd
c_iso2_pri[2] += gnd

# REF3033 (VDD2 <-> GND2)
c_ref = C_0805(value="100nF")
c_ref[1] += vdd2
c_ref[2] += gnd2

# ADS7042 #1 (DVDD and AVDD decoupling)
c_adc1_d = C_0805(value="100nF")
c_adc1_d[1] += vdd2
c_adc1_d[2] += gnd2
c_adc1_a = C_0805(value="100nF")
c_adc1_a[1] += vref
c_adc1_a[2] += gnd2

# ADS7042 #2
c_adc2_d = C_0805(value="100nF")
c_adc2_d[1] += vdd2
c_adc2_d[2] += gnd2
c_adc2_a = C_0805(value="100nF")
c_adc2_a[1] += vref
c_adc2_a[2] += gnd2

# ADS7042 #3
c_adc3_d = C_0805(value="100nF")
c_adc3_d[1] += vdd2
c_adc3_d[2] += gnd2
c_adc3_a = C_0805(value="100nF")
c_adc3_a[1] += vref
c_adc3_a[2] += gnd2

# ADS7042 #4
c_adc4_d = C_0805(value="100nF")
c_adc4_d[1] += vdd2
c_adc4_d[2] += gnd2
c_adc4_a = C_0805(value="100nF")
c_adc4_a[1] += vref
c_adc4_a[2] += gnd2

# ============================================================
# ERC check
# ============================================================
ERC()
