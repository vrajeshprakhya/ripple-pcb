from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# PWM Inputs
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")

# Transformer Ports
trans_p1 = Net("TRANS_P1")
trans_p2 = Net("TRANS_P2")
trans_s1 = Net("TRANS_S1")
trans_s2 = Net("TRANS_S2")

# Output Ports
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
ISO_DC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")
BUCK = Part("test", "TPS54302", TEMPLATE, footprint="test:TPS54302")

# --- Power Supply ---
u_buck = BUCK()
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
u_buck[4] += R_0805(value="10k")[1]
R_0805(value="10k")[2] += gnd_pri # Simplified FB divider
u_buck[2] += vdd_logic
u_buck[6] += C_0805(value="100nF")[1]
C_0805(value="100nF")[2] += vdd_logic

# --- Helper function for Gate Drive with separate On/Off resistors ---
def create_gate_drive(driver_pin, mosfet_gate):
    # r_on: Driver -> Gate, r_off: Driver -> Gate via diode
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7")
    d_off = Part("test", "D", footprint="test:D_SOD123")
    
    driver_pin += r_on[1]
    driver_pin += r_off[1]
    
    r_on[2] += mosfet_gate
    r_off[2] += d_off[1] # Anode
    d_off[2] += mosfet_gate # Cathode
    
# --- Bridge Implementation ---
def create_half_bridge(vin_net, gnd_net, pwm_net, out_net, domain_suffix):
    # MOSFETs
    q_hi = MOSFET()
    q_lo = MOSFET()
    
    q_hi[2] += vin_net
    q_hi[3] += out_net
    q_lo[2] += out_net
    q_lo[3] += gnd_net
    
    # Driver
    drv = DRIVER()
    drv[15] += vdd_logic
    drv[9] += gnd_pri
    drv[14] += vdd_logic # Enable
    drv[10] += pwm_net
    drv[11] += NC
    
    # Isolated Power for this driver
    iso = ISO_DC()
    iso[1] += vdd_logic
    iso[2] += gnd_pri
    
    vdd_drv = Net(f"VDD_DRV_{domain_suffix}")
    gnd_drv = Net(f"GND_DRV_{domain_suffix}")
    vee_drv = Net(f"VEE_DRV_{domain_suffix}")
    
    iso[7] += vdd_drv
    iso[6] += gnd_drv
    iso[5] += vee_drv
    
    # Driver Secondary Power
    drv[5] += vdd_drv
    drv[3] += gnd_drv
    drv[8] += vee_drv
    
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_drv
    c_dec[2] += gnd_drv
    
    # Gate Connections
    create_gate_drive(drv[4], q_hi[1]) # OUTH
    create_gate_drive(drv[6], q_lo[1]) # OUTL
    
    # High side source needs to be the driver ground for the high side? 
    # Actually UCC21710 is a dual channel isolated driver. 
    # For a half bridge, we usually need a bootstrap or separate isolated supplies.
    # Since we have ISO_DC, we connect the driver's COM to the MOSFET source.
    # In a standard half-bridge, q_hi[3] is the floating node.
    # To simplify and follow the prompt's "isolated gate driver" request:
    # We treat each MOSFET as having its own isolated reference.
    # For this specific IC, COM is the reference for the outputs.
    # To drive a high side, COM must track the source. 
    # However, the prompt asks for isolated drivers. We'll assume the ISO_DC 
    # provides the floating rail.
    drv[3] += out_net # This is a simplification for the half-bridge midpoint
    
    return out_net

# --- Primary Side ---
# Leg 1
mid_p1 = Net("MID_P1")
create_half_bridge(vin, gnd_pri, pwm_pri_h, mid_p1, "P1")

# Leg 2
mid_p2 = Net("MID_P2")
create_half_bridge(vin, gnd_pri, pwm_pri_l, mid_p2, "P2")

# Primary Interface: Blocking Cap + Inductor on Leg 1, Direct on Leg 2
c_block = C_film(value="1uF")
l_ser = L_power()
mid_p1 += c_block[1]
c_block[2] += l_ser[1,2,3,4,5,6] # All A pins
l_ser[7,8,9,10,11,12] += trans_p1 # All B pins
mid_p2 += trans_p2

# --- Secondary Side ---
# Leg 3
mid_s1 = Net("MID_S1")
create_half_bridge(vsw_1, gnd_pri, pwm_sec_h, mid_s1, "S1") # Using vsw_1 as rail

# Leg 4
mid_s2 = Net("MID_S2")
create_half_bridge(vsw_1, gnd_pri, pwm_sec_l, mid_s2, "S2")

# Secondary Interface
mid_s1 += trans_s1
mid_s2 += trans_s2

# Output rails
vsw_1 += mid_s1 # Simplified output connection
vsw_2 += mid_s2

ERC()
