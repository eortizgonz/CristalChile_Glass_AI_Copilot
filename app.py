
from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

QUESTIONS = [
    {"perfil":"Operacional","pregunta":"¿Estamos cumpliendo el plan de producción de vidrio?","kpi":"Cumplimiento 92.6%","respuesta":"El plan está bajo presión por baja eficiencia en Horno 2, restricciones en línea de formación y acumulación en inspección final.","accion":"Rebalancear líneas, priorizar envases críticos y estabilizar temperatura del horno.","fuente":"SAP ERP + SAP MII"},
    {"perfil":"Operacional","pregunta":"¿Qué línea tiene menor eficiencia?","kpi":"Línea IS-04 - OEE 69%","respuesta":"La Línea IS-04 presenta menor eficiencia por rechazo en formación, microparadas y variabilidad de peso del envase.","accion":"Ajustar parámetros de formación, revisar moldes y activar monitoreo MII.","fuente":"SAP MII"},
    {"perfil":"Operacional","pregunta":"¿Qué orden ME está atrasada?","kpi":"ME-GL-7218 - 61%","respuesta":"La orden ME-GL-7218 está atrasada por cambio de molde, menor velocidad de línea y espera de inspección de calidad.","accion":"Priorizar cambio de molde, acelerar inspección y actualizar secuencia de producción.","fuente":"SAP ME"},
    {"perfil":"Operacional","pregunta":"¿Dónde está el cuello de botella?","kpi":"Inspección final","respuesta":"El cuello de botella está en inspección final por aumento de rechazo visual y acumulación de pallets retenidos.","accion":"Aumentar capacidad de inspección, activar criterio de priorización y liberar lotes conformes.","fuente":"SAP MII + SAP ME"},
    {"perfil":"Operacional","pregunta":"¿Qué horno requiere atención inmediata?","kpi":"Horno 2 - estabilidad 74%","respuesta":"El Horno 2 muestra variabilidad térmica, afectando color, espesor y calidad del envase.","accion":"Revisar curva térmica, consumo energético y estabilidad de alimentación.","fuente":"SAP MII"},
    {"perfil":"Calidad","pregunta":"¿Qué lotes están bloqueados por calidad?","kpi":"6 lotes bloqueados","respuesta":"Hay 6 lotes bloqueados por defectos de burbujas, grietas, color fuera de rango y variación de peso.","accion":"Clasificar lotes, activar análisis causa raíz y liberar sólo producto conforme.","fuente":"SAP ME + SAP CAP"},
    {"perfil":"Calidad","pregunta":"¿Qué defecto genera mayor rechazo?","kpi":"Burbujas internas 38%","respuesta":"El principal defecto son burbujas internas asociadas a inestabilidad térmica y composición de mezcla.","accion":"Ajustar horno, revisar batch house y reforzar control de materia prima.","fuente":"SAP MII + SAP ME"},
    {"perfil":"Calidad","pregunta":"¿Qué cliente tiene riesgo por calidad?","kpi":"Cliente Bebidas Premium","respuesta":"El cliente Bebidas Premium tiene riesgo por lote retenido y especificación estricta de color y acabado.","accion":"Priorizar inspección, reservar lote conforme y comunicar fecha realista.","fuente":"SAP ERP + SAP CAP"},
    {"perfil":"Calidad","pregunta":"¿Qué parámetro está fuera de especificación?","kpi":"Color ámbar +4.8%","respuesta":"El color ámbar se encuentra 4.8% fuera del rango objetivo, afectando lotes de alto valor comercial.","accion":"Ajustar receta, estabilizar horno y bloquear liberación automática.","fuente":"SAP MII + SAP ME"},
    {"perfil":"Financiero","pregunta":"¿Dónde estamos perdiendo más dinero?","kpi":"USD 286k/mes","respuesta":"La mayor pérdida proviene de scrap, reproceso, energía del horno, baja eficiencia y pedidos con riesgo de penalidad.","accion":"Reducir scrap, controlar energía y priorizar líneas de alto margen.","fuente":"SAP ERP + SAP MII"},
    {"perfil":"Financiero","pregunta":"¿Cuál es el costo real por mil envases?","kpi":"USD 184 / mil envases","respuesta":"El costo real está 6.4% sobre presupuesto por energía, rechazo, moldes y horas extra.","accion":"Optimizar energía, reducir rechazo y ajustar secuencia de producción.","fuente":"SAP ERP"},
    {"perfil":"Financiero","pregunta":"¿Cuánto cuesta el scrap?","kpi":"USD 92k","respuesta":"El scrap mensual valorizado alcanza USD 92k, concentrado en formación e inspección final.","accion":"Atacar defectos críticos, revisar moldes y controlar parámetros térmicos.","fuente":"SAP ERP + SAP MII"},
    {"perfil":"Financiero","pregunta":"¿Cómo cerraremos el mes?","kpi":"Forecast 95.8%","respuesta":"El forecast se proyecta en 95.8% del plan, con presión por energía, scrap y OTIF de clientes críticos.","accion":"Priorizar productos rentables, liberar inventario conforme y reducir horas extra.","fuente":"SAP ERP + SAP BTP Analytics"},
    {"perfil":"Ejecutivo","pregunta":"¿Qué riesgo requiere decisión inmediata?","kpi":"4 riesgos críticos","respuesta":"Los riesgos críticos son Horno 2, Línea IS-04, scrap elevado y pedido de Bebidas Premium en riesgo.","accion":"Aprobar plan de estabilización, mantenimiento de moldes y priorización comercial.","fuente":"SAP BTP Workflow"},
    {"perfil":"Ejecutivo","pregunta":"¿Qué proceso destruye más valor?","kpi":"Formación - USD 118k","respuesta":"Formación concentra la mayor destrucción de valor por rechazo, variabilidad de peso y microparadas.","accion":"Asignar célula técnica, monitoreo por turno y revisión de moldes críticos.","fuente":"SAP ERP + SAP MII"},
    {"perfil":"Ejecutivo","pregunta":"¿Qué workflow está pendiente?","kpi":"6 aprobaciones BTP","respuesta":"Hay workflows pendientes de mantenimiento de horno, compra de moldes, liberación de lote, excepción comercial y horas extra.","accion":"Aprobar o reasignar responsables con SLA de 24 horas.","fuente":"SAP BTP"},
    {"perfil":"Ejecutivo","pregunta":"¿Cuál es la salud del negocio?","kpi":"Score 77/100","respuesta":"El negocio está en zona amarilla por energía, scrap, calidad y OTIF, aunque la demanda se mantiene alta.","accion":"Focalizar gerencia en horno, calidad y compromisos comerciales.","fuente":"SAP BTP Analytics"},
    {"perfil":"Comercial","pregunta":"¿Qué pedidos están en riesgo?","kpi":"11 pedidos críticos","respuesta":"Hay 11 pedidos en riesgo por lotes retenidos, capacidad de inspección y baja disponibilidad de envases conformes.","accion":"Reservar stock conforme, priorizar clientes estratégicos y programar entregas parciales.","fuente":"SAP ERP"},
    {"perfil":"Comercial","pregunta":"¿Tenemos inventario para cumplir?","kpi":"Cobertura 86%","respuesta":"El inventario conforme cubre 86% de compromisos. El resto depende de liberación de calidad y producción de próximas 48 horas.","accion":"Prometer sólo stock liberado y activar priorización CAP.","fuente":"SAP ERP + SAP CAP"},
    {"perfil":"Comercial","pregunta":"¿Qué cliente debe priorizarse?","kpi":"Bebidas Premium","respuesta":"Bebidas Premium debe priorizarse por margen, contrato y especificación estricta de producto.","accion":"Reservar inventario conforme y monitorear despacho diario.","fuente":"SAP ERP + SAP BTP"},
    {"perfil":"Comercial","pregunta":"¿Podemos aceptar un nuevo pedido grande?","kpi":"Capacidad limitada","respuesta":"Se puede aceptar sólo si no compromete pedidos críticos y si Horno 2 estabiliza producción.","accion":"Validar capacidad CAP y confirmar fecha con inventario o producción asegurada.","fuente":"SAP CAP + SAP ERP"}
]

