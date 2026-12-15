from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
gnd_sec_l = Net("GND_SEC_L") # Secondary Low side
gnd_sec_h = Net("GND_SEC_H") # Secondary High side
vdd_3v3 = Net("VDD_3V3")
can_tx = Net("CAN_TXD")
can_rx = Net("CAN_RXD")
can_h_net = Net("CANH")
can_l_net = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- MCU and Communication ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd_pri
mcu[9] += vdd_3v3 # VDDA
mcu[8] += gnd_pri # VSSA
mcu[44] += gnd_pri # BOOT0
mcu[7] += vdd_3v3 # NRST pullup (simplified)

can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd_pri
can_trv[8] += gnd_pri # High speed mode
can_trv[1] += mcu[26] # MCU CAN_TX -> TRV D
can_trv[4] += mcu[25] # TRV R -> MCU CAN_RX
can_trv[7] += can_h_net
can_trv[6] += can_l_net

# --- Power Supply (3.3V) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin # Simplified: assuming VIN is regulated or auxiliary
buck[1] += gnd_pri
buck[5] += NC
# Feedback loop for 3.3V
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2.2k")
buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd_pri
# Output Filter
l_buck = Part("test", "L", footprint="test:L_0805", value="4.7uH")
buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
c_buck = C_0805(value="10uF")
c_buck[1] += vdd_3v3
c_buck[2] += gnd_pri

# --- Current Sense ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd_pri
ina[7, 3] += gnd_pri # REF pins to GND
ina[5] += mcu[10] # Output to ADC_IN0
r_shunt = R_0805(value="10m")
# Current path: VIN -> r_shunt -> Bridge
vin += r_shunt[1]
shunt_out = Net("SHUNT_OUT")
r_shunt[2] += shunt_out
ina[8] += vin
ina[1] += shunt_out

# --- DAB Power Stage ---
# Primary Bridge
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Primary connections
q1[2] += shunt_out # Drain High
q2[3] += shunt_out # Source High
q2[2] += q3[2]     # Midpoint
q3[3] += gnd_pri   # Source Low
q4[2] += q3[3]     # Low side
q4[3] += gnd_pri
q1[3] += q4[2]     # Simplified H-bridge structure

# Transformer and Inductor
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
l_leak = Part("test", "Inductor_power", footprint="test:Inductor_power")
# Primary side of XFMR
xfmr[1,2,3] += q1[3] # Primary 1
xfmr[4,5,6] += q3[2] # Primary 2
# Leakage inductor in series with Primary 1
# Re-routing: q1[3] -> l_leak -> xfmr[1,2,3]
mid_leak = Net("MID_LEAK")
q1[3] += l_leak[1,2,3,4,5,6]
l_leak[7,8,9,10,11,12] += xfmr[1,2,3]

# Secondary Bridge
q5 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q6 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q7 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q8 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

xfmr[7,8,9] += q5[2]
xfmr[10,11,12] += q7[2]
q5[3] += q6[2]
q6[3] += vout
q7[3] += q8[2]
q8[3] += vout
q5[2] += q7[2] # Simplified secondary H-bridge

# --- Gate Drivers and Isolated Power ---
# We need 4 drivers. Let's define a helper for the driver + iso-power block
def add_driver_block(mcu_pin_h, mcu_pin_l, q_high, q_low, gnd_ref, pwr_net):
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    # Primary side
    drv[15] += vdd_3v3
    drv[9] += gnd_pri
    drv[10] += mcu_pin_h
    drv[11] += mcu_pin_l
    drv[14] += vdd_3v3
    
    # Isolated Power
    iso_pwr[1] += vdd_3v3 # Simplified input
    iso_pwr[2] += gnd_pri
    iso_pwr[7] += drv[5] # VDD
    iso_pwr[6] += gnd_ref # 0V
    iso_pwr[5] += drv[8] # VEE
    
    # Secondary side
    drv[3] += gnd_ref
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]
    rg_h[2] += q_high[1]
    drv[6] += rg_l[1]
    rg_l[2] += q_low[1]
    
    return drv

# Instantiate drivers for the 4 legs
add_driver_block(mcu[29], mcu[30], q1, q2, gnd_pri, vdd_3v3)
add_driver_block(mcu[31], mcu[32], q3, q4, gnd_pri, vdd_3v3)
add_driver_block(mcu[33], mcu[34], q5, q6, gnd_sec_l, vdd_3v3)
add_driver_block(mcu[37], mcu[38], q7, q8, gnd_sec_h, vdd_3v3)

# --- Decoupling and Bulk ---
c_vin = C_film(value="1uF")
c_vin[1] += vin
c_vin[2] += gnd_pri

c_vout = C_film(value="1uF")
c_vout[1] += vout
c_vout[2] += gnd_sec_l

# MCU Decoupling
c_mcu = C_0805(value="100nF")
c_mcu[1] += vdd_3v3
c_mcu[2] += gnd_pri

ERC()
