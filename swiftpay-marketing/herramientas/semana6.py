"""Semana 6 (14-18 dic 2026): SwiftMart Restaurante (carrusel 3), SwiftPOS (imagen), SwiftMove (reel 6 escenas)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from lib import *

I["qr"] = '<svg viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/></svg>'
I["clock"] = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
I["coins"] = '<svg viewBox="0 0 24 24"><ellipse cx="9" cy="7" rx="6" ry="3"/><path d="M3 7v4c0 1.7 2.7 3 6 3s6-1.3 6-3V7"/><path d="M9 14v3c0 1.7 2.7 3 6 3s6-1.3 6-3v-4c0-1.7-2.7-3-6-3"/></svg>'
I["pos"] = '<svg viewBox="0 0 24 24"><rect x="5" y="2" width="14" height="20" rx="2"/><rect x="8" y="5" width="8" height="5" rx="1"/><path d="M8 14h.01M12 14h.01M16 14h.01M8 18h.01M12 18h.01M16 18h.01"/></svg>'
I["percent"] = '<svg viewBox="0 0 24 24"><path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/></svg>'
I["bank"] = '<svg viewBox="0 0 24 24"><path d="M3 10h18L12 4zM5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 21h18"/></svg>'
I["form"] = '<svg viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h4"/><path d="m14 16 1.5 1.5L18 15"/></svg>'
I["truck"] = '<svg viewBox="0 0 24 24"><path d="M2 6h11v10H2zM13 9h4l4 4v3h-8"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/></svg>'
I["map"] = '<svg viewBox="0 0 24 24"><path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/></svg>'
I["pin"] = '<svg viewBox="0 0 24 24"><path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>'
I["card"] = '<svg viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/></svg>'

def chip(t):
    return f'<div style="background:#e8f1fe;color:#0b2d6b;font-weight:700;border-radius:999px;padding:12px 26px;font-size:30px">{t}</div>'

P = {}

# ---------- Lunes 14: SwiftMart Restaurante, carrusel (3) ----------
P["2026-12-14_restaurantes_1.png"] = (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}
 <div class="label" style="font-size:54px;margin-top:6px">Tu restaurante,<br>más moderno</div>
 <div class="box" style="font-size:36px">Con <b>SwiftMart Restaurante</b></div></div>
<div class="col" style="top:540px;gap:20px">
 {card("qr","Menú QR en la mesa","Tu cliente ve el menú y pide desde su teléfono",40,27)}
 {card("clock","Happy hour y menú del día","Precios por días y horas",40,27)}
 {card("coins","Propinas y 10 % de servicio","Configurables, con reporte por mesero",40,27)}
</div>
<div class="col" style="bottom:66px"><div class="yel" style="font-size:34px">Desliza →</div></div>
<div class="num">1/3</div>""", shade=False))

def lam3(n, icon, title, sub, extra="", top=290):
    return (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}</div>
<div class="col" style="top:{top}px;gap:30px">
 <div class="card" style="flex-direction:column;align-items:flex-start;padding:50px;gap:28px">
  <div class="ico" style="width:150px;height:150px;border-radius:34px">{I[icon].replace('<svg','<svg style="width:90px;height:90px"')}</div>
  <div class="ct" style="font-size:60px">{title}</div>
  <div class="cs" style="font-size:35px;color:#2b3752;font-weight:500">{sub}</div>
 </div>{extra}</div>
<div class="num">{n}/3</div>""", shade=False))

P["2026-12-14_restaurantes_2.png"] = lam3(2, "qr", "Menú QR en la mesa",
    "Tu cliente ve el menú con fotos y precios y hace su pedido desde el teléfono. El pedido llega al sistema y se cobra en el local.",
    '<div class="card" style="flex-wrap:wrap;justify-content:center;gap:14px;padding:26px 20px">' + chip("Happy hour") + chip("Menú del día") + chip("Incluso después de medianoche") + '</div>', top=270)
P["2026-12-14_restaurantes_3.png"] = lam3(3, "coins", "Propinas claras",
    "Propinas y 10 % de servicio configurables. Repártelas por mesero o en fondo común, con reporte.",
    f'<div class="yel" style="font-size:36px">30 días gratis · sin tarjeta</div>{wa_box()}', top=320)

# ---------- Miércoles 16: SwiftPOS, imagen ----------
def fila(icon, txt, val):
    return (f'<div class="card" style="padding:20px 28px"><div class="ico" style="width:80px;height:80px">{I[icon]}</div>'
            f'<div class="ct" style="font-size:32px;flex:1">{txt}</div>'
            f'<div class="ct" style="font-size:44px;color:#1463e6">{val}</div></div>')

P["2026-12-16_swiftpos.png"] = (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}
 <div class="label" style="font-size:52px;margin-top:6px">Cobra con tarjeta<br>en tu local</div>
 <div class="box" style="font-size:36px">Terminal POS de <b>SwiftPay</b></div></div>
<div class="col" style="top:520px;gap:18px">
 {fila("pos","Terminal POS","US$10<span style='font-size:24px'> /mes</span>")}
 {fila("percent","Por transacción","4,16 %")}
 {fila("bank","Transferencia a cualquier banco","US$0,50")}
 <div class="box" style="font-size:34px"><b>Sin más costos</b></div>
</div>
<div class="col" style="bottom:56px"><div class="yel" style="font-size:36px">Afíliate en swiftpay.one</div>{wa_box(32)}</div>""", shade=False))

# ---------- Viernes 18: SwiftMove, reel (6 escenas acumulativas 1080x1920) ----------
reel_cards = [
    card("truck", "App para tus repartidores", "SwiftMove Comercio, para tu negocio y tu equipo", 42, 29),
    card("map", "Despacho en mapa", "Panel web con pedidos, entregas y reportes", 42, 29),
    card("pin", "Seguimiento para tus clientes", "Enlace público de seguimiento, por enlace o correo", 42, 29),
    card("card", "Cobros con SwiftPay", "En colones y dólares", 42, 29),
]
def reel_scene(k):
    cards = "".join(reel_cards[:min(k, 4)])
    cta = (f'<div class="box" style="font-size:38px"><b>US$3</b> por usuario al mes</div>'
           f'<div class="yel" style="font-size:38px">30 días gratis · sin tarjeta</div>{wa_box(38)}') if k >= 5 else ""
    return (1080, 1920, page(1080, 1920, None, f"""
<div class="col" style="top:130px">{logo_pill(62)}
 <div class="label" style="font-size:58px;margin-top:10px">¿Tienes repartidores<br>propios?</div>
 <div class="box" style="font-size:38px">Despacha, cobra y controla con <b>SwiftMove</b></div></div>
<div class="col" style="top:690px;gap:28px">{cards}</div>
<div class="col" style="bottom:110px;gap:24px">{cta}</div>""", shade=False))
for k in range(6):
    P[f"_reel_{k}.png"] = reel_scene(k)

render(P, sys.argv[1])
print("\n".join(P))