PROFILE = {
    "Operacional":{"color":"#38bdf8","titulo":"Operación Vidrio en Vivo","resumen":"Hornos, líneas IS, moldes, formación, inspección, órdenes ME, eventos MII y eficiencia.","accion":"Estabilizar Horno 2, recuperar Línea IS-04 y reducir microparadas.","icono":"🏭"},
    "Calidad":{"color":"#22c55e","titulo":"Calidad, Defectos y Liberación","resumen":"Lotes bloqueados, burbujas, grietas, color, peso, inspección y liberación de producto conforme.","accion":"Reducir defectos críticos y acelerar liberación de lotes conformes.","icono":"🔍"},
    "Financiero":{"color":"#f59e0b","titulo":"Finanzas, Energía y Scrap","resumen":"Costo por mil envases, scrap, energía, reproceso, margen, forecast y penalidades.","accion":"Reducir scrap, controlar energía y proteger margen.","icono":"💰"},
    "Ejecutivo":{"color":"#8b5cf6","titulo":"Vista Ejecutiva de Riesgo","resumen":"Riesgos críticos, workflows BTP, salud del negocio, decisiones y valor en riesgo.","accion":"Aprobar plan de estabilización y priorizar clientes críticos.","icono":"📊"},
    "Comercial":{"color":"#06b6d4","titulo":"Clientes, Pedidos y OTIF","resumen":"Pedidos, promesa comercial, inventario conforme, clientes estratégicos y OTIF.","accion":"Priorizar clientes de mayor margen y proteger entregas comprometidas.","icono":"🚚"}
}

