"""Semana 7 (21-25 dic 2026): SwiftMart Contabilidad (carrusel 3), SwiftClick (reel 6 escenas), SwiftRent (imagen)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from lib import *

I["book"] = '<svg viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/></svg>'
I["sync"] = '<svg viewBox="0 0 24 24"><path d="M20 11a8 8 0 0 0-14.6-4.5L4 8M4 4v4h4"/><path d="M4 13a8 8 0 0 0 14.6 4.5L20 16M20 20v-4h-4"/></svg>'
I["users"] = '<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5"/><path d="M2 21c0-4 3-6.5 7-6.5s7 2.5 7 6.5"/><circle cx="17.5" cy="9" r="2.5"/><path d="M17 14.5c3 .2 5 2.3 5 5.5"/></svg>'
I["link"] = '<svg viewBox="0 0 24 24"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>'
I["bell"] = '<svg viewBox="0 0 24 24"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 8 3 8H3s3-1 3-8M10 20a2 2 0 0 0 4 0"/></svg>'
I["card"] = '<svg viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/></svg>'
I["key"] = '<svg viewBox="0 0 24 24"><circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M16 7l3 3M14 9l2 2"/></svg>'
I["plusminus"] = '<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5"/><path d="M2 21c0-4 3-6.5 7-6.5s7 2.5 7 6.5"/><path d="M16 8h6M19 5v6M16 15h6"/></svg>'
I["x"] = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="m9 9 6 6M15 9l-6 6"/></svg>'
I["nopos"] = '<svg viewBox="0 0 24 24"><rect x="6" y="2" width="12" height="20" rx="2"/><path d="M3 3l18 18"/></svg>'

def chip(t):
    return f'<div style="background:#e8f1fe;color:#0b2d6b;font-weight:700;border-radius:999px;padding:12px 26px;font-size:30px">{t}</div>'

P = {}

# ---------- Lunes 21: SwiftMart Contabilidad, carrusel (3) ----------
P["2026-12-21_contabilidad_1.png"] = (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}
 <div class="label" style="font-size:54px;margin-top:6px">Tus ventas y tu<br>contabilidad, juntas</div>
 <div class="box" style="font-size:36px">Con <b>SwiftMart</b></div></div>
<div class="col" style="top:540px;gap:20px">
 {card("sync","Envío automático","Facturas, pagos e inventario al sistema contable",40,27)}
 {card("book","Catálogo contable y asientos","Dentro de la misma plataforma",40,27)}
 {card("users","Cuentas por cobrar y planilla","Con reportes contables",40,27)}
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

P["2026-12-21_contabilidad_2.png"] = lam3(2, "sync", "Envío automático",
    "Las facturas, los pagos y los movimientos de inventario se envían automáticamente al sistema contable.",
    '<div class="card" style="flex-wrap:wrap;justify-content:center;gap:14px;padding:26px 20px">' + chip("Facturas") + chip("Pagos") + chip("Movimientos de inventario") + '</div>', top=270)
P["2026-12-21_contabilidad_3.png"] = lam3(3, "book", "Contabilidad: US$6 al mes",
    "Catálogo contable, asientos, cuentas por cobrar, planilla y reportes contables. Se agrega a Retail e inventario (US$8 por usuario al mes).",
    f'<div class="yel" style="font-size:36px">30 días gratis · sin tarjeta</div>{wa_box()}', top=250)

# ---------- Miércoles 23: SwiftClick, reel (6 escenas acumulativas 1080x1920) ----------
reel_cards = [
    card("link", "Crea tu link de pago", "Envíalo por WhatsApp, correo o redes sociales", 42, 29),
    card("phone", "Tu cliente paga en un clic", "Desde su celular, en colones o dólares", 42, 29),
    card("bell", "Aviso de cada pago", "Panel con reportes y conciliaciones", 42, 29),
    card("nopos", "Sin datáfono, app ni sitio web", "Visa, Mastercard y American Express", 42, 29),
]
def reel_scene(k):
    cards = "".join(reel_cards[:min(k, 4)])
    cta = (f'<div class="box" style="font-size:34px"><b>US$1</b> por día de uso · <b>4,16 %</b> por transacción<br>'
           f'<span style="font-size:28px">US$0,50 por transferencia a cualquier banco. Sin más costos.</span></div>'
           f'<div class="yel" style="font-size:38px">Afíliate en swiftpay.one</div>{wa_box(38)}') if k >= 5 else ""
    return (1080, 1920, page(1080, 1920, None, f"""
<div class="col" style="top:130px">{logo_pill(62)}
 <div class="label" style="font-size:58px;margin-top:10px">¿Vendes por WhatsApp<br>o redes sociales?</div>
 <div class="box" style="font-size:38px">Cobra a distancia con <b>SwiftClick</b></div></div>
<div class="col" style="top:660px;gap:26px">{cards}</div>
<div class="col" style="bottom:100px;gap:22px">{cta}</div>""", shade=False))
for k in range(6):
    P[f"_reel_{k}.png"] = reel_scene(k)

# ---------- Viernes 25: SwiftRent, imagen ----------
P["2026-12-25_swiftrent.png"] = (1080, 1350, page(1080, 1350, None, f"""
<div class="col" style="top:56px">{logo_pill()}
 <div class="label" style="font-size:52px;margin-top:6px">Paga solo por<br>tu equipo</div>
 <div class="box" style="font-size:36px"><b>SwiftRent:</b> US$3 por usuario al mes</div></div>
<div class="col" style="top:520px;gap:18px">
 {card("key","Cada usuario con su acceso","Tu personal entra con su propio usuario",38,26)}
 {card("plusminus","Agrega o quita usuarios","Cuando quieras, y cancela en cualquier momento",38,26)}
 {card("card","Tus clientes reservan y pagan","Con tarjeta, desde la app para clientes",38,26)}
</div>
<div class="col" style="bottom:56px"><div class="yel" style="font-size:36px">30 días gratis · sin tarjeta</div>{wa_box(32)}</div>""", shade=False))

render(P, sys.argv[1])
print("\n".join(P))
