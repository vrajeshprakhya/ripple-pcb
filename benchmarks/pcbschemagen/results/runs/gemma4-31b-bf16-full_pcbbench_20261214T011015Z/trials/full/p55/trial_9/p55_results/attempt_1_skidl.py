from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND") # MCU Ground
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Power Rails
vdd_3v3 = Net("VDD_3V3")
vdd_iso_pri = Net("VDD_ISO_PRI")
vee_iso_pri = Net("VEE_ISO_PRI")
vdd_iso_sec = Net("VDD_ISO_SEC")
vee_iso_sec = Net("VEE_ISO_SEC")

# CAN Nets
can_txd_ext = Net("CAN_TXD")
can_rxd_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# --- MCU & CAN ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[8] += gnd # VSSA
mcu[9] += vdd_3v3 # VDDA
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST pullup (simplified)

can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed
can_trv[1] += mcu[33] # MCU CAN_TX (PA12)
can_trv[4] += mcu[32] # MCU CAN_RX (PA11)
can_trv[7] += can_h
can_trv[6] += can_l

# --- Power Supply (Simplified 3.3V for MCU) ---
# Using TPS54302 to step down from a logic source (assumed available or from VIN via divider)
# For this schematic, we assume VDD_3V3 is provided.
c_mcu_dec = C_0805(value="100nF")
c_mcu_dec[1] += vdd_3v3
c_mcu_dec[2] += gnd

# --- Current Sense ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd # REF1, REF2
ina[8] += vin # Sense +
# Shunt resistor between pin 1 and vin (simplified)
r_shunt = R_0805(value="10m")
r_shunt[1] += ina[1]
r_shunt[2] += gnd_pri
ina[5] += mcu[10] # PA0 ADC_IN0

# --- DAB Primary Bridge ---
# MOSFETs: Q1, Q2 (Leg 1), Q3, Q4 (Leg 2)
q_pri = [Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") for _ in range(4)]
# Leg 1
q_pri[0][2] += vin # High side Drain
q_pri[0][3] += q_pri[1][2] # Low side Drain
q_pri[1][3] += gnd_pri

# Leg 2
q_pri[2][2] += vin
q_pri[2][3] += q_pri[3][2]
q_pri[3][3] += gnd_pri

# Primary Transformer Connection
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
# Primary Winding 1: connects between Leg 1 mid and Leg 2 mid
xfmr[1,2,3] += q_pri[0][3]
xfmr[4,5,6] += q_pri[2][3]

# --- DAB Secondary Bridge ---
q_sec = [Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") for _ in range(4)]
# Leg 1
q_sec[0][2] += vout
q_sec[0][3] += q_sec[1][2]
q_sec[1][3] += gnd_sec

# Leg 2
q_sec[2][2] += vout
q_sec[2][3] += q_sec[3][2]
q_sec[3][3] += gnd_sec

# Secondary Transformer Connection
xfmr[7,8,9] += q_sec[0][3]
xfmr[10,11,12] += q_sec[2][3]

# --- Gate Drivers & Isolated Power ---
# Primary Drivers
drv_pri = [Part("test", "UCC21710", footprint="test:UCC21710") for _ in range(2)]
iso_pwr_pri = [Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC") for _ in range(2)]

for i in range(2):
    # Power
    iso_pwr_pri[i][1] += vdd_3v3 # Simplified primary supply
    iso_pwr_pri[i][2] += gnd
    iso_pwr_pri[i][7] += drv_pri[i][5] # VDD
    iso_pwr_pri[i][6] += drv_pri[i][3] # COM (GND_ISO)
    iso_pwr_pri[i][5] += drv_pri[i][8] # VEE
    
    # Control
    drv_pri[i][15] += vdd_3v3
    drv_pri[i][9] += gnd
    drv_pri[i][14] += vdd_3v3 # Enable
    
    # PWM from MCU (PA8, PA9, PA10, PA11 - simplified)
    drv_pri[i][10] += mcu[29 if i==0 else 30] 
    
    # Outputs to MOSFETs
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv_pri[i][4] += rg_h[1]
    rg_h[2] += q_pri[i*2][1]
    drv_pri[i][6] += rg_l[1]
    rg_l[2] += q_pri[i*2+1][1]

# Secondary Drivers
drv_sec = [Part("test", "UCC21710", footprint="test:UCC21710") for _ in range(2)]
iso_pwr_sec = [Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC") for _ in range(2)]

for i in range(2):
    iso_pwr_sec[i][1] += vdd_3v3
    iso_pwr_sec[i][2] += gnd
    iso_pwr_sec[i][7] += drv_sec[i][5]
    iso_pwr_sec[i][6] += drv_sec[i][3]
    iso_pwr_sec[i][5] += drv_sec[i][8]
    
    drv_sec[i][15] += vdd_3v3
    drv_sec[i][9] += gnd
    drv_sec[i][14] += vdd_3v3
    
    drv_sec[i][10] += mcu[42 if i==0 else 43]
    
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv_sec[i][4] += rg_h[1]
    rg_h[2] += q_sec[i*2][1]
    drv_sec[i][6] += rg_l[1]
    rg_l[2] += q_sec[i*2+1][1]

# --- Bulk Capacitors ---
c_vin = C_film(value="1uF")
c_vin[1] += vin
c_vin[2] += gnd_pri

c_vout = C_film(value="1uF")
c_vout[1] += vout
c_vout[2] += gnd_sec

# --- Decoupling for Drivers ---
for d in drv_pri + drv_sec:
    cd = C_0805(value="100nF")
    cd[1] += d[5]
    cd[2] += d[3]

ERC()
