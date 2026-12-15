from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND") # Logic Ground
vdd_3v3 = Net("VDD_3V3")

# Isolation Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_drv_pri = Net("VDD_DRV_PRI")
vee_drv_pri = Net("VEE_DRV_PRI")
vdd_drv_sec = Net("VDD_DRV_SEC")
vee_drv_sec = Net("VEE_DRV_SEC")

# Signal Nets
can_txd_ext = Net("CAN_TXD")
can_rxd_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (Buck for MCU) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC # EN floating
u_buck[6] += C_0805(value="100nF")[1] # Boot cap
C_0805(value="100nF")[1] += u_buck[6]
C_0805(value="100nF")[2] += u_buck[2] # Simplification for boot

# Feedback loop for 3.3V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd
u_buck[2] += vdd_3v3 # SW to VOUT (simplified)

# --- MCU & CAN ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9] += vdd_3v3
mcu[23, 35, 47, 8] += gnd
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST pullup

can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed
can_trv[1] += mcu[33] # MCU CAN_TX -> TRV D
can_trv[4] += mcu[32] # TRV R -> MCU CAN_RX
can_trv[7] += can_h
can_trv[6] += can_l

# --- Current Sensing ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd # REF pins
ina[8] += vin # Sense +
r_shunt = R_0805(value="10m") # Shunt
ina[1] += r_shunt[1]
r_shunt[2] += gnd_pri
ina[5] += mcu[10] # Output to ADC PA0

# --- Isolated Power for Drivers ---
# Primary side DC/DC
iso_pri = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pri[1] += vdd_3v3 # Primary input (simplified)
iso_pri[2] += gnd
iso_pri[7] += vdd_drv_pri
iso_pri[6] += gnd_pri
iso_pri[5] += vee_drv_pri

# Secondary side DC/DC
iso_sec = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_sec[1] += vdd_3v3
iso_sec[2] += gnd
iso_sec[7] += vdd_drv_sec
iso_sec[6] += gnd_sec
iso_sec[5] += vee_drv_sec

# --- DAB Power Stage ---
# Primary Bridge
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Secondary Bridge
q5 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q6 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q7 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q8 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Transformer & Inductor
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1, 2, 3] += vin
xfmr[4, 5, 6] += Net("PRI_MID")
xfmr[7, 8, 9] += vout
xfmr[10, 11, 12] += Net("SEC_MID")

l_leak = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_leak[1, 2, 3, 4, 5, 6] += Net("PRI_MID")
l_leak[7, 8, 9, 10, 11, 12] += Net("PRI_SENSE")

# Primary Bridge Connections
q1[2] += vin
q1[3] += Net("PRI_SENSE")
q2[2] += vin
q2[3] += Net("PRI_SENSE")
q3[2] += Net("PRI_SENSE")
q3[3] += gnd_pri
q4[2] += Net("PRI_SENSE")
q4[3] += gnd_pri

# Secondary Bridge Connections
q5[2] += vout
q5[3] += Net("SEC_SENSE")
q6[2] += vout
q6[3] += Net("SEC_SENSE")
q7[2] += Net("SEC_SENSE")
q7[3] += gnd_sec
q8[2] += Net("SEC_SENSE")
q8[3] += gnd_sec

# --- Gate Drivers ---
# Primary Drivers (simplified to 2 drivers for the bridge legs)
drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
drv1[15] += vdd_3v3
drv1[9] += gnd
drv1[5] += vdd_drv_pri
drv1[3] += gnd_pri
drv1[8] += vee_drv_pri
drv1[10] += mcu[29] # PA8
drv1[4] += R_0805(value="10")[1]
R_0805(value="10")[2] += q1[1]
drv1[6] += R_0805(value="10")[1]
R_0805(value="10")[2] += q3[1]

drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
drv2[15] += vdd_3v3
drv2[9] += gnd
drv2[5] += vdd_drv_pri
drv2[3] += gnd_pri
drv2[8] += vee_drv_pri
drv2[10] += mcu[30] # PA9
drv2[4] += R_0805(value="10")[1]
R_0805(value="10")[2] += q2[1]
drv2[6] += R_0805(value="10")[1]
R_0805(value="10")[2] += q4[1]

# Secondary Drivers
drv3 = Part("test", "UCC21710", footprint="test:UCC21710")
drv3[15] += vdd_3v3
drv3[9] += gnd
drv3[5] += vdd_drv_sec
drv3[3] += gnd_sec
drv3[8] += vee_drv_sec
drv3[10] += mcu[31] # PA10
drv3[4] += R_0805(value="10")[1]
R_0805(value="10")[2] += q5[1]
drv3[6] += R_0805(value="10")[1]
R_0805(value="10")[2] += q7[1]

drv4 = Part("test", "UCC21710", footprint="test:UCC21710")
drv4[15] += vdd_3v3
drv4[9] += gnd
drv4[5] += vdd_drv_sec
drv4[3] += gnd_sec
drv4[8] += vee_drv_sec
drv4[10] += mcu[11] # PA1
drv4[4] += R_0805(value="10")[1]
R_0805(value="10")[2] += q6[1]
drv4[6] += R_0805(value="10")[1]
R_0805(value="10")[2] += q8[1]

# Decoupling
C_0805(value="100nF")[1] += vdd_3v3
C_0805(value="100nF")[2] += gnd
C_0805(value="100nF")[1] += vdd_drv_pri
C_0805(value="100nF")[2] += gnd_pri
C_0805(value="100nF")[1] += vdd_drv_sec
C_0805(value="100nF")[2] += gnd_sec

ERC()
