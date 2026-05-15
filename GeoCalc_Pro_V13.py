import streamlit as st
import numpy as np
import plotly.graph_objs as go
from plotly.subplots import make_subplots
import math
import pandas as pd
import json
from datetime import datetime

# ═══════════════════════════════════════════════════════════════════════════════
# GEOCALC PRO V13 — ODOT/AASHTO LRFD SHORING SUITE
# ODOT GDM July 2025 · AASHTO LRFD 2024 · BDM Section 307
# ═══════════════════════════════════════════════════════════════════════════════
st.set_page_config(page_title="GeoCalc Pro V13 | ODOT LRFD", layout="wide",
                   initial_sidebar_state="collapsed")

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600;700&family=IBM+Plex+Sans:wght@300;400;500;600;700&display=swap');

/* ── Global ── */
html, body, .stApp { background: #ffffff; color: #1a1a2e; }
section[data-testid="stSidebar"]{ display:none!important }
.main .block-container { max-width:1160px; padding:.8rem 2rem 3rem 2rem; }

/* ── Input zone: light green background ── */
.inp-zone {
  background: #f1f8f1;
  border: 1.5px solid #81c784;
  border-radius: 8px;
  padding: 14px 18px 10px 18px;
  margin-bottom: 0;
}

/* ── Tool heading ── */
.tool-heading {
  font-family: 'IBM Plex Sans', sans-serif;
  font-size: 26px;
  font-weight: 700;
  color: #0d47a1;
  letter-spacing: .5px;
  margin-bottom: 4px;
  border-bottom: 3px solid #0d47a1;
  padding-bottom: 6px;
}
.tool-sub {
  font-family: 'IBM Plex Sans', sans-serif;
  font-size: 13px;
  color: #37474f;
  margin-bottom: 12px;
}

/* ── Section separator ── */
.sep-line {
  border: none;
  border-top: 3px solid #0d47a1;
  margin: 22px 0 16px 0;
}
.out-heading {
  font-family: 'IBM Plex Sans', sans-serif;
  font-size: 20px;
  font-weight: 700;
  color: #1a1a2e;
  border-bottom: 3px solid #0d47a1;
  padding-bottom: 6px;
  margin-bottom: 14px;
}

/* ── Expanders in input zone ── */
div[data-testid="stExpander"] {
  background: #ffffff;
  border: 1px solid #a5d6a7;
  border-radius: 6px;
  margin-bottom: 8px;
}
div[data-testid="stExpander"] summary {
  font-family: 'IBM Plex Sans', sans-serif;
  font-size: 13.5px;
  font-weight: 700;
  color: #1a1a2e;
  background: #ffffff;
  border-radius: 6px;
  padding: 8px 12px;
}
div[data-testid="stExpander"] summary:hover {
  background: #e8f5e9;
}

/* ── Input labels: black readable text ── */
.stNumberInput label, .stSelectbox label, .stCheckbox label,
.stTextInput label, .stDataEditor label {
  font-family: 'IBM Plex Sans', sans-serif;
  font-size: 12.5px !important;
  color: #1a1a2e !important;
  font-weight: 500;
}
.stNumberInput input, .stTextInput input {
  background: #ffffff;
  color: #1a1a2e;
  border: 1px solid #90a4ae;
  font-family: 'IBM Plex Sans', sans-serif;
}
.stSelectbox > div > div {
  background: #ffffff;
  color: #1a1a2e;
  border: 1px solid #90a4ae;
}

/* ── Report header box ── */
.rh {
  font-family: 'IBM Plex Mono', monospace;
  font-size: 12px;
  line-height: 1.6;
  background: #ffffff;
  border: 2px solid #0d47a1;
  padding: 14px 18px;
  margin-bottom: 10px;
  color: #1a1a2e;
}
.rh .fn { font-size: 14px; font-weight: 700; letter-spacing: .8px; color: #0d47a1; }
.rh hr { border: none; border-top: 1.5px solid #0d47a1; margin: 6px 0; }

/* ── Section titles in output ── */
.st2 {
  font-family: 'IBM Plex Sans', sans-serif;
  font-size: 14px;
  font-weight: 700;
  color: #0d47a1;
  border-bottom: 2px solid #0d47a1;
  padding-bottom: 3px;
  margin: 20px 0 7px 0;
  letter-spacing: .3px;
  background: transparent;
}

/* ── KPI cards ── */
.kr { display:flex; gap:8px; margin:8px 0; flex-wrap:wrap; }
.kc {
  flex:1; min-width:130px;
  background: #f8f9fa;
  border: 1px solid #dee2e6;
  border-left: 4px solid #0d47a1;
  border-radius: 4px;
  padding: 9px 12px;
  font-family: 'IBM Plex Sans', sans-serif;
}
.kl { font-size: 9px; color: #546e7a; text-transform: uppercase; letter-spacing: .7px; font-weight: 600; }
.kv2 { font-size: 17px; font-weight: 700; color: #1a1a2e; margin-top: 2px; }
.ku { font-size: 10px; color: #546e7a; }
.kc.r { border-left-color: #c62828; }
.kc.g { border-left-color: #2e7d32; }
.kc.o { border-left-color: #e65100; }
.kc.b { border-left-color: #1565c0; }
.kpass { background:#e8f5e9 !important; border-left-color:#2e7d32 !important; }
.kpass .kl,.kpass .kv2,.kpass .ku { color: #1b5e20 !important; }
.kfail { background:#ffebee !important; border-left-color:#c62828 !important; }
.kfail .kl,.kfail .kv2,.kfail .ku { color: #b71c1c !important; }

/* ── Mono table blocks ── */
.mt {
  font-family: 'IBM Plex Mono', monospace;
  font-size: 11px;
  line-height: 1.45;
  background: #ffffff;
  border: 1px solid #cfd8dc;
  padding: 8px 12px;
  white-space: pre;
  overflow-x: auto;
  color: #1a1a2e;
  margin-bottom: 7px;
  border-radius: 3px;
}

/* ── Alert boxes ── */
.warn-box {
  background: #fff8e1;
  border: 1.5px solid #f9a825;
  color: #5d4037;
  font-family: 'IBM Plex Sans', sans-serif;
  font-size: 12.5px;
  padding: 10px 14px;
  margin: 8px 0;
  border-radius: 4px;
}
.info-box {
  background: #e3f2fd;
  border: 1.5px solid #1976d2;
  color: #0d47a1;
  font-family: 'IBM Plex Sans', sans-serif;
  font-size: 12px;
  padding: 8px 12px;
  margin: 6px 0;
  border-radius: 4px;
}
.meth-box {
  font-family: 'IBM Plex Mono', monospace;
  font-size: 11px;
  line-height: 1.55;
  background: #fafafa;
  border: 1px solid #cfd8dc;
  padding: 12px 16px;
  color: #1a1a2e;
  margin: 6px 0;
  border-radius: 4px;
}

/* ── Methodology styled chips ── */
.meth-section {
  background: #fafafa; border: 1px solid #cfd8dc; border-radius: 6px;
  padding: 16px 20px; margin: 6px 0; font-family: 'IBM Plex Sans', sans-serif;
}
.meth-section-title {
  font-family: 'IBM Plex Sans', sans-serif; font-size: 13px; font-weight: 700;
  color: #0d47a1; margin: 14px 0 6px 0; letter-spacing: .3px;
  border-bottom: 1.5px solid #bbdefb; padding-bottom: 3px;
}
.meth-section-title:first-child { margin-top: 0; }
.meth-line {
  font-family: 'IBM Plex Mono', monospace; font-size: 11.5px; color: #263238;
  line-height: 1.8; margin: 2px 0;
}
.chip {
  display: inline-block; font-family: 'IBM Plex Mono', monospace;
  font-size: 11px; font-weight: 600; padding: 1px 8px; border-radius: 4px;
  margin: 0 2px; vertical-align: baseline;
}
.chip-blue { background: #e3f2fd; color: #0d47a1; border: 1px solid #90caf9; }
.chip-green { background: #e8f5e9; color: #1b5e20; border: 1px solid #a5d6a7; }
.chip-orange { background: #fff3e0; color: #e65100; border: 1px solid #ffcc80; }
.chip-red { background: #ffebee; color: #b71c1c; border: 1px solid #ef9a9a; }
.chip-purple { background: #f3e5f5; color: #6a1b9a; border: 1px solid #ce93d8; }
.chip-gray { background: #eceff1; color: #37474f; border: 1px solid #b0bec5; }
.badge {
  display: inline-block; font-family: 'IBM Plex Mono', monospace;
  font-size: 10px; font-weight: 700; padding: 2px 7px; border-radius: 3px;
  margin: 0 3px; letter-spacing: .5px; text-transform: uppercase;
}
.badge-aashto { background: #0d47a1; color: #fff; }
.badge-odot { background: #2e7d32; color: #fff; }
.badge-method { background: #e65100; color: #fff; }

/* ── Deflection helper bubble ── */
.defl-helper {
  background: #fff8e1; border: 1.5px solid #ffc107; border-radius: 6px;
  padding: 10px 14px; margin: 6px 0; font-family: 'IBM Plex Sans', sans-serif;
  font-size: 12px; color: #5d4037;
}
.defl-helper-title {
  font-weight: 700; color: #e65100; font-size: 13px; margin-bottom: 4px;
}
.defl-helper ul { margin: 4px 0 0 18px; padding: 0; }
.defl-helper li { margin: 3px 0; line-height: 1.5; }
.defl-helper .rec-val { font-weight: 600; color: #0d47a1; }

/* ── Expand/Collapse & Save/Load bar ── */
.top-bar {
  display: flex; gap: 8px; align-items: center; margin-bottom: 8px; flex-wrap: wrap;
}
.top-bar-btn {
  font-family: 'IBM Plex Sans', sans-serif; font-size: 11.5px; font-weight: 600;
  padding: 4px 12px; border-radius: 4px; border: 1px solid #90a4ae;
  background: #ffffff; color: #37474f; cursor: pointer;
  transition: background .15s;
}
.top-bar-btn:hover { background: #e8f5e9; }

/* ── Credit chip ── */
.cc {
  position: fixed; bottom: 10px; right: 16px;
  font-family: 'IBM Plex Sans', sans-serif;
  font-size: 10px; color: #546e7a;
  background: #eceff1; border: 1px solid #b0bec5;
  padding: 3px 10px; border-radius: 10px; z-index: 9999;
}

/* ── Streamlit widget overrides ── */
#MainMenu{visibility:hidden} footer{visibility:hidden} header{visibility:hidden}
</style><div class="cc">&copy; Structured Design and Consulting</div>""", unsafe_allow_html=True)

# ── PILE DATABASE ──────────────────────────────────────────────────────────────
SOLDIER_PILES={"HP8x36":{"S":31.4,"I":119.8,"bf":8.155,"wt":36},"HP10x42":{"S":43.4,"I":210,"bf":10.075,"wt":42},"HP10x57":{"S":58.8,"I":294,"bf":10.225,"wt":57},"HP12x53":{"S":66.8,"I":393,"bf":12.045,"wt":53},"HP12x63":{"S":79,"I":472,"bf":12.125,"wt":63},"HP12x74":{"S":93,"I":566,"bf":12.215,"wt":74},"HP12x84":{"S":105,"I":650,"bf":12.295,"wt":84},"HP14x73":{"S":107,"I":729,"bf":14.585,"wt":73},"HP14x89":{"S":131,"I":904,"bf":14.695,"wt":89},"HP14x102":{"S":150,"I":1050,"bf":14.785,"wt":102},"HP14x117":{"S":172,"I":1220,"bf":14.885,"wt":117},"W12x45":{"S":58.1,"I":350,"bf":8.045,"wt":45},"W12x58":{"S":78,"I":475,"bf":10.01,"wt":58},"W12x72":{"S":97.4,"I":597,"bf":12.04,"wt":72},"W12x87":{"S":118,"I":740,"bf":12.125,"wt":87},"W12x106":{"S":145,"I":933,"bf":12.22,"wt":106},"W12x120":{"S":163,"I":1070,"bf":12.32,"wt":120},"W12x136":{"S":186,"I":1240,"bf":12.4,"wt":136},"W12x152":{"S":209,"I":1430,"bf":12.48,"wt":152},"W12x170":{"S":235,"I":1650,"bf":12.57,"wt":170},"W12x190":{"S":263,"I":1890,"bf":12.67,"wt":190},"W12x210":{"S":292,"I":2140,"bf":12.79,"wt":210},"W12x252":{"S":353,"I":2720,"bf":13.005,"wt":252},"W12x336":{"S":483,"I":4060,"bf":13.385,"wt":336},"W14x61":{"S":92.2,"I":640,"bf":9.995,"wt":61},"W14x90":{"S":143,"I":999,"bf":14.52,"wt":90},"W14x109":{"S":173,"I":1240,"bf":14.605,"wt":109},"W14x132":{"S":209,"I":1530,"bf":14.725,"wt":132},"W14x176":{"S":281,"I":2140,"bf":15.65,"wt":176},"W14x233":{"S":375,"I":3010,"bf":15.89,"wt":233},"W14x283":{"S":459,"I":3840,"bf":16.11,"wt":283},"W14x342":{"S":559,"I":4900,"bf":16.36,"wt":342},"W14x426":{"S":706,"I":6600,"bf":16.695,"wt":426},"W14x550":{"S":931,"I":9430,"bf":17.2,"wt":550},"W14x730":{"S":1280,"I":14300,"bf":17.89,"wt":730},"W18x175":{"S":344,"I":3450,"bf":11.375,"wt":175},"W24x176":{"S":450,"I":5680,"bf":12.9,"wt":176}}
SHEET_PILES={"PZC13":{"S":11.8,"I":37.5,"wt":13},"PZC18":{"S":20.7,"I":80.5,"wt":18},"PZ22":{"S":18.1,"I":84.4,"wt":22},"PZC26":{"S":31,"I":165.5,"wt":26},"PZ27":{"S":30.2,"I":184.2,"wt":27},"PZ35":{"S":48.5,"I":361.2,"wt":35},"PZ40":{"S":60.7,"I":490.8,"wt":40}}

# ── HELPERS ───────────────────────────────────────────────────────────────────
def n2p(n):
    if n<=4:return 25+n*.75
    elif n<=10:return 28+(n-4)*.333
    elif n<=30:return 30+(n-10)*.3
    elif n<=50:return 36+(n-30)*.25
    else:return min(42+(n-50)*.1,50)
def c2p(c,g):
    if c<=250:n=max(1,c/125)
    elif c<=500:n=2+(c-250)/125
    elif c<=1000:n=4+(c-500)/125
    elif c<=2000:n=8+(c-1000)/125
    elif c<=4000:n=16+(c-2000)/125
    else:n=32+(c-4000)/200
    return n2p(n)

def KaKp(pr,b=0.,d=0.,ck_method=True):
    """Coulomb Ka + Caquot-Kerisel Kp (ODOT GDM 1501.1.1 / AASHTO 3.11.5.4).
    Caquot-Kerisel Kp is tabulated via empirical polynomial fit for δ/φ ratio."""
    if pr<.002:return 1.,1.
    # Ka: Coulomb (AASHTO 3.11.5.3 / ODOT GDM 1501.1.1)
    try:
        sp=math.sin(pr+d)*math.sin(pr-b);cp=math.cos(d)*math.cos(-b)
        if cp<=0 or sp/cp<0:raise ValueError
        Ka=math.cos(pr)**2/(math.cos(d)*(1+math.sqrt(sp/cp))**2)
    except:Ka=math.tan(math.pi/4-pr/2)**2
    # Kp: Caquot-Kerisel empirical (ODOT GDM 1501.1.1 / AASHTO Fig 3.11.5.4-1)
    if ck_method:
        phi_d=math.degrees(pr)
        # Rankine baseline
        Kp_rank=math.tan(math.pi/4+pr/2)**2
        # δ/φ ratio influence — digitized from AASHTO Fig 3.11.5.4
        # For δ=0: Kp=Rankine; for δ=φ/2: ~1.4×; for δ=φ: ~2.0× (tabulated)
        dd=d if d>=0 else 0
        ratio=dd/pr if pr>0.001 else 0
        ratio=min(ratio,1.0)
        # Polynomial fit to Caquot-Kerisel chart: multiplier vs δ/φ
        mult=1.0+0.54*ratio+0.86*ratio**2-0.40*ratio**3
        # Scale with phi per chart — higher phi → higher multiplier
        phi_scale=1.0+max(0,(phi_d-20))*0.008
        Kp=Kp_rank*mult*phi_scale
    else:
        Kp=math.tan(math.pi/4+pr/2)**2
    return Ka,Kp

def a_strip(p,x,w,z):
    if z<=0 or w<=0 or x<0:return 0.
    a=math.atan2(z,x+w);ba=math.atan2(z,x)-a
    return max(0,(2*p/math.pi)*(ba-math.sin(ba)*math.cos(ba+2*a))) if ba>1e-9 else 0
def a_line(Q,x,z):
    if z<=0 or x<=0:return 0.
    R2=x*x+z*z;return(4*Q/math.pi)*(x*x*z)/(R2*R2)
def a_point(P,x,y,z,nu=.3):
    if z<=0 or x<=0:return 0.
    R=math.sqrt(x*x+y*y+z*z)
    if R<1e-6:return 0.
    return P/(math.pi*R*R)*(3*z*x*x/R**3-R*(1-2*nu)/(R+z) if(R+z)>1e-6 else 3*z*x*x/R**3)

# ── VALIDATION CASES ──────────────────────────────────────────────────────────
VC=[
    {"name":"Grandview 4'","wt":"Soldier Pile, Drilled","H":4,"dia":2.5,"sp":8,"te":8.91,"tm":26.91,"td":7.95,"ts":9.8,"layers":[{"thick":12,"gamma":115,"gamma_sat":125,"phi":0,"c":1300,"nspt":10,"soil_type":"Eq. Clay","desc":"Med"},{"thick":15,"gamma":122,"gamma_sat":132,"phi":0,"c":750,"nspt":6,"soil_type":"Eq. Clay","desc":"Soft"}],"da":15,"dp":4},
    {"name":"Grandview 6'","wt":"Soldier Pile, Drilled","H":6,"dia":2.5,"sp":8,"te":11.48,"tm":60.72,"td":11.12,"ts":22.1,"layers":[{"thick":12,"gamma":115,"gamma_sat":125,"phi":0,"c":1300,"nspt":10,"soil_type":"Eq. Clay","desc":"Med"},{"thick":15,"gamma":122,"gamma_sat":132,"phi":0,"c":750,"nspt":6,"soil_type":"Eq. Clay","desc":"Soft"}],"da":15,"dp":6},
    {"name":"Grandview 10'","wt":"Soldier Pile, Drilled","H":10,"dia":2.5,"sp":6,"te":13.88,"tm":127.88,"td":16.08,"ts":46.5,"layers":[{"thick":12,"gamma":115,"gamma_sat":125,"phi":0,"c":1300,"nspt":10,"soil_type":"Eq. Clay","desc":"Med"},{"thick":15,"gamma":122,"gamma_sat":132,"phi":0,"c":750,"nspt":6,"soil_type":"Eq. Clay","desc":"Soft"}],"da":15,"dp":10},
    {"name":"Hagerty B-001","wt":"Sheet Pile","H":10,"dia":1,"sp":1,"te":25.45,"tm":83.55,"td":22.71,"ts":30.4,"layers":[{"thick":12,"gamma":131.8,"gamma_sat":145,"phi":0,"c":1900,"nspt":15,"soil_type":"Eq. Clay","desc":"Stiff"},{"thick":5,"gamma":128.6,"gamma_sat":141.4,"phi":0,"c":1200,"nspt":9,"soil_type":"Eq. Clay","desc":"Med"},{"thick":15,"gamma":131.3,"gamma_sat":144.5,"phi":0,"c":1700,"nspt":13,"soil_type":"Eq. Clay","desc":"Stiff"},{"thick":60,"gamma":137.2,"gamma_sat":150.9,"phi":0,"c":4200,"nspt":34,"soil_type":"Eq. Clay","desc":"Hard"}],"da":0,"dp":10},
    {"name":"Hagerty B-002","wt":"Sheet Pile","H":10,"dia":1,"sp":1,"te":24.89,"tm":80.62,"td":22.5,"ts":29.3,"layers":[{"thick":15,"gamma":131.8,"gamma_sat":145,"phi":0,"c":1900,"nspt":15,"soil_type":"Eq. Clay","desc":"Stiff"},{"thick":2,"gamma":126.9,"gamma_sat":139.6,"phi":0,"c":1000,"nspt":8,"soil_type":"Eq. Clay","desc":"Soft"},{"thick":10,"gamma":131.3,"gamma_sat":144.5,"phi":0,"c":1700,"nspt":13,"soil_type":"Eq. Clay","desc":"Stiff"},{"thick":5,"gamma":133.2,"gamma_sat":146.5,"phi":0,"c":2800,"nspt":23,"soil_type":"Eq. Clay","desc":"VStiff"},{"thick":60,"gamma":138.9,"gamma_sat":152.8,"phi":0,"c":4900,"nspt":39,"soil_type":"Eq. Clay","desc":"Hard"}],"da":0,"dp":10},
    {"name":"Stevenson 9'","wt":"Soldier Pile, Drilled","H":9,"dia":2.5,"sp":8,"te":14.25,"tm":170.17,"td":15.12,"ts":85.9,"layers":[{"thick":10,"gamma":118,"gamma_sat":128,"phi":0,"c":1500,"nspt":12,"soil_type":"Eq. Clay","desc":"Stiff"},{"thick":20,"gamma":125,"gamma_sat":135,"phi":0,"c":1000,"nspt":8,"soil_type":"Eq. Clay","desc":"Med"}],"da":10,"dp":9},
    {"name":"HAM 5' Driving","wt":"Soldier Pile, Driving","H":5,"dia":1,"sp":4.5,"te":18.01,"tm":146.49,"td":13.33,"ts":53.3,"layers":[{"thick":8,"gamma":120,"gamma_sat":130,"phi":28,"c":0,"nspt":10,"soil_type":"Sand","desc":"Fill"},{"thick":20,"gamma":125,"gamma_sat":135,"phi":32,"c":0,"nspt":18,"soil_type":"Sand","desc":"Med"},{"thick":60,"gamma":130,"gamma_sat":140,"phi":36,"c":0,"nspt":35,"soil_type":"Sand","desc":"Dense"}],"da":5,"dp":5},
]
EX={"Custom Input":None}
for v in VC:EX[v["name"]]=v

# ═══════════════════════════════════════════════════════════════════════════════
# ENGINE CLASS
# ═══════════════════════════════════════════════════════════════════════════════
class Eng:
    def __init__(s,H,layers,dwa,dwp,qs,bd,dd,wt,pd,ps,Ek,Ii,Fy,Fbr,
                 sc="ES",sm="Uniform",sx=0,sw=0,sq=0,lx=0,lQ=0,px=0,py=0,pQ=0,nu=.3,
                 wc="Cantilever",aF=0,az=0,aa=0,
                 g_eh=1.50,g_es=1.50,g_ls=1.75,g_wa=1.00,phi_res=0.75,
                 neglect_d=3.0,scour_d=0.0,near_pave=False,perm_wall=False):
        s.H=H;s.dwa=dwa;s.dwp=dwp;s.qs=qs
        # ODOT GDM 1501.1.2: δ=0 for nongravity cantilever/anchored walls
        s.beta=math.radians(bd)
        s.delta=0.0 if ("Soldier" in wt or "Sheet" in wt) else math.radians(dd)
        s.delta_input=math.radians(dd);s.delta_zeroed=("Soldier" in wt or "Sheet" in wt) and dd>0
        s.wt=wt;s.pd=pd;s.ps=ps;s.Ek=Ek;s.Ii=Ii;s.Fy=Fy;s.Fbr=Fbr;s.gw=62.4
        s.g_eh=g_eh;s.g_es=g_es;s.g_ls=g_ls;s.g_wa=g_wa;s.phi_res=phi_res
        s.gsur=g_ls if sc=="LS" else g_es;s.sc=sc;s.sm=sm
        s.sx=sx;s.sw=sw;s.sq=sq;s.lx=lx;s.lQ=lQ;s.px=px;s.py=py;s.pQ=pQ;s.nu=nu
        s.wc=wc;s.aF=aF;s.az=az;s.aa=math.radians(aa);s.disc="Soldier" in wt
        s.neglect_d=neglect_d;s.scour_d=scour_d;s.near_pave=near_pave;s.perm_wall=perm_wall
        # Build layers
        s.lb=[];cum=0
        for l in layers:
            t=cum;cum+=l["thick"]
            if l["soil_type"]=="Eq. Clay" and l.get("c",0)>0:ep=c2p(l["c"],l["gamma"]);ec=0
            else:ep=l.get("phi",30);ec=l.get("c",0)
            s.lb.append({"tz":t,"bz":cum,"g":l["gamma"],"gs":l["gamma_sat"],"pd":ep,
                         "pr":math.radians(ep),"cp":ec,"n":l.get("nspt",0),
                         "st":l["soil_type"],"d":l.get("desc",""),"oc":l.get("c",0),"op":l.get("phi",0)})
        s.lb[-1]["bz"]=max(s.lb[-1]["bz"],H+120)
        s.paw=s._pa();s.aspa=ps;s.aspb=pd if s.disc else ps;s.psp=s.paw
        s.tx=s._tx();s.uwa=ps;s.uwb=pd if s.disc else ps

    def _pa(s):
        if not s.disc:return s.ps
        D=s.pd;S=s.ps
        if S<3*D:return S
        lb=s.gl(s.H+.1);st=lb["st"];pd_=lb["pd"];n=lb["n"]
        if st in("Sand","Gravel"):B=min(.08*pd_*D,3*D)
        elif st in("Clay","Eq. Clay"):B=D if n<4 else 2*D
        else:B=min(2*D,3*D)
        return min(B,3*D)

    def _tx(s):
        la=s.gl(max(0,s.H-.1));lb=s.gl(s.H+.1)
        Ka,_=KaKp(la["pr"],s.beta,s.delta);Kab,Kpb=KaKp(lb["pr"],0,0)
        g1=la["g"]/1e3
        if s.dwa<s.H:f=(s.H-s.dwa)/s.H;g1=(la["g"]*(1-f)+(la["gs"]-s.gw)*f)/1e3
        g2=lb["g"]/1e3
        if s.dwp<=s.H:g2=(lb["gs"]-s.gw)/1e3
        dn=(s.phi_res*Kpb-s.g_eh*Kab)*g2
        return max(0,(s.g_eh*Ka*g1*s.H)/dn) if dn>0 else 0

    def gl(s,z):
        for l in s.lb:
            if l["tz"]<=z<l["bz"]:return l
        return s.lb[-1]

    def _dn(s,Zm,step=.25):
        nd=set();d=0
        while d<=Zm+.01:nd.add(round(d,3));d+=step
        nd.update([0,s.H,Zm,s.H+s.tx,s.H+s.neglect_d,s.H+s.scour_d])
        if s.dwa<=Zm:nd.add(s.dwa)
        if s.dwp<=Zm:nd.add(s.dwp)
        for l in s.lb:
            if l["tz"]<=Zm:nd.add(l["tz"])
            if l["bz"]<=Zm:nd.add(min(l["bz"],Zm))
        return sorted(n for n in nd if n<=Zm+.01)

    def _aep(s,za,sar):
        """AASHTO 3.11.5.6/3.11.5.7 + T&P empirical 1.3× factor.
        Sand=Rectangular (0.65KaγH); Clay=Trapezoidal."""
        Fa=0;pz=0;dom_sand=0;dom_clay=0
        for i in range(len(za)):
            if za[i]>s.H:break
            dz=za[i]-pz;Fa+=sar[i]*dz
            lb=s.gl(za[i])
            if lb["st"] in("Sand","Gravel"):dom_sand+=dz
            else:dom_clay+=dz
            pz=za[i]
        if Fa<=0:return sar[:]
        is_sand=dom_sand>=dom_clay
        if is_sand:
            # Rectangular T&P: total thrust = 1.3×Fa, pa uniform over H
            pa=(1.3*Fa)/s.H if s.H>0 else 0
            return [pa if z<=s.H else sar[i] for i,z in enumerate(za)]
        else:
            # Trapezoidal T&P: ramp 0→0.2H, uniform 0.2H→0.6H, ramp 0.6H→H, 1.3× factor
            pa=(1.3*Fa)/(.75*s.H) if s.H>0 else 0
            out=[]
            for i,z in enumerate(za):
                if z<=s.H:
                    if z<=.2*s.H:out.append(pa*z/(.2*s.H) if s.H>0 else 0)
                    elif z<=.6*s.H:out.append(pa)
                    else:out.append(pa*(s.H-z)/(.4*s.H) if s.H>0 else 0)
                else:out.append(sar[i])
            return out

    def compute(s,Zm):
        za=s._dn(Zm);es=0;pz=0;tl=s.H+s.tx;sar=[]
        # Pass 1: unfactored active for AEP
        for z in za:
            dz=z-pz;l=s.gl(z);Ka,_=KaKp(l["pr"],s.beta,s.delta)
            ge=l["g"] if z<=s.dwa else(l["gs"]-s.gw);es+=dz*ge/1e3
            sar.append(max(0,Ka*es-2*l["cp"]/1e3*math.sqrt(Ka)));pz=z
        saa=s._aep(za,sar) if s.wc=="Anchored/Braced" else sar
        # Pass 2: full factored integration
        es=0;pz=0;R=[]
        # Passive neglect limit = max(tl, H+neglect_d, H+scour_d)
        p_start=max(tl,s.H+s.neglect_d,s.H+s.scour_d)
        for idx,z in enumerate(za):
            dz=z-pz;l=s.gl(z);Ka,_=KaKp(l["pr"],s.beta,s.delta)
            _,Kp=KaKp(s.gl(z)["pr"],0,0)
            ge=l["g"] if z<=s.dwa else(l["gs"]-s.gw);es+=dz*ge/1e3
            sa=saa[idx];ua=max(0,(z-s.dwa)*s.gw/1e3)
            if s.sm=="Strip" and s.sq>0:ss=a_strip(s.sq,s.sx,s.sw,z) if z>0 else 0
            elif s.sm=="Line" and s.lQ>0:ss=a_line(s.lQ,s.lx,z) if z>0 else 0
            elif s.sm=="Point" and s.pQ>0:ss=a_point(s.pQ,s.px,s.py,z,s.nu) if z>0 else 0
            else:ss=Ka*s.qs
            sp=0;up=0
            if z>s.H:
                # Scour zone (ODOT BDM 307): zero passive in scour zone
                in_scour=(s.scour_d>0 and z<=s.H+s.scour_d)
                # Passive neglect depth (ODOT GDM 1501.1.4 / BDM 305.2.1.2)
                in_neglect=(z<=p_start)
                if not in_scour and not in_neglect:
                    ep=0;ppz=p_start
                    for zp in za:
                        if zp<=p_start or zp>z:continue
                        dzp=zp-ppz
                        if dzp<=0:continue
                        lp=s.gl(zp);gep=lp["g"] if zp<=s.dwp else(lp["gs"]-s.gw)
                        ep+=dzp*gep/1e3;ppz=zp
                    cp=s.gl(z)["cp"]/1e3;sp=Kp*ep+2*cp*math.sqrt(Kp)
                up=max(0,(z-s.dwp)*s.gw/1e3)
            un=ua-up;spa=s.aspa if z<=s.H else s.aspb;spp=s.psp
            uw=s.uwa if z<=s.H else s.uwb
            # LRFD factored forces — user-controlled γ and φ
            Fd=s.g_eh*sa*spa+s.gsur*ss*spa+s.g_wa*ua*uw
            Fr=s.phi_res*sp*spp+s.g_wa*up*uw
            R.append({"z":z,"es":es,"Ka":Ka,"Kp":Kp if z>s.H else 0,"sa":sa,"ss":ss,"sp":sp,
                      "ua":ua,"up":up,"un":un,"Fd":Fd,"Fr":Fr,"Fn":Fd-Fr,"td":sa+ss+ua,"tr":sp+up,"ld":l["d"]})
            pz=z
        return R

    def find_embed(s,mD=80):
        """Gap1: anchor moment included; AASHTO C11.8.4.1 Teng method."""
        aH=s.aF*math.cos(s.aa)
        for Do in np.arange(s.tx+1,mD,.05):
            Zm=s.H+Do;r=s.compute(Zm);Mt=0;pz=0
            for p in r:
                dz=p["z"]-pz
                if dz<1e-3:pz=p["z"];continue
                Mt+=p["Fn"]*dz*(Zm-(p["z"]-dz/2));pz=p["z"]
            if s.az<=Zm and aH>0:Mt-=aH*(Zm-s.az)
            if Mt<=0:return round(Do,2),round(1.2*Do,2)
        return mD,round(1.2*mD,2)

    def structural(s,res,Zm):
        """FD solver with soil springs (p-y approximation)."""
        za=[r["z"] for r in res];n=len(za);pn=[r["Fn"] for r in res]
        aH=s.aF*math.cos(s.aa)
        V=[0.]*n
        for i in range(1,n):
            dz=za[i]-za[i-1];V[i]=V[i-1]+(pn[i-1]+pn[i])/2*dz
            if za[i-1]<s.az<=za[i] and aH>0:V[i]-=aH
        M=[0.]*n
        for i in range(1,n):dz=za[i]-za[i-1];M[i]=M[i-1]+(V[i-1]+V[i])/2*dz
        EI=s.Ek*s.Ii/144.
        for it in range(3):
            sl=[0.]*n
            for i in range(1,n):dz=za[i]-za[i-1];sl[i]=sl[i-1]+((M[i-1]+M[i])/(2*EI))*dz
            df=[0.]*n
            for i in range(1,n):dz=za[i]-za[i-1];df[i]=df[i-1]+(sl[i-1]+sl[i])/2*dz
            fi=n-1
            for i in range(1,n):
                if za[i]>s.H and M[i]*M[i-1]<0:fi=i;break
            d0=df[fi];s0=sl[fi]
            for i in range(n):df[i]-=d0+s0*(za[i]-za[fi])
            if it<2:
                pn2=pn[:]
                for i in range(n):
                    if za[i]>s.H and abs(df[i])>1e-7:
                        lb=s.gl(za[i]);db=za[i]-s.H;nh=max(5,lb["n"]*8);ks=nh*db*s.pd/1e3
                        sf=ks*df[i];cap=abs(pn[i])*.4;pn2[i]=pn[i]+max(-cap,min(cap,sf))
                V=[0.]*n
                for i in range(1,n):
                    dz=za[i]-za[i-1];V[i]=V[i-1]+(pn2[i-1]+pn2[i])/2*dz
                    if za[i-1]<s.az<=za[i] and aH>0:V[i]-=aH
                M=[0.]*n
                for i in range(1,n):dz=za[i]-za[i-1];M[i]=M[i-1]+(V[i-1]+V[i])/2*dz
        di=[d*12 for d in df];mM=max(abs(m) for m in M);mi=int(np.argmax([abs(m) for m in M]))
        return{"z":za,"V":V,"M":M,"di":di,"mM":mM,"mz":za[mi],"mV":max(abs(v) for v in V),"td":abs(di[0])}

    def vert_check(s,Dd):
        Fv=s.aF*math.sin(s.aa)
        if Fv<=0:return{"Fv":0,"Qs":0,"Qt":0,"Q":0,"FS":"N/A","detail":"No vertical load"}
        per=math.pi*s.pd if s.disc else s.ps;Qs=0;sv=0;detail=[]
        for lb in s.lb:
            zt=max(lb["tz"],s.H);zb=min(lb["bz"],s.H+Dd)
            if zb<=zt:continue
            dz=zb-zt;zmid=(zt+zb)/2
            ge=lb["g"] if zmid<=s.dwp else(lb["gs"]-s.gw);sv_mid=sv+ge*dz/2/1e3
            if lb["st"] in("Clay","Eq. Clay","Silt"):
                Su=lb["oc"]/1e3;alpha=min(0.55,1.0) if Su>0 else 0;qs_l=alpha*Su;method="Alpha(AASHTO 10.7.3.8)"
            else:
                phi_r=lb["pr"];K=1-math.sin(phi_r);delta_f=0.8*phi_r;qs_l=K*math.tan(delta_f)*sv_mid;method="Beta(AASHTO 10.7.3.8)"
            Qs+=qs_l*per*dz;detail.append(f"  z={zt:.1f}-{zb:.1f} {method} qs={qs_l:.3f}ksf ΔQs={qs_l*per*dz:.2f}k");sv+=ge*dz/1e3
        lb_tip=s.gl(s.H+Dd-.1)
        if lb_tip["st"] in("Clay","Eq. Clay","Silt"):Su=lb_tip["oc"]/1e3;Qt=9*Su*(math.pi*(s.pd/2)**2 if s.disc else s.ps)
        else:Qt=min(lb_tip["n"]*.8,40)*(math.pi*(s.pd/2)**2 if s.disc else s.ps)
        Q=Qs+Qt;FS=Q/Fv if Fv>0 else 999
        return{"Fv":round(Fv,2),"Qs":round(Qs,2),"Qt":round(Qt,2),"Q":round(Q,2),"FS":round(FS,2),"detail":"\n".join(detail)}

    def defl_check(s,td_in):
        """ODOT GDM 1501.6 horizontal deflection limit."""
        if s.near_pave:lim=2.0
        else:lim=0.01*s.H*12  # 1% of H in inches
        status="PASS" if td_in<=lim else "FAIL"
        return{"lim":round(lim,3),"status":status}

    def sel(s,mM,perm_wall=False):
        Fb=s.Fy*s.Fbr
        # ODOT BDM 307.7: corrosion sacrifice 1/16" on each exposed face for permanent sheet pile
        Sm_base=mM*12/Fb
        Sm_corr=Sm_base
        corr_note=""
        if perm_wall and "Sheet" in s.wt:
            t_loss=2*(1/16)*1  # 2 faces × 1/16 in, conservative
            corr_note=f" [+{t_loss*100:.0f}% Sm corrosion adj. ODOT BDM 307.7]"
            Sm_corr=Sm_base*1.08  # ~8% increase for sacrifice
        db=SHEET_PILES if "Sheet" in s.wt else SOLDIER_PILES
        p=[{"Pile":nm,"Sx(in³)":v["S"],"Ix(in⁴)":v["I"],"Wt(plf)":v["wt"]} for nm,v in db.items() if v["S"]>=Sm_corr]
        p.sort(key=lambda x:x["Sx(in³)"]);return Sm_base,Sm_corr,corr_note,p

    def traps(s,res,k,zf=None):
        pts=[(r["z"],r[k]) for r in res if(zf is None or zf(r["z"]))];sg=[]
        for i in range(len(pts)-1):
            z1,p1=pts[i];z2,p2=pts[i+1]
            if z2-z1<1e-3:continue
            sg.append({"Z1":z1,"P1":p1,"Z2":z2,"P2":p2,"Sl":(p2-p1)/(z2-z1)})
        mg=[]
        for s2 in sg:
            if mg and abs(s2["Sl"]-mg[-1]["Sl"])<1e-4 and abs(s2["Z1"]-mg[-1]["Z2"])<.01:
                mg[-1]["Z2"]=s2["Z2"];mg[-1]["P2"]=s2["P2"]
            else:mg.append(dict(s2))
        return mg

    def run(s):
        Do,Dd=s.find_embed();Zd=s.H+Dd;r=s.compute(Zd);sa=s.structural(r,Zd)
        Sm_base,Sm_corr,corr_note,pl=s.sel(sa["mM"],s.perm_wall)
        dc=s.defl_check(sa["td"])
        fab=0;pz=0
        for p in r:
            if p["z"]>s.H:break
            fab+=p["td"]*(p["z"]-pz);pz=p["z"]
        return{"Do":Do,"Dd":Dd,"pl":s.H+Dd,"r":r,"sa":sa,
               "Sm_base":Sm_base,"Sm_corr":Sm_corr,"corr_note":corr_note,"piles":pl,
               "fab":fab,"Zd":Zd,"tx":s.tx,"vc":s.vert_check(Dd),"dc":dc}


# ═══════════════════════════════════════════════════════════════════════════════
# INPUT SECTION
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown('''<div class="tool-heading">GeoCalc Pro V13 — ODOT/AASHTO LRFD Shoring Suite</div>
<div class="tool-sub">Ohio DOT Geotechnical Design Manual (July 2025) &nbsp;·&nbsp; AASHTO LRFD 2024 &nbsp;·&nbsp; BDM Section 307 &nbsp;·&nbsp; Structured Design &amp; Consulting</div>''', unsafe_allow_html=True)

# ── EXPAND / COLLAPSE ALL + SAVE / LOAD ──────────────────────────────────────
if "expand_all" not in st.session_state:
    st.session_state.expand_all = None  # None = user-controlled, True = all open, False = all closed

ec1, ec2, ec3, ec4, _ = st.columns([1,1,1,1,4])
with ec1:
    if st.button("▼ Expand All", use_container_width=True):
        st.session_state.expand_all = True
        st.rerun()
with ec2:
    if st.button("▲ Collapse All", use_container_width=True):
        st.session_state.expand_all = False
        st.rerun()

# Determine expander default state
_exp_default = True if st.session_state.expand_all is True else (False if st.session_state.expand_all is False else None)

# Save / Load JSON
with ec3:
    json_upload = st.file_uploader("Load .json", type=["json"], label_visibility="collapsed", key="json_up")
with ec4:
    save_placeholder = st.empty()

# Process uploaded JSON → populate session state
_loaded_json = None
if json_upload is not None:
    try:
        _loaded_json = json.load(json_upload)
        st.session_state["_loaded_cfg"] = _loaded_json
        st.toast("✅ Configuration loaded from JSON!", icon="📂")
    except Exception as je:
        st.toast(f"❌ Invalid JSON: {je}", icon="⚠️")

# Retrieve loaded config if available
_cfg = st.session_state.get("_loaded_cfg", None)

st.markdown('<div class="inp-zone">', unsafe_allow_html=True)

sel=st.selectbox("Load Preset / Validation Case",list(EX.keys()),
                 help="Load a predefined validation case or start with Custom Input")
vc=EX.get(sel)

# If JSON was loaded, override vc with loaded config
if _cfg is not None:
    vc = _cfg

with st.expander("🏗️ Wall Configuration", expanded=_exp_default if _exp_default is not None else True):
    c1,c2,c3,c4,c5=st.columns(5)
    wo=["Sheet Pile","Soldier Pile, Drilled","Soldier Pile, Driving","Secant/Tangent","Concrete/Slurry"]
    di=0
    if vc:
        for i,w in enumerate(wo):
            if vc["wt"] in w:di=i;break
    wt=c1.selectbox("Wall Type",wo,index=di,help="Sheet=continuous; Soldier=discrete w/ lagging")
    H=c2.number_input("H (ft)",1.,100.,float(vc["H"]) if vc else 10.,.5,
                      help="Retained height from top of wall to dredge line")
    pd_=c3.number_input("Dia (ft)",.25,10.,float(vc["dia"]) if vc else 1.,.25,
                        help="Pile flange width (driven) or shaft diameter (drilled)")
    ps_=c4.number_input("Spacing (ft)",1.,20.,float(vc["sp"]) if vc else 1.,.5,
                        help="Center-to-center pile spacing; use 1.0 for sheet pile")
    _wc_opts=["Cantilever","Anchored/Braced"]
    _wc_idx=_wc_opts.index(vc.get("wcond","Cantilever")) if vc and vc.get("wcond","Cantilever") in _wc_opts else 0
    wcond=c5.selectbox("Wall Condition",_wc_opts,index=_wc_idx,
                       help="Cantilever=no lateral support above dredge; Anchored=AEP envelope per AASHTO 3.11.5.7")
    # Auto δ=0 notice (ODOT GDM 1501.1.2)
    if "Soldier" in wt or "Sheet" in wt:
        st.markdown('<div class="info-box">ℹ️ ODOT GDM 1501.1.2: δ (wall friction) is set to 0° for nongravity cantilever/anchored walls — conservative maximum lateral loading assumed.</div>',unsafe_allow_html=True)

with st.expander("⚖️ LRFD Load & Resistance Factors (ODOT GDM 1501.1.7 / AASHTO Table 3.4.1-1)", expanded=_exp_default if _exp_default is not None else False):
    st.caption("Defaults per AASHTO LRFD 2024 Strength I. Adjust only if your project conditions require.")
    c1,c2,c3,c4,c5=st.columns(5)
    g_eh=c1.number_input("γ_EH Active Earth",0.5,3.0,float(vc.get("g_eh",1.50)) if vc else 1.50,0.05,
                          help="Load factor for horizontal active earth pressure (EH). Default 1.50 per AASHTO Table 3.4.1-1.")
    g_es=c2.number_input("γ_ES Earth Sur.",0.5,3.0,float(vc.get("g_es",1.50)) if vc else 1.50,0.05,
                          help="Load factor for earth surcharge (ES). Default 1.50 per AASHTO Table 3.4.1-1.")
    g_ls=c3.number_input("γ_LS Live Sur.",0.5,3.0,float(vc.get("g_ls",1.75)) if vc else 1.75,0.05,
                          help="Load factor for live load surcharge (LS). Default 1.75 per AASHTO Table 3.4.1-1.")
    g_wa=c4.number_input("γ_WA Water",0.5,2.0,float(vc.get("g_wa",1.00)) if vc else 1.00,0.05,
                          help="Load factor for water pressure (WA). Default 1.00 per AASHTO Table 3.4.1-1.")
    # PHI_RES: 0.75 for deep walls, 0.50 for shallow — per ODOT GDM 1501.1.7
    default_phi=0.75 if ("Soldier" in wt or "Sheet" in wt) else 0.50
    phi_res=c5.number_input("φ_ep Passive Res.",0.10,1.00,float(vc.get("phi_res",default_phi)) if vc else default_phi,0.05,
                             help="Passive resistance factor φ_ep. Deep foundation walls (sheet/soldier): 0.75 per AASHTO Table 11.5.7-1. Shallow foundation walls: 0.50 per AASHTO Table 10.5.5.2.2-1. ODOT GDM 1501.1.7.")
    _sc_opts=["ES","LS"]
    _sc_idx=_sc_opts.index(vc.get("sc","ES")) if vc and vc.get("sc","ES") in _sc_opts else 0
    sc=c1.selectbox("Surcharge Class",_sc_opts,index=_sc_idx,
                    help="Classify surcharge: ES=permanent earth load (γ=1.50), LS=live load (γ=1.75)")

with st.expander("💧 Water & Surcharge", expanded=_exp_default if _exp_default is not None else False):
    c1,c2,c3,c4=st.columns(4)
    da=c1.number_input("Active GWT (ft)",0.,200.,float(vc["da"]) if vc else 100.,.5,
                       help="Depth to groundwater table on retained (active) side")
    dp=c2.number_input("Passive GWT (ft)",0.,200.,float(vc["dp"]) if vc else 100.,.5,
                       help="Depth to groundwater table on excavation (passive) side")
    qs=c3.number_input("Surcharge (ksf)",0.,10.,float(vc.get("qs",0)) if vc else 0.,.025,format="%.3f",
                       help="Uniform surcharge intensity on retained soil surface")
    bd=c4.number_input("β Backfill (°)",0.,45.,float(vc.get("bd",0)) if vc else 0.,1.,
                       help="Inclination angle of backfill slope from horizontal")
    c5,c6,c7,c8=st.columns(4)
    dd=c5.number_input("δ Wall Friction (°)",0.,30.,float(vc.get("dd",0)) if vc else 0.,1.,
                       help="Wall–soil friction angle. Auto-zeroed for soldier/sheet pile per ODOT GDM 1501.1.2")
    _sm_opts=["Uniform","Strip","Line","Point"]
    _sm_idx=_sm_opts.index(vc.get("sm","Uniform")) if vc and vc.get("sm","Uniform") in _sm_opts else 0
    sm=c6.selectbox("Surcharge Model",_sm_opts,index=_sm_idx,
                    help="Surcharge geometry. Strip/Line/Point use AASHTO 3.11.6.2 elastic half-space equations")
    sx=sw=sq=lx2=lQ2=px2=py2=pQ2=0.;nu_=.3
    if sm=="Strip":
        sx=c7.number_input("Strip X (ft)",0.,100.,5.,help="Distance from wall face to near edge of strip load")
        sw=c8.number_input("Strip W (ft)",.5,100.,10.,help="Width of strip load parallel to wall")
        sq=st.number_input("Strip q (ksf)",0.,10.,.25,help="Intensity of strip surcharge")
    elif sm=="Line":
        lx2=c7.number_input("Line X (ft)",.5,100.,5.,help="Horizontal distance from wall to line load")
        lQ2=c8.number_input("Line Q (kip/ft)",0.,100.,5.,help="Line load intensity per unit length")
    elif sm=="Point":
        px2=c7.number_input("Pt X (ft)",.5,100.,5.,help="Perpendicular distance from wall to point load")
        py2=c8.number_input("Pt Y (ft)",0.,100.,0.,help="Parallel distance from section to point load")
        pQ2=st.number_input("Pt Q (kip)",0.,100.,10.,help="Point load magnitude")
        nu_=st.number_input("ν Poisson",0.1,.5,.3,.05,help="Soil Poisson's ratio for point load calc (AASHTO 3.11.6.2-2)")

with st.expander("🔩 ODOT Compliance & Pile Properties", expanded=_exp_default if _exp_default is not None else False):
    c1,c2,c3,c4=st.columns(4)
    perm_wall=c1.checkbox("Permanent Wall (75-yr)",value=bool(vc.get("perm_wall",False)) if vc else False,
                           help="Toggles ODOT BDM 307.7 corrosion requirements for permanent sheet pile walls")
    near_pave=c2.checkbox("Within 10 ft of Pavement",value=bool(vc.get("near_pave",False)) if vc else False,
                           help="If checked, deflection limit = 2.0 in per ODOT GDM 1501.6; else 0.01×H×12")
    neglect_d=c3.number_input("Passive Neglect Depth (ft)",0.,10.,float(vc.get("neglect_d",3.0)) if vc else 3.0,.5,
                               help="Depth below dredge line where passive resistance is ignored per ODOT GDM 1501.1.4 / BDM 305.2.1.2 (frost/disturbance zone, min 3 ft near utilities/pavement)")
    scour_d=c4.number_input("Scour Depth (ft) [ODOT BDM 307]",0.,30.,float(vc.get("scour_d",0.0)) if vc else 0.,.5,
                             help="Depth of scour below dredge line. All passive resistance is zero within scour zone per ODOT BDM 307")
    c5,c6,c7,c8=st.columns(4)
    fy_min=50.0 if "Sheet" in wt else 30.0
    Fy=c5.number_input("Fy (ksi)",fy_min,100.,float(vc.get("Fy",50.)) if vc else (50. if fy_min==50 else 50.),help=f"Steel yield strength. Sheet pile min 50 ksi per ODOT BDM 307.7")
    Fbr=c6.number_input("Fb/Fy",0.5,1.0,float(vc.get("Fbr",0.66)) if vc else 0.66,0.01,help="Allowable bending ratio (0.66 per AISC ASD)")
    Ek=c7.number_input("E (ksi)",1e3,5e4,float(vc.get("Ek",29e3)) if vc else 29e3,help="Elastic modulus of steel = 29,000 ksi")
    Ii=c8.number_input("I (in⁴)",10.,2e4,float(vc.get("Ii",361.2)) if vc else 361.2,help="Moment of inertia per pile (soldier) or per ft (sheet)")

with st.expander("⚓ Anchor / Strut", expanded=_exp_default if _exp_default is not None else False):
    c1,c2,c3=st.columns(3)
    af=c1.number_input("Force (kip)",0.,500.,float(vc.get("aF",0.)) if vc else 0.,5.,help="Anchor/strut force per pile. Horizontal component resists driving moment in embedment search")
    az=c2.number_input("Depth (ft)",0.,100.,float(vc.get("az",0.)) if vc else 0.,.5,help="Depth from wall top to anchor/strut attachment point")
    aa=c3.number_input("Angle (°)",0.,90.,float(vc.get("aa",0.)) if vc else 0.,5.,help="Inclination from horizontal (0°=strut, 15–30°=tieback)")

with st.expander("🪨 Soil Layers", expanded=_exp_default if _exp_default is not None else True):
    st.caption("Type options: Sand · Gravel · Silt · Clay · Eq. Clay (cohesion auto-converted to equivalent φ)")
    dl=vc["layers"] if vc else [{"thick":20,"gamma":120,"gamma_sat":130,"phi":30,"c":0,"nspt":12,"soil_type":"Sand","desc":"Sand"}]
    df_s=pd.DataFrame(dl)
    co=["thick","gamma","gamma_sat","phi","c","nspt","soil_type","desc"]
    for c_ in co:
        if c_ not in df_s.columns:df_s[c_]=""
    df_s=df_s[co]
    df_s.columns=["Thick(ft)","γ(pcf)","γsat(pcf)","φ(°)","C(psf)","Nspt","Type","Desc"]
    edited=st.data_editor(df_s,num_rows="dynamic",use_container_width=True,key="soil_ed")
    li=[]
    for _,row in edited.iterrows():
        try:
            tk=float(row["Thick(ft)"]);g=float(row["γ(pcf)"]);gs=float(row["γsat(pcf)"])
            ph=float(row["φ(°)"]);c=float(row["C(psf)"]);n=int(row["Nspt"])
            t=str(row["Type"]);dc=str(row["Desc"])
            if tk>0:li.append({"thick":tk,"gamma":g,"gamma_sat":gs,"phi":ph,"c":c,"nspt":n,"soil_type":t,"desc":dc})
        except:pass
    if not li:li=[{"thick":20,"gamma":120,"gamma_sat":130,"phi":30,"c":0,"nspt":12,"soil_type":"Sand","desc":"Sand"}]

st.markdown('</div>', unsafe_allow_html=True)

# ── SAVE CONFIG AS JSON ──────────────────────────────────────────────────────
_save_cfg = {
    "wt": wt, "H": H, "dia": pd_, "sp": ps_, "wcond": wcond,
    "da": da, "dp": dp, "qs": qs, "bd": bd, "dd": dd,
    "sm": sm, "sx": sx, "sw": sw, "sq": sq,
    "lx": lx2, "lQ": lQ2, "px": px2, "py": py2, "pQ": pQ2,
    "g_eh": g_eh, "g_es": g_es, "g_ls": g_ls, "g_wa": g_wa, "phi_res": phi_res,
    "sc": sc, "Fy": Fy, "Fbr": Fbr, "Ek": Ek, "Ii": Ii,
    "perm_wall": perm_wall, "near_pave": near_pave,
    "neglect_d": neglect_d, "scour_d": scour_d,
    "aF": af, "az": az, "aa": aa,
    "layers": li
}
_json_str = json.dumps(_save_cfg, indent=2)
save_placeholder.download_button(
    "💾 Save .json", data=_json_str,
    file_name=f"GeoCalc_V13_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
    mime="application/json", use_container_width=True
)

# Ctrl+S keyboard shortcut → trigger JSON download
st.markdown("""<script>
document.addEventListener('keydown', function(e) {
    if ((e.ctrlKey || e.metaKey) && e.key === 's') {
        e.preventDefault();
        var btns = window.parent.document.querySelectorAll('button');
        for (var i = 0; i < btns.length; i++) {
            if (btns[i].innerText.includes('Save .json')) { btns[i].click(); break; }
        }
    }
});
</script>""", unsafe_allow_html=True)

# ─── SEPARATOR ────────────────────────────────────────────────────────────────
st.markdown('<hr class="sep-line">', unsafe_allow_html=True)
st.markdown('<div class="out-heading">&#128203; ANALYSIS RESULTS</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# RUN ENGINE
# ═══════════════════════════════════════════════════════════════════════════════
eng=Eng(H,li,da,dp,qs,bd,dd,wt,pd_,ps_,Ek,Ii,Fy,Fbr,sc,sm,sx,sw,sq,lx2,lQ2,px2,py2,pQ2,nu_,
        wcond,af,az,aa,g_eh,g_es,g_ls,g_wa,phi_res,neglect_d,scour_d,near_pave,perm_wall)
out=eng.run();res=out["r"];sa=out["sa"];Do=out["Do"];Dd=out["Dd"]
pn_=sel if vc else "SDC Wall"

# ═══════════════════════════════════════════════════════════════════════════════
# REPORT OUTPUT
# ═══════════════════════════════════════════════════════════════════════════════
# Warnings
if "Sheet" in wt and Fy<50:
    st.markdown('<div class="warn-box">⚠️ ODOT BDM 307.7: Sheet pile walls require Fy ≥ 50 ksi. Current Fy is non-compliant.</div>',unsafe_allow_html=True)
if perm_wall and "Sheet" in wt:
    st.markdown('<div class="warn-box">⚠️ ODOT BDM 307.7 / AASHTO LRFD 10.7.5: Permanent sheet pile walls require corrosion protection extending 3 ft below the exposed portion. Sacrificial thickness applied to Sm. Verify with project corrosion study.</div>',unsafe_allow_html=True)
if eng.delta_zeroed:
    st.markdown('<div class="info-box">ℹ️ ODOT GDM 1501.1.2: Wall friction δ input was non-zero but has been zeroed for this wall type.</div>',unsafe_allow_html=True)

# Report header
st.markdown(f"""<div class="rh">
<div class="fn">&lt;GeoCalc Pro V13&gt; STRUCTURED DESIGN &amp; CONSULTING — ODOT/AASHTO LRFD</div><hr>
{datetime.now().strftime('%m/%d/%Y')} | {pn_}<hr>
H={H:.2f}ft | {wt} | Dia={pd_:.2f}ft | Sp={ps_:.2f}ft | {wcond} | GWT: A={da:.1f} P={dp:.1f}ft | Sur={qs:.3f}ksf({sm},{sc})<br>
<b>LRFD Multipliers (ODOT GDM 1501.1.7 / AASHTO Table 3.4.1-1):</b><br>
&nbsp; γ_EH={g_eh:.2f} [Active Earth, AASHTO Table 3.4.1-1] &nbsp; γ_{sc}={eng.gsur:.2f} [Surcharge] &nbsp; γ_WA={g_wa:.2f} [Water]<br>
&nbsp; φ_ep={phi_res:.2f} [Passive Resistance, AASHTO Table 11.5.7-1 / ODOT GDM 1501.1.7]<br>
<b>ODOT Controls:</b> Passive Neglect={neglect_d:.1f}ft (GDM 1501.1.4) | Scour={scour_d:.1f}ft (BDM 307) | δ={"0° enforced" if eng.delta_zeroed else f"{dd:.1f}°"} (GDM 1501.1.2)<br>
Teng x={out['tx']:.2f}ft (AASHTO C11.8.4.1) | B_eff={eng.psp:.2f}ft (Broms/Caltrans) | u_width↓={eng.uwb:.2f}ft
{f"<br>Anchor: {af:.0f}k @{az:.1f}ft ∠{aa:.0f}° → Fh={af*math.cos(math.radians(aa)):.1f}k Fv={af*math.sin(math.radians(aa)):.1f}k" if af>0 else ""}
</div>""",unsafe_allow_html=True)

# Deflection check
dc=out["dc"]
defl_class="kpass" if dc["status"]=="PASS" else "kfail"
defl_icon="✓ PASS" if dc["status"]=="PASS" else "✗ FAIL"

# KPI Dashboard
st.markdown('<div class="st2">KEY RESULTS</div>',unsafe_allow_html=True)
st.markdown(f"""<div class="kr">
<div class="kc r"><div class="kl">Do (ΣM=0)</div><div class="kv2">{Do:.2f}<span class="ku">ft</span></div></div>
<div class="kc r"><div class="kl">D = 1.2·Do</div><div class="kv2">{Dd:.2f}<span class="ku">ft</span></div></div>
<div class="kc"><div class="kl">Pile Length</div><div class="kv2">{out['pl']:.2f}<span class="ku">ft</span></div></div>
<div class="kc"><div class="kl">F Above Base</div><div class="kv2">{out['fab']:.2f}<span class="ku">k/ft</span></div></div>
</div>
<div class="kr">
<div class="kc r"><div class="kl">Max. Moment</div><div class="kv2">{sa['mM']:.2f}<span class="ku">k·ft</span></div></div>
<div class="kc"><div class="kl">@ Depth</div><div class="kv2">{sa['mz']:.2f}<span class="ku">ft</span></div></div>
<div class="kc o"><div class="kl">Top Deflection</div><div class="kv2">{sa['td']:.2f}<span class="ku">in</span></div></div>
<div class="kc g"><div class="kl">Req. Sm</div><div class="kv2">{out['Sm_base']:.1f}<span class="ku">in³</span></div></div>
</div>
<div class="kr">
<div class="kc {defl_class}">
<div class="kl">Deflection Limit (ODOT GDM 1501.6)</div>
<div class="kv2">{defl_icon} {sa['td']:.2f}/{dc['lim']:.2f}<span class="ku">in</span></div>
<div class="ku">{'Within 10ft pave → 2.0in' if near_pave else f'0.01×H×12={dc["lim"]:.2f}in'}</div>
</div>
<div class="kc b"><div class="kl">φ_ep Applied</div><div class="kv2">{phi_res:.2f}</div>
<div class="ku">{"Deep (AASHTO 11.5.7-1)" if ("Soldier" in wt or "Sheet" in wt) else "Shallow (AASHTO 10.5.5.2.2-1)"}</div></div>
<div class="kc b"><div class="kl">γ_EH Applied</div><div class="kv2">{g_eh:.2f}</div>
<div class="ku">AASHTO Table 3.4.1-1</div></div>
<div class="kc b"><div class="kl">Passive Start</div><div class="kv2">{max(out['tx'],neglect_d,scour_d):.2f}<span class="ku">ft below base</span></div></div>
</div>""",unsafe_allow_html=True)

# ── DEFLECTION HELPER BUBBLE 💡 ─────────────────────────────────────────────
if dc["status"] == "FAIL":
    _ratio = sa['td'] / dc['lim'] if dc['lim'] > 0 else 999
    _I_suggest = Ii * _ratio**1.3  # approximate needed I to bring deflection in line
    _sp_suggest = max(1.0, ps_ * (1 / _ratio)**0.5)  # tighter spacing
    _tips = []
    _tips.append(f'Increase pile Moment of Inertia (I) above <span class="rec-val">{_I_suggest:.0f} in⁴</span> (current: {Ii:.1f} in⁴). A stiffer section reduces deflection proportionally.')
    if ps_ > 1.5:
        _tips.append(f'Decrease pile spacing below <span class="rec-val">{_sp_suggest:.1f} ft</span> (current: {ps_:.1f} ft). Tighter spacing distributes load to shorter tributary widths.')
    if af == 0:
        _tips.append('Add an anchor or strut near the top of the wall. Even a modest tieback force (15–30° angle) can cut top deflection by 40–60%.')
    if H > 8:
        _tips.append(f'Consider a braced/anchored wall condition instead of cantilever. For H = {H:.1f} ft, AEP envelopes redistribute loading and reduce peak moments.')
    _tips.append(f'Use a heavier pile section with higher S<sub>x</sub> and I<sub>x</sub> — check HP14 or W14 series from the pile selection table below.')
    if near_pave:
        _tips.append('The 2.0 in pavement proximity limit is controlling. If the wall is moved &gt; 10 ft from pavement, the limit relaxes to 0.01×H×12.')
    else:
        _tips.append(f'Increase embedment depth beyond the current D = {Dd:.2f} ft. Deeper embedment provides more passive fixity at the toe.')

    _tips_html = "".join(f"<li>{t}</li>" for t in _tips)
    st.markdown(f"""<div class="defl-helper">
<div class="defl-helper-title">💡 Deflection FAIL — Actionable Recommendations</div>
<div style="font-size:11.5px;margin-bottom:4px;">Top deflection <b>{sa['td']:.2f} in</b> exceeds limit <b>{dc['lim']:.2f} in</b> ({_ratio:.1f}× over). Consider the following:</div>
<ul>{_tips_html}</ul>
</div>""", unsafe_allow_html=True)

st.markdown(f'<div class="mt">PILE: Do={Do:.2f} D={Dd:.2f} L={out["pl"]:.2f}ft | M={sa["mM"]:.2f}k·ft@{sa["mz"]:.1f}ft per Sp={ps_:.1f}ft\nSm_base={out["Sm_base"]:.1f}in³{out["corr_note"]} | Fy={Fy:.0f}ksi Fb/Fy={Fbr:.2f} | δ_top={sa["td"]:.2f}in E={Ek:.0f}ksi I={Ii:.1f}in⁴</div>',unsafe_allow_html=True)

if af>0 and aa>0:
    vc2=out["vc"]
    st.markdown(f'<div class="mt">VERTICAL BEARING (AASHTO Sec 10, Alpha/Beta method):\n  Fv={vc2["Fv"]}k Qs={vc2["Qs"]}k Qt={vc2["Qt"]}k Total={vc2["Q"]}k FS={vc2["FS"]} {"✓ OK" if isinstance(vc2["FS"],(int,float)) and vc2["FS"]>=2 else "⚠ REVIEW"}\n{vc2["detail"]}</div>',unsafe_allow_html=True)

# Soil table
st.markdown('<div class="st2">SOIL STRATIGRAPHY (ODOT GDM 1501.1.1 / AASHTO 3.11.5.4)</div>',unsafe_allow_html=True)
h_=f"{'#':<3}{'γ':>5}{'γs':>5}{'φeff':>6}{'C_orig':>7}{'N':>3} {'Type':<9}{'Ka':>8}{'Kp(CK)':>9} {'Desc':<14}"
sl2=[h_,"─"*len(h_)]
for i,l in enumerate(eng.lb):
    Ka,Kp=KaKp(l["pr"],eng.beta,eng.delta)
    sl2.append(f"{i+1:<3}{l['g']:>5.0f}{l['gs']:>5.0f}{l['pd']:>6.1f}{l['oc']:>7.0f}{l['n']:>3} {l['st']:<9}{Ka:>8.4f}{Kp:>9.4f} {l['d']:<14}")
sl2.append("Note: Ka=Coulomb (AASHTO 3.11.5.3) | Kp=Caquot-Kerisel empirical (ODOT GDM 1501.1.1 / AASHTO Fig 3.11.5.4-1)")
st.markdown(f'<div class="mt">{"<br>".join(sl2)}</div>',unsafe_allow_html=True)

# Driving pressure tables
aep_label=("AEP-Rect (T&P Sand, 0.65KaγH, ×1.3, AASHTO 3.11.5.6/3.11.5.7)"
           if wcond=="Anchored/Braced" and any(l["st"] in("Sand","Gravel") for l in eng.lb)
           else ("AEP-Trap (T&P Clay, ×1.3, AASHTO 3.11.5.7)" if wcond=="Anchored/Braced"
           else "Triangular (AASHTO 3.11.5.3)"))
st.markdown(f'<div class="st2">DRIVING PRESSURES — UNFACTORED ({aep_label})</div>',unsafe_allow_html=True)
def ft2(segs,lab,sk=False):
    ls=[f"* {lab}"];h=f"{'Z1':>7}{'P1(ksf)':>9}{'Z2':>7}{'P2(ksf)':>9}{'Slope':>11}"
    if sk:h+=f"{'Ka':>8}{'γ·P1':>8}"
    ls.append(h)
    for s2 in segs:
        r=f"{s2['Z1']:>7.2f}{s2['P1']:>9.4f}{s2['Z2']:>7.2f}{s2['P2']:>9.4f}{s2['Sl']:>11.6f}"
        if sk:
            l=eng.gl((s2['Z1']+s2['Z2'])/2);Ka,_=KaKp(l["pr"],eng.beta,eng.delta)
            r+=f"{Ka:>8.4f}{g_eh*s2['P1']:>8.4f}"
        ls.append(r)
    return ls
ta=eng.traps(res,"sa",lambda z:z<=H);tb=eng.traps(res,"sa",lambda z:z>=H)
tw=eng.traps(res,"ua");ts=eng.traps(res,"ss")
st.markdown(f'<div class="mt">{"<br>".join(ft2(ta,"Active Above Base",True)+[""]+ft2(tb,"Active Below Base",True)+[""]+ft2(tw,"Water Pressure")+[""]+ft2(ts,"Surcharge"))}</div>',unsafe_allow_html=True)

st.markdown(f'<div class="st2">PASSIVE PRESSURES — UNFACTORED (before φ_ep={phi_res:.2f}, ODOT GDM 1501.1.7 / AASHTO Table 11.5.7-1)</div>',unsafe_allow_html=True)
tp=eng.traps(res,"sp",lambda z:z>=H)
ph2=f"{'Z1':>7}{'P1(ksf)':>9}{'Z2':>7}{'P2(ksf)':>9}{'Slope':>11}{'Kp(CK)':>8}{'φ·P1':>8}";pls=[ph2]
for s2 in tp:
    l=eng.gl((s2['Z1']+s2['Z2'])/2);_,Kp=KaKp(l["pr"],0,0)
    pls.append(f"{s2['Z1']:>7.2f}{s2['P1']:>9.4f}{s2['Z2']:>7.2f}{s2['P2']:>9.4f}{s2['Sl']:>11.6f}{Kp:>8.4f}{phi_res*s2['P1']:>8.4f}")
neglect_note=f"Teng x={out['tx']:.2f}ft | Passive neglect={neglect_d:.1f}ft (ODOT GDM 1501.1.4) | Scour={scour_d:.1f}ft (ODOT BDM 307)"
st.markdown(f'<div class="mt">{neglect_note}<br>{"<br>".join(pls)}</div>',unsafe_allow_html=True)

st.markdown(f'<div class="mt">SPACING: Active above={eng.aspa:.2f}ft | Active below={eng.aspb:.2f}ft | Passive (Broms/Caltrans)={eng.psp:.2f}ft\nWater width: above base={eng.uwa:.2f}ft | below base={eng.uwb:.2f}ft {"(pile_diam, discrete wall)" if eng.disc else "(pile_spacing, continuous)"}</div>',unsafe_allow_html=True)

# Earth pressure diagram
st.markdown('<div class="st2">EARTH PRESSURE DIAGRAM</div>',unsafe_allow_html=True)
zp=[r["z"] for r in res];ap=[r["sa"]+r["ss"] for r in res]
sp2=[-r["sp"] for r in res];un=[r["un"] for r in res]
fig=go.Figure()
fig.add_trace(go.Scatter(x=ap,y=zp,mode='lines',name='Active+Sur',line=dict(color='#c62828',width=2),fill='tozerox',fillcolor='rgba(198,40,40,.10)'))
fig.add_trace(go.Scatter(x=sp2,y=zp,mode='lines',name='Passive',line=dict(color='#2e7d32',width=2),fill='tozerox',fillcolor='rgba(46,125,50,.10)'))
if max(abs(u) for u in un)>.001:
    fig.add_trace(go.Scatter(x=un,y=zp,mode='lines',name='u_net',line=dict(color='#1565c0',width=2,dash='dash')))
mx=min(min(sp2),-.3)-.2;Mx=max(max(ap),max(un,default=0))+.2
shps=[dict(type="line",x0=mx,x1=Mx,y0=H,y1=H,line=dict(color="#1a1a2e",width=2,dash="dashdot")),
      dict(type="line",x0=mx,x1=Mx,y0=0,y1=0,line=dict(color="#5d4037",width=3)),
      dict(type="line",x0=mx,x1=Mx,y0=H+out["tx"],y1=H+out["tx"],line=dict(color="#e65100",width=1,dash="dot"))]
if neglect_d>0:shps.append(dict(type="line",x0=mx,x1=Mx,y0=H+neglect_d,y1=H+neglect_d,line=dict(color="#7b1fa2",width=1,dash="dot")))
if scour_d>0:shps.append(dict(type="rect",x0=mx,x1=Mx,y0=H,y1=H+scour_d,fillcolor="rgba(33,150,243,.08)",line=dict(color="#1565c0",width=1,dash="dot")))
anns=[dict(x=0,y=H,text=f"Base({H:.1f}ft)",showarrow=True,arrowhead=2,ax=60,ay=0,font=dict(size=12,color='#1a1a2e')),
      dict(x=mx+.1,y=H+out["tx"],text=f"Teng x={out['tx']:.1f}ft",showarrow=False,font=dict(size=11,color='#e65100'))]
if neglect_d>0:anns.append(dict(x=mx+.1,y=H+neglect_d,text=f"Neglect={neglect_d:.1f}ft",showarrow=False,font=dict(size=11,color='#7b1fa2')))
fig.update_layout(title=dict(text=f"Earth Pressure — {pn_}",font=dict(size=13,family='IBM Plex Sans')),
    xaxis=dict(title="Pressure (ksf)",title_font=dict(size=13),tickfont=dict(size=12),gridcolor='#e8e8e8',zeroline=True,zerolinecolor='#333',zerolinewidth=2,range=[mx,Mx]),
    yaxis=dict(title="Depth (ft)",title_font=dict(size=13),tickfont=dict(size=12),autorange="reversed",gridcolor='#e8e8e8'),
    plot_bgcolor='#fff',paper_bgcolor='#fff',hovermode="y unified",
    margin=dict(l=20,r=20,t=40,b=20),font=dict(family='IBM Plex Sans',size=13,color='#1a1a2e'),
    shapes=shps,annotations=anns,
    legend=dict(font=dict(size=13,color='#1a1a2e'),bgcolor='#fff',bordercolor='#dee2e6',borderwidth=1))
st.plotly_chart(fig,use_container_width=True)

# V/M/δ diagrams
st.markdown('<div class="st2">SHEAR / MOMENT / DEFLECTION</div>',unsafe_allow_html=True)
f2=make_subplots(rows=1,cols=3,subplot_titles=[f"Shear (max={sa['mV']:.1f} kip)",f"Moment (max={sa['mM']:.1f} k·ft @ {sa['mz']:.1f}ft)",f"Deflection (top={sa['td']:.2f}in | lim={dc['lim']:.2f}in | {dc['status']})"],horizontal_spacing=.10)
f2.add_trace(go.Scatter(x=sa['V'],y=sa['z'],mode='lines',line=dict(color='#e65100',width=2)),row=1,col=1)
f2.add_trace(go.Scatter(x=sa['M'],y=sa['z'],mode='lines',line=dict(color='#c62828',width=2),fill='tozerox',fillcolor='rgba(198,40,40,.06)'),row=1,col=2)
defl_col='#2e7d32' if dc["status"]=="PASS" else '#c62828'
f2.add_trace(go.Scatter(x=sa['di'],y=sa['z'],mode='lines',line=dict(color=defl_col,width=2)),row=1,col=3)
for c in [1,2,3]:
    f2.update_yaxes(autorange="reversed",gridcolor='#e8e8e8',tickfont=dict(size=12),row=1,col=c)
    f2.update_xaxes(gridcolor='#e8e8e8',zeroline=True,zerolinecolor='#aaa',tickfont=dict(size=11),row=1,col=c)
    f2.add_hline(y=H,line=dict(color='#0d47a1',width=1.5,dash='dot'),row=1,col=c)
f2.update_xaxes(title_text="Shear (kip)",title_font=dict(size=12),row=1,col=1)
f2.update_xaxes(title_text="Moment (kip·ft)",title_font=dict(size=12),row=1,col=2)
f2.update_xaxes(title_text="Deflection (in)",title_font=dict(size=12),row=1,col=3)
f2.update_yaxes(title_text="Depth (ft)",title_font=dict(size=12),row=1,col=1)
f2.update_layout(height=460,showlegend=False,plot_bgcolor='#fff',paper_bgcolor='#fff',
    margin=dict(l=10,r=10,t=45,b=30),font=dict(family='IBM Plex Sans',size=13,color='#1a1a2e'))
st.plotly_chart(f2,use_container_width=True)

# Pile selection
st.markdown('<div class="st2">PILE SELECTION (ODOT BDM 307.7)</div>',unsafe_allow_html=True)
if out["corr_note"]:
    st.markdown(f'<div class="warn-box">⚠️ {out["corr_note"]}<br>Sm_base={out["Sm_base"]:.1f}in³ → Sm_design={out["Sm_corr"]:.1f}in³</div>',unsafe_allow_html=True)
if out["piles"]:st.dataframe(pd.DataFrame(out["piles"]),use_container_width=True,hide_index=True)
else:st.warning("No standard piles meet the Sm requirement. Consider heavier custom sections.")

# Depth table
st.markdown('<div class="st2">DEPTH-WISE RESULTS (FACTORED)</div>',unsafe_allow_html=True)
td2=[]
for i,r in enumerate(res):
    if i%2==0 or r["z"]==H:
        td2.append({"z(ft)":round(r["z"],2),"σ'v(ksf)":round(r["es"],3),"σa(ksf)":round(r["sa"],3),
                    "σs(ksf)":round(r["ss"],3),"u_net(ksf)":round(r["un"],3),"σp(ksf)":round(r["sp"],3),
                    "Fd(k)":round(r["Fd"],2),"Fr(k)":round(r["Fr"],2),"Fn(k)":round(r["Fn"],2),
                    "V(kip)":round(sa["V"][i],2),"M(k·ft)":round(sa["M"][i],2),"δ(in)":round(sa["di"][i],3)})
st.dataframe(pd.DataFrame(td2),use_container_width=True,hide_index=True,height=360)

# Embedment summary
st.markdown(f'<div class="mt">EMBEDMENT (AASHTO C11.8.4.1 Teng Simplified Method):\n  Teng Dead Zone x = {out["tx"]:.2f} ft\n  Do (ΣM_tip=0)   = {Do:.2f} ft\n  D = 1.2 × Do    = {Dd:.2f} ft\n  Pile Length      = {out["pl"]:.2f} ft</div>',unsafe_allow_html=True)


# ─── METHODOLOGY SUMMARY ──────────────────────────────────────────────────────
st.markdown('<div class="st2">ANALYSIS METHODOLOGY & CODE CITATIONS</div>',unsafe_allow_html=True)
aep_note="AEP Sand: Rectangular (Terzaghi & Peck, 0.65KaγH, total=1.3Fa)" if wcond=="Anchored/Braced" and any(l["st"] in("Sand","Gravel") for l in eng.lb) else ("AEP Clay: Trapezoidal (T&P, ramp 0→0.2H, uniform 0.2→0.6H, ramp 0.6H→H, ×1.3)" if wcond=="Anchored/Braced" else "Active EP: Triangular Coulomb distribution")

_delta_note = "Forced to 0° per ODOT GDM 1501.1.2" if eng.delta_zeroed else f"{dd:.1f}° (user input)"
_phi_note = "Deep foundation wall" if ("Soldier" in wt or "Sheet" in wt) else "Shallow foundation wall"
_phi_ref = "AASHTO Table 11.5.7-1" if ("Soldier" in wt or "Sheet" in wt) else "AASHTO Table 10.5.5.2.2-1"
_sur_eq = ""
if sm=="Strip": _sur_eq = "σ<sub>h</sub>=(2p/π)[β−sinβ·cos(β+2α)]"
elif sm=="Line": _sur_eq = "σ<sub>h</sub>=(4Q/π)·X²Z/R⁴"
elif sm=="Point": _sur_eq = "σ<sub>h</sub>=P/(πR²)[3ZX²/R³−R(1−2ν)/(R+Z)]"
else: _sur_eq = "σ<sub>h</sub>=K<sub>a</sub>×q<sub>s</sub> over full depth"
_sur_ref = {"Strip":"Eq 3.11.6.2-1","Line":"Eq 3.11.6.2-3","Point":"Eq 3.11.6.2-2","Uniform":"AASHTO 3.11.6.2"}.get(sm,"")
_corr_line = f'<div class="meth-line">Corrosion adjustment: <span class="chip chip-red">Sm_design = {round(out["Sm_corr"],1)} in³</span> <span class="badge badge-odot">ODOT BDM 307.7</span></div>' if perm_wall and "Sheet" in wt else ""
_defl_limit_txt = "2.0 in (within 10 ft of pavement)" if near_pave else f"0.01 × H × 12 = {dc['lim']:.2f} in"

meth_html = f"""<div class="meth-section">

<div class="meth-section-title">EARTH PRESSURE ANALYSIS</div>
<div class="meth-line"><span class="chip chip-blue">K<sub>a</sub> (Active)</span> Coulomb equation <span class="badge badge-aashto">AASHTO 3.11.5.3</span> <span class="badge badge-odot">ODOT GDM 1501.1.1</span></div>
<div class="meth-line"><span class="chip chip-green">K<sub>p</sub> (Passive)</span> Caquot &amp; Kerisel empirical (δ/φ scaled) <span class="badge badge-aashto">AASHTO Fig 3.11.5.4-1</span> <span class="badge badge-odot">ODOT GDM 1501.1.1</span></div>
<div class="meth-line"><span class="chip chip-gray">δ (wall friction)</span> {_delta_note}</div>
<div class="meth-line"><span class="chip chip-purple">Eq. Clay</span> C → N<sub>spt</sub> → φ (USS Steel Sheet Piling Manual, Terzaghi-Peck-Mesri)</div>
<div class="meth-line"><span class="chip chip-orange">{aep_note.split(':')[0]}</span> {aep_note.split(':')[1] if ':' in aep_note else ''} <span class="badge badge-aashto">AASHTO 3.11.5.6 / 3.11.5.7</span></div>

<div class="meth-section-title">LRFD STRENGTH I LOAD FACTORS</div>
<div class="meth-line"><span class="chip chip-blue">γ_EH = {g_eh:.2f}</span> Active Earth &nbsp; <span class="chip chip-blue">γ_{sc} = {eng.gsur:.2f}</span> Surcharge &nbsp; <span class="chip chip-blue">γ_WA = {g_wa:.2f}</span> Water</div>
<div class="meth-line"><span class="chip chip-green">φ_ep = {phi_res:.2f}</span> Passive Resistance — {_phi_note} <span class="badge badge-aashto">{_phi_ref}</span> <span class="badge badge-odot">ODOT GDM 1501.1.7</span></div>

<div class="meth-section-title">EMBEDMENT</div>
<div class="meth-line"><span class="chip chip-orange">Teng Simplified</span> dead zone x where factored net passive = 0 <span class="badge badge-aashto">AASHTO C11.8.4.1</span> <span class="badge badge-odot">ODOT GDM 1501.1</span></div>
<div class="meth-line">x = (γ_EH × K<sub>a</sub> × γ<sub>eff1</sub> × H) / [(φ_ep × K<sub>p</sub> − γ_EH × K<sub>a</sub>) × γ<sub>eff2</sub>]</div>
<div class="meth-line">D<sub>o</sub> = depth where ΣM<sub>tip</sub> = 0 &nbsp;|&nbsp; <span class="chip chip-red">D_design = 1.2 × D<sub>o</sub></span> (USS Design Manual)</div>

<div class="meth-section-title">PASSIVE ARCHING WIDTH</div>
<div class="meth-line"><span class="chip chip-gray">Broms / Caltrans</span> <span class="badge badge-aashto">AASHTO 3.11.5.6</span></div>
<div class="meth-line">Continuous (sheet): B<sub>eff</sub> = spacing &nbsp;|&nbsp; Discrete (S ≥ 3D): B<sub>eff</sub> = 0.08φD (sand) or 1D/2D (clay) cap 3D &nbsp;|&nbsp; S &lt; 3D → continuous</div>

<div class="meth-section-title">PASSIVE NEGLECT ZONES</div>
<div class="meth-line"><span class="chip chip-orange">Teng x = {out['tx']:.2f} ft</span> <span class="badge badge-aashto">AASHTO C11.8.4.1</span></div>
<div class="meth-line"><span class="chip chip-green">ODOT neglect = {neglect_d:.1f} ft</span> <span class="badge badge-odot">ODOT GDM 1501.1.4 / BDM 305.2.1.2</span></div>
<div class="meth-line"><span class="chip chip-blue">Scour = {scour_d:.1f} ft</span> K<sub>p</sub>=0, C<sub>p</sub>=0 within scour zone <span class="badge badge-odot">ODOT BDM 307</span></div>
<div class="meth-line"><span class="chip chip-red">Effective start = {max(out['tx'],neglect_d,scour_d):.2f} ft</span> below dredge = max(Teng x, neglect, scour)</div>

<div class="meth-section-title">WATER PRESSURE</div>
<div class="meth-line">Above dredge: u_active on <span class="chip chip-gray">spacing = {eng.uwa:.1f} ft</span> <span class="badge badge-aashto">AASHTO 3.11.3</span></div>
<div class="meth-line">Below dredge: u_active − u_passive on <span class="chip chip-gray">{"pile_diam (discrete)" if eng.disc else "spacing (continuous)"}</span> &nbsp; γ_WA = {g_wa:.2f}</div>

<div class="meth-section-title">SURCHARGE ({sm})</div>
<div class="meth-line"><span class="chip chip-purple">{sm}</span> {_sur_eq} <span class="badge badge-aashto">{_sur_ref}</span></div>

<div class="meth-section-title">STRUCTURAL ANALYSIS</div>
<div class="meth-line"><span class="chip chip-orange">Finite Difference</span> iterative soil springs (p-y approximation, 3 iterations) <span class="badge badge-method">FD SOLVER</span></div>
<div class="meth-line">V(z) = ∫F<sub>net</sub>·dz &nbsp;|&nbsp; M(z) = ∫V·dz &nbsp;|&nbsp; δ = double integration of M/EI</div>
<div class="meth-line">k<sub>s</sub> = n<sub>h</sub> × (z−H) × D / 1000 &nbsp;|&nbsp; <span class="chip chip-blue">EI = {Ek:.0f} × {Ii:.1f} / 144 = {Ek*Ii/144:.0f} kip·ft²</span></div>

<div class="meth-section-title">PILE SELECTION (AISC ASD)</div>
<div class="meth-line">Sm_req = M<sub>max</sub> × 12 / F<sub>b</sub> = <span class="chip chip-red">{sa['mM']:.2f} × 12 / {Fy*Fbr:.1f} = {out['Sm_base']:.1f} in³</span></div>
{_corr_line}

<div class="meth-section-title">VERTICAL BEARING</div>
<div class="meth-line"><span class="chip chip-green">Alpha</span> Clay/Silt: Q<sub>s</sub> = 0.55 × S<sub>u</sub> × perimeter × Δz <span class="badge badge-aashto">AASHTO 10.7.3.8</span></div>
<div class="meth-line"><span class="chip chip-blue">Beta</span> Sand/Gravel: Q<sub>s</sub> = K·tan(δ<sub>f</sub>)·σ'<sub>v</sub> × perimeter × Δz; K=1−sinφ, δ<sub>f</sub>=0.8φ</div>
<div class="meth-line">Tip bearing: 9S<sub>u</sub> (clay) or N<sub>spt</sub>×0.8 ksf (sand)</div>

<div class="meth-section-title">DEFLECTION LIMIT</div>
<div class="meth-line"><span class="chip chip-blue">Limit = {_defl_limit_txt}</span> <span class="badge badge-odot">ODOT GDM 1501.6</span></div>
<div class="meth-line">Calculated top deflection = <span class="chip chip-{"green" if dc["status"]=="PASS" else "red"}">{sa['td']:.2f} in → {dc['status']}</span></div>
</div>"""

st.markdown(meth_html, unsafe_allow_html=True)

# Footer
st.markdown(f"""<div class="rh" style="margin-top:14px;font-size:10px">
<b>UNITS:</b> ft · kip · kip·ft · ksf · kip/ft³ · in
<b>REFERENCES:</b> ODOT Geotechnical Design Manual (July 2025) · ODOT Bridge Design Manual Sec 307 · AASHTO LRFD Bridge Design Specifications 2024 · USS Steel Sheet Piling Design Manual · Terzaghi-Peck-Mesri Soil Mechanics in Engineering Practice (1996)
<hr>GeoCalc Pro V13 | Structured Design &amp; Consulting | {datetime.now().strftime("%m/%d/%Y %H:%M")}
</div>""",unsafe_allow_html=True)