def kpis():
    return {
        "cumplimiento":round(random.uniform(88,97),1), "oee":round(random.uniform(66,82),1),
        "horno2":round(random.uniform(68,80),1), "linea_is04":round(random.uniform(62,76),1),
        "calidad":round(random.uniform(82,96),1), "otif":round(random.uniform(84,94),1),
        "costo_mil":random.randint(176,196), "scrap":round(random.uniform(4.8,8.4),1),
        "energia":round(random.uniform(78,93),1), "perdida":random.randint(240,330),
        "lotes_bloqueados":random.randint(4,8), "pedidos":random.randint(8,14),
        "inventario_conforme":random.randint(42000,68000), "inventario_retenido":random.randint(4200,9200),
        "ordenes_me":random.randint(5,12), "eventos_mii":random.randint(14,32),
        "servicios_cap":random.randint(7,15), "workflows_btp":random.randint(4,10),
        "score":round(random.uniform(72,84),1)
    }

@app.route('/')
def index(): return render_template('index.html')
@app.route('/api/kpis')
def api_kpis(): return jsonify(kpis())
@app.route('/api/profile/<perfil>')
def api_profile(perfil): return jsonify({"perfil":perfil,"info":PROFILE[perfil],"preguntas":[q for q in QUESTIONS if q["perfil"]==perfil],"kpis":kpis()})
@app.route('/api/simulator/<sim>')
def api_simulator(sim):
    sim = sim.upper()
    simulators = {
        "ERP":{"nombre":"SAP ERP Glass","respuesta":"Simulación ERP: inventario conforme, pedidos, clientes, costos, energía, compras, ventas y presupuesto.","endpoint":"/sap/erp/glass/status","datos":{"inventario_conforme":random.randint(42000,68000),"pedidos_riesgo":random.randint(8,14),"costo_mil_envases":"USD "+str(random.randint(176,196)),"cliente_critico":"Bebidas Premium"}},
        "MII":{"nombre":"SAP MII Glass","respuesta":"Simulación MII: eventos de hornos, líneas IS, temperatura, defectos, OEE, microparadas y alarmas.","endpoint":"/XMII/Illuminator?QueryTemplate=Glass/Plant/GetEvents","datos":{"evento_critico":"Variabilidad térmica Horno 2","oee_linea_is04":str(round(random.uniform(62,76),1))+"%","alertas":random.randint(14,32)}},
        "ME":{"nombre":"SAP ME Glass","respuesta":"Simulación ME: órdenes, moldes, formación, trazabilidad, avance, bloqueos y liberación de lotes.","endpoint":"/ME/api/glass-production-orders","datos":{"orden_critica":"ME-GL-7218","avance":"61%","estado":"Atrasada","motivo":"Cambio de molde + inspección"}},
        "CAP":{"nombre":"SAP CAP Glass","respuesta":"Simulación CAP: servicios OData, reglas de priorización, promesa comercial, calidad y copiloto.","endpoint":"/cap/odata/v4/glass","datos":{"servicio":"GlassCopilotService","entidades":["GlassOrder","FurnaceKPI","QualityDefect","InventoryRelease","CustomerCommitment"],"regla":"Priorizar por margen + calidad + OTIF + cliente estratégico"}},
        "BTP":{"nombre":"SAP BTP Glass","respuesta":"Simulación BTP: workflows, aprobaciones, mantenimiento de horno, alertas ejecutivas e integración cloud.","endpoint":"/btp/workflow/glass-tasks","datos":{"workflow":"Estabilización Horno 2 + liberación lote crítico","estado":"Pendiente aprobación","responsable":"Gerencia Operaciones","sla":"24 horas"}}
    }
    return jsonify(simulators.get(sim, simulators['ERP']))
@app.route('/api/actions')
def api_actions():
    return jsonify([
        {"prioridad":"Alta","area":"Operación","accion":"Estabilizar Horno 2 y Línea IS-04","responsable":"Jefe Planta","color":"blue"},
        {"prioridad":"Alta","area":"Calidad","accion":"Reducir defectos de burbujas y liberar lotes conformes","responsable":"QA Manager","color":"green"},
        {"prioridad":"Alta","area":"MII","accion":"Monitorear variabilidad térmica y microparadas","responsable":"Ingeniería de Proceso","color":"teal"},
        {"prioridad":"Alta","area":"ME","accion":"Recuperar orden ME-GL-7218","responsable":"Supervisor Producción","color":"orange"},
        {"prioridad":"Media","area":"Finanzas","accion":"Reducir scrap y consumo energético","responsable":"Controller","color":"yellow"},
        {"prioridad":"Alta","area":"BTP","accion":"Aprobar workflow de estabilización de horno","responsable":"Gerencia Operaciones","color":"purple"},
        {"prioridad":"Media","area":"CAP","accion":"Validar reglas de priorización por cliente y calidad","responsable":"Arquitecto SAP","color":"pink"},
        {"prioridad":"Alta","area":"Comercial","accion":"Proteger pedido Bebidas Premium","responsable":"Gerente Comercial","color":"cyan"}
    ])
if __name__=='__main__': app.run(host='0.0.0.0', port=5000, debug=True)
