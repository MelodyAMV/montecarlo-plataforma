# app_streamlit.py - PLATAFORMA WEB COMPLETA CORREGIDA
import streamlit as st
import random
import math
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Configuración de la página
st.set_page_config(
    page_title="Plataforma Monte Carlo",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Título principal
st.title("🎯 Plataforma de Método Monte Carlo")
st.markdown("---")

# Sidebar para selección de ejercicio
st.sidebar.header("🎮 Navegación")
ejercicio = st.sidebar.selectbox(
    "Selecciona el ejercicio:",
    ["Estimación de π", "Calculadora de Integrales"]
)

st.sidebar.markdown("---")
st.sidebar.header("ℹ️ Información")
st.sidebar.info("""
**Método Monte Carlo:**
- Usa muestreo aleatorio
- Resuelve problemas complejos
- Ideal para integrales difíciles
""")

# Función para estimar π
def estimar_pi(n_puntos):
    dentro = 0
    puntos_x, puntos_y, colores = [], [], []
    
    for i in range(n_puntos):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        
        if x**2 + y**2 <= 1:
            dentro += 1
            color = 'red'
        else:
            color = 'blue'
            
        puntos_x.append(x)
        puntos_y.append(y)
        colores.append(color)
    
    pi_estimado = 4 * dentro / n_puntos
    return pi_estimado, puntos_x, puntos_y, colores, dentro

# Función para integrales
def calcular_integral(funcion_str, a, b, n_puntos):
    # Función segura para evaluar
    def f(x):
        safe_dict = {
            'x': x, 'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
            'exp': math.exp, 'log': math.log, 'log10': math.log10,
            'sqrt': math.sqrt, 'pi': math.pi, 'e': math.e, 'abs': abs
        }
        expr = funcion_str.replace('^', '**')
        return eval(expr, {"__builtins__": {}}, safe_dict)
    
    suma = 0
    puntos_x = []
    valores_y = []
    
    for i in range(n_puntos):
        x = random.uniform(a, b)
        fx = f(x)
        suma += fx
        puntos_x.append(x)
        valores_y.append(fx)
    
    integral = (b - a) * suma / n_puntos
    return integral, puntos_x, valores_y, suma

# EJERCICIO 1: ESTIMACIÓN DE π
if ejercicio == "Estimación de π":
    st.header("🧮 Estimación de π")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        n_puntos = st.slider(
            "**Número de puntos:**",
            min_value=100,
            max_value=100000,
            value=10000,
            step=100,
            key="pi_slider"
        )
    
    with col2:
        st.metric("Puntos a usar", f"{n_puntos:,}")
        if n_puntos > 50000:
            st.warning("⚠️ Puede tomar varios segundos")
    
    # Explicación teórica
    with st.expander("📚 Ver explicación teórica", expanded=True):
        st.markdown("""
        ### **Fundamento Matemático**
        
        **Área del cuadrado (lado = 2):**
        $$
        A_{cuadrado} = 2 \\times 2 = 4
        $$
        
        **Área del círculo (radio = 1):**
        $$
        A_{círculo} = \\pi \\times 1^2 = \\pi
        $$
        
        **Relación de áreas:**
        $$
        \\frac{A_{círculo}}{A_{cuadrado}} = \\frac{\\pi}{4}
        $$
        
        **Fórmula de Monte Carlo:**
        $$
        \\pi \\approx 4 \\times \\frac{\\text{puntos dentro del círculo}}{\\text{total de puntos}}
        $$
        """)
    
    if st.button("🚀 Calcular π", type="primary", key="calc_pi"):
        with st.spinner(f"Calculando π con {n_puntos:,} puntos..."):
            pi_est, x, y, colores, puntos_dentro = estimar_pi(n_puntos)
        
        error = abs(pi_est - math.pi)
        precision = (1 - error/math.pi) * 100
        proporcion = puntos_dentro / n_puntos
        
        # RESULTADOS
        st.success("### 📊 Resultados del Cálculo")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("π Estimado", f"{pi_est:.8f}", delta=f"Error: {error:.8f}", delta_color="inverse")
            st.metric("π Real", f"{math.pi:.8f}")
            st.metric("Precisión", f"{precision:.4f}%")
        
        with col2:
            st.metric("Puntos Dentro", f"{puntos_dentro:,}")
            st.metric("Puntos Totales", f"{n_puntos:,}")
            st.metric("Proporción", f"{proporcion:.6f}")
        
        with col3:
            st.metric("Factor (×4)", "4.000000")
            st.metric("Fórmula", f"4 × {proporcion:.6f}")
            st.metric("Puntos fuera", f"{n_puntos - puntos_dentro:,}")
        
        # GRÁFICA
        st.success("### 📈 Visualización")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            fig, ax = plt.subplots(figsize=(7, 7))
            
            # Círculo teórico
            circulo = plt.Circle((0, 0), 1, fill=False, color='green', linewidth=2)
            ax.add_patch(circulo)
            
            # Puntos (muestra representativa si son muchos)
            if n_puntos > 5000:
                indices = random.sample(range(n_puntos), 5000)
                x_show = [x[i] for i in indices]
                y_show = [y[i] for i in indices]
                colores_show = [colores[i] for i in indices]
            else:
                x_show, y_show, colores_show = x, y, colores
            
            ax.scatter(x_show, y_show, c=colores_show, s=2, alpha=0.6)
            ax.set_xlim(-1.1, 1.1)
            ax.set_ylim(-1.1, 1.1)
            ax.set_aspect('equal')
            ax.set_title(f'Estimación de π: {pi_est:.6f}\n({len(x_show):,} puntos mostrados)')
            ax.grid(True, alpha=0.3)
            
            # Leyenda
            from matplotlib.patches import Patch
            legend_elements = [
                Patch(facecolor='red', label=f'Dentro: {puntos_dentro:,}'),
                Patch(facecolor='blue', label=f'Fuera: {n_puntos-puntos_dentro:,}'),
                Patch(facecolor='none', edgecolor='green', label='Círculo teórico')
            ]
            ax.legend(handles=legend_elements, loc='upper right')
            
            st.pyplot(fig)
        
        with col2:
            st.subheader("📋 Resumen")
            st.info(f"""
            **Configuración:**
            - Puntos usados: {n_puntos:,}
            - Puntos mostrados: {min(n_puntos, 5000):,}
            
            **Resultado:**
            - π estimado: {pi_est:.6f}
            - Error: {error:.6f}
            - Precisión: {precision:.2f}%
            
            **Fórmula aplicada:**
            ```
            π ≈ 4 × (dentro/total)
              = 4 × ({puntos_dentro}/{n_puntos})
              = {pi_est:.6f}
            ```
            """)

# EJERCICIO 2: CALCULADORA DE INTEGRALES
elif ejercicio == "Calculadora de Integrales":
    st.header("🧮 Calculadora Universal de Integrales")
    
    st.info("💡 **Ingresa CUALQUIER función matemática y calcula su integral**")
    
    # Inicializar session_state para ejemplos
    if 'ejemplo_seleccionado' not in st.session_state:
        st.session_state.ejemplo_seleccionado = None
    
    # Ejemplos rápidos - PRIMERO, antes de los inputs
    with st.expander("💡 Ejemplos rápidos para probar", expanded=True):
        st.write("**Haz clic en cualquier ejemplo para cargarlo:**")
        
        ejemplos = [
            ("x**2", 0.0, 1.0, "∫x²dx = 1/3 ≈ 0.333..."),
            ("sin(x)", 0.0, math.pi, "∫sin(x)dx = 2"),
            ("2*x", 0.0, 1.0, "∫2xdx = 1"),
            ("exp(-x)", 0.0, 1.0, "∫e⁻ˣdx ≈ 0.632"),
            ("x**2 + sin(x)", 0.0, 2.0, "Función mixta"),
            ("exp(-x**2) * cos(4*x)", 0.0, 1.0, "Función compleja")
        ]
        
        cols = st.columns(3)
        for i, (func, lim_a, lim_b, desc) in enumerate(ejemplos):
            with cols[i % 3]:
                if st.button(f"{desc}", use_container_width=True, key=f"btn_{i}"):
                    st.session_state.ejemplo_seleccionado = (func, lim_a, lim_b)
                    st.rerun()
    
    # Controles principales - DESPUÉS de los ejemplos
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Si hay un ejemplo seleccionado, usarlo como valor por defecto
        default_func = "x**2"
        if st.session_state.ejemplo_seleccionado:
            default_func, default_a, default_b = st.session_state.ejemplo_seleccionado
        else:
            default_a, default_b = 0.0, 1.0
        
        funcion_str = st.text_input(
            "**Función f(x):**",
            value=default_func,
            help="Ejemplos: x**2, sin(x), cos(x), exp(-x), log(x+1), sqrt(x), x**3 + 2*x"
        )
    
    with col2:
        n_puntos = st.slider(
            "**Número de puntos:**",
            min_value=100,
            max_value=100000,
            value=10000,
            step=100,
            key="integral_slider"
        )
        st.metric("Puntos a usar", f"{n_puntos:,}")
    
    # Límites de integración
    st.subheader("📐 Límites de Integración")
    col1, col2 = st.columns(2)
    
    with col1:
        a = st.number_input("**Límite inferior a:**", 
                           value=default_a if st.session_state.ejemplo_seleccionado else 0.0, 
                           step=0.1, key="a_input")
    with col2:
        b = st.number_input("**Límite superior b:**", 
                           value=default_b if st.session_state.ejemplo_seleccionado else 1.0, 
                           step=0.1, key="b_input")
    
    # Mostrar ejemplo seleccionado
    if st.session_state.ejemplo_seleccionado:
        func, lim_a, lim_b = st.session_state.ejemplo_seleccionado
        st.success(f"✅ **Ejemplo cargado:** `{func}` de `{lim_a}` a `{lim_b}`")
        # Limpiar después de mostrar
        st.session_state.ejemplo_seleccionado = None
    
    # Validación
    if a >= b:
        st.error("❌ El límite inferior debe ser menor que el límite superior")
        st.stop()
    
    # Fórmulas teóricas
    with st.expander("📚 Ver fórmulas y procedimiento", expanded=True):
        st.markdown("""
        ### **Fórmula de Monte Carlo para Integrales**
        
        **Integral definida:**
        $$
        I = \\int_a^b f(x) \\, dx
        $$
        
        **Aproximación por Monte Carlo:**
        $$
        I \\approx (b - a) \\times \\frac{1}{N} \\sum_{i=1}^N f(x_i)
        $$
        
        **Donde:**
        - $x_i \\sim U(a, b)$ (puntos aleatorios uniformes)
        - $N$ = número de puntos
        - $(b - a)$ = ancho del intervalo
        """)
    
    if st.button("🚀 Calcular Integral", type="primary", use_container_width=True, key="calc_integral"):
        try:
            with st.spinner(f"Calculando ∫ {funcion_str} dx con {n_puntos:,} puntos..."):
                integral_est, puntos_x, valores_y, suma_total = calcular_integral(funcion_str, a, b, n_puntos)
            
            # Cálculos adicionales
            promedio_f = suma_total / n_puntos
            max_f = max(valores_y)
            min_f = min(valores_y)
            
            # RESULTADOS
            st.success("### 📊 Resultados del Cálculo")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("**Integral Estimada**", f"{integral_est:.8f}")
                st.metric("Límites", f"[{a:.2f}, {b:.2f}]")
                st.metric("Ancho intervalo", f"{(b-a):.4f}")
            
            with col2:
                st.metric("**Puntos Usados**", f"{n_puntos:,}")
                st.metric("Promedio f(x)", f"{promedio_f:.6f}")
                st.metric("Suma f(x)", f"{suma_total:.2f}")
            
            with col3:
                st.metric("**Máximo f(x)**", f"{max_f:.6f}")
                st.metric("Mínimo f(x)", f"{min_f:.6f}")
                st.metric("Rango f(x)", f"{(max_f-min_f):.6f}")
            
            # VALORES EXACTOS PARA FUNCIONES CONOCIDAS
            valor_exacto = None
            if funcion_str == "x**2" and a == 0 and b == 1:
                valor_exacto = 1/3
            elif funcion_str == "sin(x)" and a == 0 and b == math.pi:
                valor_exacto = 2.0
            elif funcion_str == "2*x" and a == 0 and b == 1:
                valor_exacto = 1.0
            elif funcion_str == "exp(-x)" and a == 0 and b == 1:
                valor_exacto = 1 - 1/math.e
            
            if valor_exacto is not None:
                error = abs(integral_est - valor_exacto)
                st.info(f"**Valor exacto:** {valor_exacto:.8f} | **Error:** {error:.8f}")
            
            # PROCEDIMIENTO
            with st.expander("🧮 Ver Procedimiento Paso a Paso", expanded=True):
                st.markdown(f"""
                ### **Procedimiento de Cálculo**
                
                **Función:** $f(x) = {funcion_str}$
                **Intervalo:** $[{a}, {b}]$
                
                1. **Generar {n_puntos:,} puntos aleatorios** en $[{a}, {b}]$
                
                2. **Evaluar la función** en cada punto
                
                3. **Calcular el promedio:**
                $$
                \\text{{promedio}} = \\frac{{1}}{{N}} \\sum f(x_i) = \\frac{{{suma_total:.2f}}}{{{n_puntos}}} = {promedio_f:.6f}
                $$
                
                4. **Aplicar fórmula de Monte Carlo:**
                $$
                \\int_{{{a}}}^{{{b}}} {funcion_str} \\, dx \\approx (b - a) \\times \\text{{promedio}} = ({b} - {a}) \\times {promedio_f:.6f} = {integral_est:.6f}
                $$
                """)
            
            # GRÁFICA
            st.success("### 📈 Visualización del Área Bajo la Curva")
            
            fig, ax = plt.subplots(figsize=(10, 5))
            
            # Función segura para la gráfica
            def f(x):
                safe_dict = {
                    'x': x, 'sin': math.sin, 'cos': math.cos, 'exp': math.exp,
                    'log': math.log, 'sqrt': math.sqrt, 'pi': math.pi, 'e': math.e
                }
                expr = funcion_str.replace('^', '**')
                return eval(expr, {"__builtins__": {}}, safe_dict)
            
            # Curva teórica
            x_teorico = np.linspace(a, b, 500)
            y_teorico = [f(x) for x in x_teorico]
            
            ax.plot(x_teorico, y_teorico, 'b-', linewidth=2, label=f'$f(x) = {funcion_str}$')
            ax.fill_between(x_teorico, y_teorico, alpha=0.3, color='blue', label='Área integral')
            
            # Puntos Monte Carlo (muestra)
            if n_puntos > 5000:
                indices = random.sample(range(n_puntos), 5000)
                x_show = [puntos_x[i] for i in indices]
                y_show = [valores_y[i] for i in indices]
            else:
                x_show, y_show = puntos_x, valores_y
            
            ax.scatter(x_show, y_show, color='red', s=1, alpha=0.5, 
                      label=f'Puntos Monte Carlo ({len(x_show):,})')
            
            ax.set_xlabel('x')
            ax.set_ylabel('f(x)')
            ax.set_title(f'$\\int_{{{a}}}^{{{b}}} {funcion_str} \\, dx \\approx {integral_est:.6f}$')
            ax.legend()
            ax.grid(True, alpha=0.3)
            
            st.pyplot(fig)
            
            # ANÁLISIS DE CONVERGENCIA
            with st.expander("🔍 Análisis de Convergencia", expanded=True):
                st.write("**Evolución de la aproximación:**")
                
                puntos_prueba = [100, 500, 1000, 5000, 10000]
                if n_puntos > 10000:
                    puntos_prueba.extend([50000, n_puntos])
                
                datos = []
                for n in puntos_prueba:
                    if n <= n_puntos:
                        sub_suma = sum(valores_y[:n])
                        integral_temp = (b - a) * sub_suma / n
                        datos.append((n, integral_temp))
                
                df = pd.DataFrame(datos, columns=['Puntos', 'Integral Estimada'])
                st.dataframe(
                    df.style.format({
                        'Puntos': '{:,}',
                        'Integral Estimada': '{:.6f}'
                    }),
                    use_container_width=True
                )
        
        except Exception as e:
            st.error(f"❌ **Error al procesar la función:** {str(e)}")
            st.info("""
            **📝 Sugerencias para escribir funciones:**
            - Usa `x**2` para $x^2$ (no `x^2`)
            - Usa `sin(x)`, `cos(x)` para trigonométricas
            - Usa `exp(x)` para $e^x$ (no `e^x`)
            - Usa `sqrt(x)` para $\\sqrt{x}$
            - Usa `log(x)` para logaritmo natural
            - Ejemplos: `x**2 + 3*x - 1`, `sin(x)*exp(-x)`, `sqrt(x+1)`
            """)

# Pie de página
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666;'>
        🎯 Plataforma Monte Carlo - Métodos Numéricos 
    </div>
    """,
    unsafe_allow_html=True
)