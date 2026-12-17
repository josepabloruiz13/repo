"""Semana 8 (28 dic 2026 - 1 ene 2027): SwiftMart Reportes (carrusel 3), SwiftCheckout (reel 6 escenas), SwiftMove (imagen)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from lib import *

I["chart"] = '<svg viewBox="0 0 24 24"><path d="M3 3v18h18"/><path d="M7 15v3M11 11v7M15 7v11M19 12v6"/></svg>'
I["box"] = '<svg viewBox="0 0 24 24"><path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/></svg>'
I["dish"] = '<svg viewBox="0 0 24 24"><path d="M3 18h18M5 18a7 7 0 0 1 14 0M12 8V6M10 6h4"/></svg>'
I["web"] = '<svg viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="M2 9h20M6 6.5h.01M9 6.5h.01"/><rect x="8" y="12" width="8" height="4" rx="2"/></svg>'
I["card"] = '<svg viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/></svg>'
I["shield"] = '<svg viewBox="0 0 24 24"><path d="M12 2 4 5v6c0 5 3.5 9 8 11 4.5-2 8-6 8-11V5z"/><path d="m9 12 2 2 4-4"/></svg>'
I["bolt"] = '<svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>'
I["truck"] = '<svg viewBox="0 0 24 24"><path d="M1 4h13v12H1zM14 8h4l3 4v4h-7"/><circle cx="5.5" cy="18" r="2"/><circle cx="17.5" cy="18" r="2"/></svg>'
I["user"] = '<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.5 3.5-7 8-7s8 2.5 8 7"/></svg>'
I["map"] = '<svg viewBox="0 0 24 24"><path d="M9 3 3 6v15l6-3 6 3 6-3V3l-6 3z"/><path d="M9 3v15M15 6v15"/></svg>'

def chip(t, fs=28):
    return f'<div style="background:#e8f1fe;color:#0b2d6b;font-weight:700;border-radius:999px;padding:12px 24px;font-size:{fs}px">{t}</div>'

P = {}

# ---------- Lunes 28: SwiftMart Reportes, carrusel (3) ----------
P["2026-12-28_reportes_1.png"] = (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}
 <div class="label" style="font-size:54px;margin-top:6px">¿Qué se vendió más<br>este año?</div>
 <div class="box" style="font-size:36px">Tus reportes, en <b>SwiftMart</b></div></div>
<div class="col" style="top:540px;gap:20px">
 {card("chart","Comercio","Ventas, ventas por categoría y transacciones",38,27)}
 {card("box","Supermercado","Más vendidos, ventas por cajero e inventario",38,27)}
 {card("dish","Restaurantes","Ticket promedio, rotación de mesas y más",38,27)}
</div>
<div class="col" style="bottom:66px"><div class="yel" style="font-size:34px">Desliza →</div></div>
<div class="num">1/3</div>""", shade=False))

def lam3(n, icon, title, sub, extra="", top=290):
    return (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}</div>
<div class="col" style="top:{top}px;gap:30px">
 <div class="card" style="flex-direction:column;align-items:flex-start;padding:50px;gap:28px">
  <div class="ico" style="width:150px;height:150px;border-radius:34px">{I[icon].replace('<svg','<svg style="width:90px;height:90px"')}</div>
  <div class="ct" style="font-size:58px">{title}</div>
  <div class="cs" style="font-size:34px;color:#2b3752;font-weight:500">{sub}</div>
 </div>{extra}</div>
<div class="num">{n}/3</div>""", shade=False))

P["2026-12-28_reportes_2.png"] = lam3(2, "chart", "Comercio y supermercado",
    "<b style='color:#1463e6'>Comercio:</b> reportes de ventas, ventas por categoría, transacciones y facturación electrónica.<br><br><b style='color:#1463e6'>Supermercado:</b> ventas por día, por categoría y por cajero; productos más vendidos; valor del inventario y movimientos; facturación electrónica emitida.",
    "", top=220)
P["2026-12-28_reportes_3.png"] = lam3(3, "dish", "Restaurantes",
    "Ticket promedio por factura y por comensal, rotación de mesas, tiempos de cocina, platos más y menos vendidos por franja horaria y propinas por mesero.",
    f'<div class="yel" style="font-size:36px">30 días gratis · sin tarjeta</div>{wa_box()}', top=220)

# ---------- Miércoles 30: SwiftCheckout, reel (6 escenas acumulativas 1080x1920) ----------
reel_cards = [
    card("web", "Botón de pago en tu web o app", "Con librerías .NET o APIs seguras", 42, 29),
    card("card", "Visa, Mastercard y American Express", "En colones o dólares", 40, 29),
    card("shield", "Protegido con 3D Secure", "Para tus pagos con tarjeta", 42, 29),
    card("bolt", "Preautoriza, captura o anula", "Con respuesta inmediata", 42, 29),
]
def reel_scene(k):
    cards = "".join(reel_cards[:min(k, 4)])
    cta = (f'<div class="box" style="font-size:34px"><b>US$1</b> por día de uso · <b>4,16 %</b> por transacción<br>'
           f'<span style="font-size:28px">US$0,50 por transferencia a cualquier banco. Sin más costos.</span></div>'
           f'<div class="yel" style="font-size:38px">Afíliate en swiftpay.one</div>{wa_box(38)}') if k >= 5 else ""
    return (1080, 1920, page(1080, 1920, None, f"""
<div class="col" style="top:130px">{logo_pill(62)}
 <div class="label" style="font-size:58px;margin-top:10px">¿Vendes en tu<br>sitio web?</div>
 <div class="box" style="font-size:38px">Cobra en línea con <b>SwiftCheckout</b></div></div>
<div class="col" style="top:660px;gap:26px">{cards}</div>
<div class="col" style="bottom:100px;gap:22px">{cta}</div>""", shade=False))
for k in range(6):
    P[f"_reel_{k}.png"] = reel_scene(k)

# ---------- Viernes 1 ene: SwiftMove, imagen ----------
P["2027-01-01_swiftmove.png"] = (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}
 <div class="label" style="font-size:52px;margin-top:6px">Tus entregas,<br>todas en orden</div>
 <div class="box" style="font-size:36px"><b>SwiftMove:</b> US$3 por usuario al mes</div></div>
<div class="col" style="top:520px;gap:18px">
 {card("truck","App SwiftMove Comercio","Para tu negocio y tus repartidores",38,26)}
 {card("user","App SwiftMove Cliente","Para quien recibe la entrega",38,26)}
 {card("map","Panel web","Pedidos, despacho en mapa y reportes",38,26)}
</div>
<div class="col" style="bottom:56px"><div class="yel" style="font-size:36px">30 días gratis · sin tarjeta</div>{wa_box(32)}</div>""", shade=False))

render(P, sys.argv[1])
print("\n".join(P))
