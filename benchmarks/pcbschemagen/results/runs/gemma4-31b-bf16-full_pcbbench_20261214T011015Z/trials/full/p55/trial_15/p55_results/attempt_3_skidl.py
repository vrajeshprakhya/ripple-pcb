from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_mcu = Net("GND_MCU")
vdd_3v3 = Net("VDD_3V3")

# Isolation Domains
gnd_p1 = Net("GND_P1")
gnd_p2 = Net("GND_P2")
gnd_s1 = Net("GND_S1")
gnd_s2 = Net("GND_S2")

can_txd_ext = Net("CAN_TXD")
can_rxd_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (3.3V for MCU/CAN) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_mcu
u_buck[2] += Net("BUCK_SW")
u_buck[4] += Net("BUCK_FB")
u_buck[5] += Net("BUCK_EN") # Separate net to avoid __NOCONNECT conflict
u_buck[6] += Net("BUCK_BOOT")
u_buck[5] += vdd_3v3 # Enable buck with its own output

# Decoupling for Buck
c_buck_vin = C_0805(value="100nF")
c_buck_vin[1] += vin
c_buck_vin[2] += gnd_mcu

l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
l_buck[1] += Net("BUCK_SW")
l_buck[2] += vdd_3v3

c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vdd_3v3
c_buck_out[2] += gnd_mcu

r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="47k")
r_fb1[1] += vdd_3v3
r_fb1[2] += u_buck[4]
r_fb2[1] += u_buck[4]
r_fb2[2] += gnd_mcu

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd_mcu
mcu[9] += vdd_3v3
mcu[8] += gnd_mcu
mcu[44] += gnd_mcu # BOOT0
mcu[7] += vdd_3v3 # NRST pull-up

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd_mcu
can_trv[8] += gnd_mcu
can_trv[1] += mcu[33] 
can_trv[4] += mcu[32] 
can_trv[7] += can_h
can_trv[6] += can_l
can_trv[5] += Net("CAN_VREF") # Avoid NC role conflict

can_txd_ext += can_trv[1]
can_rxd_ext += can_trv[4]

# --- Current Sensing ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd_mcu
ina[7, 3] += gnd_mcu
ina[8] += vin # Sense+
r_shunt = R_0805(value="10m")
r_shunt[1] += ina[8] # Connect shunt across 8 and 1
r_shunt[2] += ina[1] # Sense-
ina[1] += r_shunt[2]
ina[5] += mcu[10]

# --- DAB Power Stage ---
q_p1_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p1_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p2_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p2_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_p1_h[2] += vin
q_p1_h[3] += Net("P_NODE_1")
q_p1_l[2] += Net("P_NODE_1")
q_p1_l[3] += gnd_mcu

q_p2_h[2] += vin
q_p2_h[3] += Net("P_NODE_2")
q_p2_l[2] += Net("P_NODE_2")
q_p2_l[3] += gnd_mcu

q_s1_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s1_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s2_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s2_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_s1_h[2] += vout
q_s1_h[3] += Net("S_NODE_1")
q_s1_l[2] += Net("S_NODE_1")
q_s1_l[3] += Net("GND_S_REF")

q_s2_h[2] += vout
q_s2_h[3] += Net("S_NODE_2")
q_s2_l[2] += Net("S_NODE_2")
q_s2_l[3] += Net("GND_S_REF")

xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += Net("P_NODE_1")
xfmr[4,5,6] += Net("P_NODE_2")
xfmr[7,8,9] += Net("S_NODE_1")
xfmr[10,11,12] += Net("S_NODE_2")

l_dab = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_dab[1,2,3,4,5,6] += vin
l_dab[7,8,9,10,11,12] += Net("P_NODE_1")

# --- Gate Drivers and Isolated Power ---
def create_half_bridge_driver(mcu_pins, q_h, q_l, gnd_iso, v_in_dc):
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += v_in_dc
    dcdc[2] += gnd_mcu
    
    # Decoupling for DC/DC Primary
    c_pri = C_0805(value="100nF")
    c_pri[1] += v_in_dc
    c_pri[2] += gnd_mcu
    
    vdd_drv = Net("VDD_DRV_" + gnd_iso.name)
    vee_drv = Net("VEE_DRV_" + gnd_iso.name)
    dcdc[7] += vdd_drv
    dcdc[6] += gnd_iso
    dcdc[5] += vee_drv
    
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vdd_3v3
    drv[9] += gnd_mcu
    drv[14] += vdd_3v3
    drv[10] += mcu_pins[0]
    drv[11] += mcu_pins[1]
    drv[5] += vdd_drv
    drv[3] += gnd_iso
    drv[8] += vee_drv
    
    # Connect unused driver pins to separate nets to avoid role conflicts
    drv[1, 2, 7, 12, 13, 16] += Net("DRV_NC_" + gnd_iso.name)
    
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    drv[4] += rg_h[1]
    rg_h[2] += q_h[1]
    drv[6] += rg_l[1]
    rg_l[2] += q_l[1]
    
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_drv
    c_dec[2] += gnd_iso
    return drv

create_half_bridge_driver([mcu[29], mcu[30]], q_p1_h, q_p1_l, gnd_p1, vin)
create_half_bridge_driver([mcu[31], mcu[28]], q_p2_h, q_p2_l, gnd_p2, vin)
create_half_bridge_driver([mcu[42], mcu[43]], q_s1_h, q_s1_l, gnd_s1, vout)
create_half_bridge_driver([mcu[45], mcu[46]], q_s2_h, q_s2_l, gnd_s2, vout)

c_in = C_film(value="1uF")
c_in[1] += vin
c_in[2] += gnd_mcu

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += Net("GND_S_REF")

c_mcu = C_0805(value="100nF")
c_mcu[1] += vdd_3v3
c_mcu[2] += gnd_mcu

ERC()
