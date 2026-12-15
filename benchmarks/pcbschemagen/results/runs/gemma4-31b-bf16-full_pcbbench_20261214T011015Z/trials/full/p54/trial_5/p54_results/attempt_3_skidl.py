from skidl import *

# Define Nets
vbus = Net("VBUS")
gnd = Net("GND")
bat = Net("BAT")
sys = Net("SYS")
sda = Net("SDA")
scl = Net("SCL")
sw = Net("SW")
btst = Net("BTST")
regn = Net("REGN")
usb_dp = Net("D+")
usb_dm = Net("D-")
vbus_sense_plus = Net("VBUS_SENSE+")
vbus_sense_minus = Net("VBUS_SENSE-")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- INA226 Power Monitor (Placed first to define power flow) ---
u_ina = Part("test", "INA226", footprint="test:INA226")
u_ina[5] += vbus       # VS
u_ina[6] += gnd        # GND
u_ina[3] += sda        # SDA
u_ina[4] += scl        # SCL
u_ina[1] += gnd        # A1
u_ina[2] += gnd        # A0

# Shunt Resistor Topology: VBUS -> VIN+ -> R_SHUNT -> VIN- -> BQ_VBUS
r_shunt = R_0805(value="10m")
vbus += u_ina[8]       # VBUS connects to VIN+
u_ina[8] += r_shunt[1] # VIN+ connects to shunt start
r_shunt[2] += u_ina[7] # shunt end connects to VIN-
u_ina[7] += vbus_sense_minus # Create a net for the load side of the shunt

c_dec_ina = C_0805(value="100nF")
c_dec_ina[1] += vbus
c_dec_ina[2] += gnd

# --- BQ25895 Charger ---
u_bq = Part("test", "BQ25895", footprint="test:BQ25895")
u_bq[1] += vbus_sense_minus # Charger input connects to the load side of the shunt
u_bq[17, 18, 25] += gnd      # PGND
u_bq[13, 14] += bat          # BAT
u_bq[15, 16] += sys          # SYS
u_bq[19, 20] += sw           # SW
u_bq[21] += btst             # BTST
u_bq[22] += regn             # REGN
u_bq[5] += scl               # SCL
u_bq[6] += sda               # SDA
u_bq[2] += usb_dp            # D+
u_bq[3] += usb_dm            # D-
u_bq[9] += gnd               # ~CE
u_bq[12] += gnd              # ~QON
u_bq[8] += gnd               # OTG
u_bq[24] += vbus_sense_minus # DSEL tied to charger input
u_bq[23] += NC               # PMID

# TS Pin Pull-up
r_ts = R_0805(value="10k")
u_bq[11] += r_ts[1]
r_ts[2] += vbus_sense_minus

u_bq[4] += NC                # STAT
u_bq[7] += NC                # ~INT
u_bq[10] += NC               # ILIM

# BQ25895 Passives
l_sw = L_0805(value="1uH")
l_sw[1] += sw
l_sw[2] += sys

c_btst = C_0805(value="100nF")
c_btst[1] += btst
c_btst[2] += sw

c_regn = C_0805(value="1uF")
c_regn[1] += regn
c_regn[2] += gnd

c_dec_bq = C_0805(value="100nF")
c_dec_bq[1] += vbus_sense_minus
c_dec_bq[2] += gnd

# --- TPD4E05U06 ESD Protection ---
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u_esd[3, 8] += gnd      # GND
u_esd[1] += usb_dp      # D1+
u_esd[2] += usb_dm      # D1-
u_esd[4] += NC          # D2+
u_esd[5] += NC          # D2-
u_esd[6, 7, 9, 10] += NC

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
