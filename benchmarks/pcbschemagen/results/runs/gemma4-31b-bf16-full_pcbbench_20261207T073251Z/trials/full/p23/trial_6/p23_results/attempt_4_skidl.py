from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
grid_l = Net("GRID_L")
grid_n = Net("GRID_N")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", footprint="test:UCC21710")
ISO_DC = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
L_POWER = Part("test", "Inductor_power", footprint="test:Inductor_power")

# --- Power Supply ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
u_buck[6] += u_buck[2]

rfb1 = R_0805(value="100k")
rfb1[1] += vdd_logic
rfb1[2] += u_buck[4]
rfb2 = R_0805(value="10k")
rfb2[1] += u_buck[4]
rfb2[2] += gnd_pri
u_buck[2] += vdd_logic

cbuck = C_0805(value="10uF")
cbuck[1] += vdd_logic
cbuck[2] += gnd_pri

# --- Half-Bridge Implementation ---
def create_half_bridge(pwm_h, pwm_l, out_net, id_suffix):
    gnd_hs = Net(f"GND_HS_{id_suffix}")
    gnd_ls = Net(f"GND_LS_{id_suffix}")
    vdd_hs = Net(f"VDD_HS_{id_suffix}")
    vee_hs = Net(f"VEE_HS_{id_suffix}")

    q_h = MOSFET()
    q_l = MOSFET()
    q_h[2] += vin
    q_h[3] += out_net
    q_l[2] += out_net
    q_l[3] += gnd_ls

    drv = DRIVER()
    drv[15] += vdd_logic
    drv[9] += gnd_pri
    drv[14] += vdd_logic
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[3] += gnd_hs
    drv[5] += vdd_hs
    drv[8] += vee_hs
    drv[1] += NC
    drv[2] += NC
    drv[7] += NC
    drv[12] += NC
    drv[13] += NC
    drv[16] += NC

    iso = ISO_DC()
    iso[1] += vdd_logic
    iso[2] += gnd_pri
    iso[7] += vdd_hs
    iso[6] += gnd_hs
    iso[5] += vee_hs

    def gate_circuit(drv_pin, mos_gate, gnd_ref):
        # Turn-on path
        r_on = R_0805(value="10k")
        d_on = D_SOD123() # Bypass R_on during turn-off
        # Turn-off path
        r_off = R_0805(value="4.7k")
        d_off = D_SOD123() # Bypass R_off during turn-on
        
        drv_pin += r_on[1]
        r_on[2] += mos_gate
        drv_pin += d_on[2]
        d_on[1] += mos_gate
        
        drv_pin += r_off[1]
        r_off[2] += mos_gate
        drv_pin += d_off[1]
        d_off[2] += mos_gate
        
        rpull = R_0805(value="47k")
        rpull[1] += mos_gate
        rpull[2] += gnd_ref

    gate_circuit(drv[4], q_h[1], gnd_hs)
    gate_circuit(drv[6], q_l[1], gnd_ls)

    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_hs
    c_dec[2] += gnd_hs

create_half_bridge(pwm_1h, pwm_1l, vsw_1, "1")
create_half_bridge(pwm_2h, pwm_2l, vsw_2, "2")

# --- Output Filter ---
l_filt1 = L_POWER()
l_filt1[1,2,3,4,5,6] += vsw_1
l_filt1[7,8,9,10,11,12] += grid_l

l_filt2 = L_POWER()
l_filt2[1,2,3,4,5,6] += vsw_2
l_filt2[7,8,9,10,11,12] += grid_n

ERC()
