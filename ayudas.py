# -*- coding: utf-8 -*-
"""Elementos de ayuda añadidos (NO forman parte del material original)."""

def box(kind, title, body):
    labels = {"interp": "Cómo interpretarlo", "practica": "Para la práctica",
              "idea": "Idea clave", "mapa": "Mapa del curso"}
    return (f'<aside class="ayuda ayuda-{kind}">'
            f'<div class="ayuda-cab"><span class="ayuda-tag">{labels[kind]}</span>'
            f'<span class="ayuda-tit">{title}</span></div>'
            f'<div class="ayuda-cuerpo">{body}</div>'
            f'<div class="ayuda-pie">Ayuda añadida · no forma parte del material original</div></aside>')

# ---------------------------------------------------------------- GLOSARIO
GLOSARIO = [
 ("Variable dependiente (Y)", "La que queremos explicar (también «explicada» o «endógena»). Ej.: el consumo."),
 ("Variables independientes (X)", "Las que usamos para explicar Y (también «explicativas» o «exógenas»). Ej.: la renta."),
 ("Coeficiente (β)", "Efecto de una variable X sobre Y: cuánto cambia Y, de media, cuando X aumenta una unidad y el resto de variables no cambia."),
 ("Término independiente (β₁)", "Valor esperado de Y cuando todas las X valen 0. A veces no tiene interpretación económica real."),
 ("Perturbación (u)", "Todo lo que influye en Y y no está en el modelo (factores no observables, azar). Es aleatoria y no se observa."),
 ("Residuo (e)", "Diferencia entre lo observado y lo que predice el modelo: e = y − ŷ. Es la «estimación» de la perturbación."),
 ("Valor estimado o ajustado (ŷ)", "Lo que el modelo predice para cada observación con los coeficientes estimados."),
 ("Estimador / estimación", "El estimador es la fórmula (p. ej. MCO); la estimación es el número que sale al aplicarla a una muestra."),
 ("Mínimos Cuadrados Ordinarios (MCO)", "Método que elige los coeficientes que hacen mínima la suma de los residuos al cuadrado."),
 ("R² (coeficiente de determinación)", "Proporción de la variación de Y que explica el modelo (entre 0 y 1). R² corregido: lo mismo penalizando el número de variables."),
 ("AIC / BIC", "Criterios para comparar modelos: se prefiere el que tiene el valor más bajo. Penalizan incluir variables que aportan poco."),
 ("Hipótesis nula (H₀)", "La afirmación que ponemos a prueba, normalmente «no hay efecto» (β = 0). Los datos pueden hacer que la rechacemos o no."),
 ("Nivel de significación (α)", "Riesgo que aceptamos de rechazar H₀ cuando es cierta. Habitualmente 0,05 (5 %)."),
 ("Estadístico t / F", "Números calculados con los datos que se comparan con una distribución de referencia para decidir sobre H₀. t: un coeficiente; F: varios a la vez."),
 ("p-valor", "Probabilidad de obtener un resultado tan extremo como el observado si H₀ fuera cierta. Si p < α se rechaza H₀."),
 ("Grados de libertad", "Número de observaciones menos número de parámetros estimados (n − k). Determinan la forma de las distribuciones t, F y χ²."),
 ("Intervalo de confianza", "Rango de valores plausibles para un parámetro según los datos (p. ej. al 95 %)."),
 ("Normalidad", "Supuesto de que las perturbaciones siguen una distribución normal. Se necesita para que los contrastes t y F sean exactos."),
 ("Variable dicotómica (dummy)", "Variable que vale 1 si se da una característica y 0 si no (p. ej. guerra/paz). Su coeficiente es la diferencia entre ambos grupos."),
 ("Interacción", "Producto de dos variables (p. ej. X·dummy). Permite que el efecto de X sea distinto según el grupo."),
 ("Elasticidad", "Cambio porcentual de Y ante un cambio del 1 % en X. En un modelo log-log es directamente el coeficiente."),
 ("Heterocedasticidad", "La dispersión de los errores no es constante."),
 ("Autocorrelación", "Los errores de observaciones consecutivas están relacionados (típico en series temporales)."),
 ("Multicolinealidad", "Dos o más variables explicativas están muy relacionadas entre sí, y resulta difícil separar su efecto individual."),
]

# ----------------------------------------------------- GUÍA summary(lm)
GUIA_SUMMARY = """
<p>Cuando ejecutas <code>summary(modelo)</code> R devuelve siempre la misma estructura. Esta tabla te dice qué mirar en cada bloque
(los nombres de las columnas son los reales de R; los números dependerán de tus datos).</p>
<div class="tabla-wrap"><table>
<thead><tr><th>Bloque de la salida</th><th>Qué es</th><th>Cómo se lee</th></tr></thead>
<tbody>
<tr><td><code>Call:</code></td><td>El modelo que has estimado.</td><td>Comprueba que la fórmula es la que querías (Y a la izquierda de <code>~</code>).</td></tr>
<tr><td><code>Residuals:</code></td><td>Resumen de los residuos (mínimo, cuartiles, máximo).</td><td>La mediana debería estar cerca de 0 y los valores extremos no deberían ser desproporcionados.</td></tr>
<tr><td><code>Estimate</code></td><td>El coeficiente estimado β̂.</td><td>Su <strong>signo</strong> dice si el efecto es positivo o negativo, y su <strong>tamaño</strong>, cuánto cambia Y por cada unidad de X (con el resto constante).</td></tr>
<tr><td><code>Std. Error</code></td><td>Error estándar: la incertidumbre de la estimación.</td><td>Cuanto más pequeño respecto al coeficiente, más precisa es la estimación.</td></tr>
<tr><td><code>t value</code></td><td>Estimate / Std. Error.</td><td>Cuanto mayor es en valor absoluto, más lejos está el coeficiente de cero.</td></tr>
<tr><td><code>Pr(&gt;|t|)</code></td><td>p-valor del contraste H₀: β = 0.</td><td>Si es menor que 0,05 (o el α elegido), el coeficiente es <strong>significativo</strong>. Los asteriscos resumen: <code>***</code> p&lt;0,001 · <code>**</code> p&lt;0,01 · <code>*</code> p&lt;0,05 · <code>.</code> p&lt;0,1.</td></tr>
<tr><td><code>Residual standard error</code></td><td>σ̂, desviación típica estimada de la perturbación (con n − k grados de libertad).</td><td>Está en las unidades de Y: es el «error típico» de las predicciones.</td></tr>
<tr><td><code>Multiple R-squared</code></td><td>R²: proporción de la variación de Y explicada por el modelo.</td><td>Cerca de 1, el modelo se ajusta mucho; cerca de 0, casi nada. No garantiza que el modelo sea correcto.</td></tr>
<tr><td><code>Adjusted R-squared</code></td><td>R² corregido por el número de variables.</td><td>Úsalo para comparar modelos con distinto número de explicativas.</td></tr>
<tr><td><code>F-statistic … p-value</code></td><td>Contraste de significación global (H₀: todos los β salvo el término independiente son 0).</td><td>p-valor pequeño → al menos una variable explicativa aporta algo al modelo.</td></tr>
</tbody></table></div>
<p class="mini"><strong>Regla de decisión (vale para cualquier contraste):</strong> si p-valor &lt; α ⇒ se rechaza H₀; si p-valor ≥ α ⇒ no hay evidencia suficiente para rechazarla.</p>
"""

# ------------------------------------------------------- CAJAS POR DOC
# clave doc -> lista de (texto del encabezado, html de la caja); '__start__' / '__end__'
def T(rows, head):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tabla-wrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

AYUDAS = {

"s0pres": [
 ("Contenidos y planificación", box("mapa", "Cómo se encadenan las sesiones",
   "<p>Las sesiones siguen el orden natural de un trabajo econométrico: primero se <strong>plantea el modelo</strong> (S1), después se <strong>estima</strong> (S2), "
   "se <strong>valora</strong> si es bueno (S3 y S4), se <strong>contrasta</strong> y se <strong>predice</strong> (S5). Las prácticas aplican cada paso con datos reales.</p>")),
],

"s0intro": [
 ("Fases del método econométrico", box("mapa", "Dónde se ve cada fase en el curso",
   T([["Especificación","Sesión 1 (modelo e hipótesis) y Prácticas 1 y 2"],
      ["Estimación","Sesión 2 (MCO y máxima verosimilitud) y Práctica 1"],
      ["Validación","Sesiones 3 y 4 (ajuste, contrastes, normalidad) y Prácticas 3 y 4"],
      ["Explotación","Sesión 5 (contrastes de hipótesis, intervalos y predicción)"]],
     ["Fase","Dónde la trabajamos"]))),
 ("Componentes de un modelo econométrico", box("idea", "¿Qué es fijo y qué es aleatorio?",
   "<ul><li><strong>Fijos:</strong> las variables explicativas X y los parámetros β (aunque no los conozcamos).</li>"
   "<li><strong>Aleatoria:</strong> la perturbación u. Como Y depende de u, <em>Y también es aleatoria</em>.</li>"
   "<li>Como los estimadores β̂ se calculan a partir de Y, <em>también son aleatorios</em>: otra muestra daría otros valores. "
   "Por eso nos interesan su esperanza y su varianza.</li></ul>")),
 ("Naturaleza de la información", box("interp", "¿Qué tipo de datos tengo?",
   "<p>Pregúntate qué representa cada fila de tu tabla:</p><ul>"
   "<li>Distintas unidades (familias, países…) en <strong>un único momento</strong> → corte transversal.</li>"
   "<li>La <strong>misma unidad</strong> en distintos momentos → serie temporal.</li>"
   "<li>Varias unidades <strong>y</strong> varios momentos → panel.</li></ul>"
   "<p>Las prácticas del curso usan una serie temporal (Greene, EE. UU. 1909–1949; consumo eléctrico, 1990–2024) y un corte transversal (empleados de la empresa SFX).</p>")),
],

"s1": [
 ("Hipótesis del modelo", box("interp", "Las hipótesis, en palabras",
   T([["1. Linealidad","Y se obtiene como combinación lineal de las X más la perturbación.","Mala especificación (p. ej. forma funcional incorrecta)."],
      ["2. No relación X–u","Lo que no está en el modelo no está relacionado con las X incluidas.","Los estimadores se distorsionan (por ejemplo, al omitir una variable relevante)."],
      ["3. X no estocástica y de rango completo","Ninguna variable explicativa es combinación lineal exacta de las demás.","Colinealidad perfecta: no se pueden estimar todos los coeficientes."],
      ["4.1 Perturbación centrada","En media, la perturbación es 0.","—"],
      ["4.2 Homoscedasticidad","La dispersión de los errores es la misma para todas las observaciones.","Heterocedasticidad."],
      ["4.3 Incorrelación","Los errores de una observación no dependen de los de otra.","Autocorrelación."],
      ["Normalidad (adicional)","Las perturbaciones siguen una Normal.","Los contrastes t y F y los intervalos dejan de ser exactos."]],
     ["Hipótesis","Qué dice","Qué ocurre si falla"]))),
 ("Actividad de conexión", box("practica", "Lista de comprobación para tu pregunta",
   "<ol><li>¿Cuál es la variable que quiero explicar (Y) y en qué unidades se mide?</li>"
   "<li>¿Qué variables X pueden influir? ¿Con qué <strong>signo</strong> espero que afecte cada una según la teoría?</li>"
   "<li>¿Tengo (o podría conseguir) datos de todas ellas? ¿Son de corte transversal o series temporales?</li>"
   "<li>¿Hay alguna X que se parezca mucho a otra (multicolinealidad)?</li></ol>")),
],

"s2": [
 ("Estimación de los parámetros del modelo por mínimos cuadrados", box("idea", "La intuición detrás de MCO",
   "<p>En el gráfico, cada segmento naranja es un <strong>residuo</strong>: la distancia vertical entre un punto y la recta. "
   "MCO elige la recta que hace <em>mínima la suma de los cuadrados</em> de esas distancias. "
   "Elevar al cuadrado evita que los residuos positivos y negativos se compensen y penaliza más los errores grandes.</p>"
   "<p>No hace falta que calcules la fórmula con matrices a mano: en la práctica R lo hace con <code>lm()</code>. Lo importante es entender <em>qué</em> hace y <em>cómo</em> se interpreta el resultado.</p>")),
 ("Nota sobre R: función lm()", box("interp", "Guarda el modelo y pregúntale cosas",
   "<p><code>lm()</code> no imprime nada por sí sola: crea un <em>objeto</em> (<code>modelo</code>) que contiene todos los resultados. "
   "Después usas las funciones de la tabla (<code>coef</code>, <code>fitted</code>, <code>resid</code>, <code>summary</code>) para extraer lo que necesites. "
   "En la guía <a href='#guia-summary'>Cómo leer summary()</a> tienes un mapa de la salida principal.</p>")),
 ("Estimación máximo verosimil", box("idea", "Qué te debes llevar",
   "<ul><li>Si las perturbaciones son normales, el estimador de máxima verosimilitud de β <strong>coincide con el de MCO</strong>.</li>"
   "<li>Para σ², máxima verosimilitud divide por <em>n</em>; MCO divide por <em>n − k</em> (insesgado). Con muestras grandes la diferencia es pequeña.</li></ul>")),
 ("Interpretación de los parámetros", box("interp", "Plantilla de frases para interpretar",
   T([["Nivel-Nivel","«Si X₂ aumenta 1 unidad, Y varía β̂₂ unidades.»"],
      ["Log-Nivel","«Si X₂ aumenta 1 unidad, Y varía aproximadamente 100·β̂₂ %.»"],
      ["Nivel-Log","«Si X₂ aumenta un 1 %, Y varía β̂₂/100 unidades.»"],
      ["Log-Log","«Si X₂ aumenta un 1 %, Y varía β̂₂ % (elasticidad).»"]],
     ["Especificación","Frase modelo"]) +
   "<p>En todos los casos añade <strong>«manteniendo constantes el resto de variables»</strong> (ceteris paribus) y <strong>las unidades</strong> en que está medida cada variable. "
   "Para variables en logaritmos, el efecto en % es aproximado cuando el coeficiente es pequeño.</p>")),
],

"s3": [
 ("Bondad de ajuste", box("interp", "Cómo leer R², R² corregido, AIC y BIC",
   "<ul><li><strong>R²</strong>: «el modelo explica el X % de la variabilidad de Y». R² = 0,80 significa un 80 %. Siempre sube al añadir variables.</li>"
   "<li><strong>R² corregido</strong>: descuenta ese efecto. Es el que debes usar para comparar modelos con distinto número de variables.</li>"
   "<li><strong>AIC / BIC</strong>: el modelo con valor <em>más bajo</em> es el preferido. Solo son comparables entre modelos con la misma variable dependiente y la misma muestra.</li>"
   "<li>Un R² alto <em>no</em> demuestra que el modelo sea correcto ni que haya causalidad: hay que comprobar también las hipótesis.</li></ul>")),
 ("Contraste de significación individual", box("interp", "Cómo se decide en la práctica",
   "<ol><li>H₀: β<sub>i</sub> = 0 («la variable no influye»).</li>"
   "<li>Mira el <code>Pr(&gt;|t|)</code> de esa variable en <code>summary(modelo)</code>.</li>"
   "<li>Si es menor que 0,05 → se rechaza H₀: la variable es <strong>estadísticamente significativa</strong>.</li></ol>"
   "<p>Ojo: «significativa» no es lo mismo que «importante». Mira también el <em>tamaño</em> del coeficiente y si tiene sentido económico.</p>")),
 ("Contraste de significación global", box("interp", "Cómo leer la F",
   "<ul><li>H₀: ninguna variable explicativa influye (todos los β, salvo el término independiente, son 0).</li>"
   "<li>Si el p-valor de la F es pequeño → el modelo, <em>en conjunto</em>, explica algo de Y.</li>"
   "<li>La F no dice <em>cuál</em> variable es significativa: para eso están los contrastes individuales.</li>"
   "<li>Con una sola variable explicativa, F coincide con t².</li></ul>")),
 ("Concepto de p-valor", box("idea", "Dos errores muy comunes al interpretar el p-valor",
   "<ul><li>El p-valor <strong>no</strong> es la probabilidad de que H₀ sea cierta.</li>"
   "<li>Si p ≥ α <strong>no</strong> se demuestra que H₀ sea cierta: solo que los datos no aportan evidencia suficiente para rechazarla.</li></ul>")),
 ("Obtención de las medidas de bondad", box("interp", "¿Dónde veo cada cosa?",
   "<p>Casi todo está en <code>summary(modelo)</code>. En la guía <a href='#guia-summary'>Cómo leer summary()</a> se explica cada bloque de la salida.</p>")),
],

"s4": [
 ("Detección", box("interp", "Cómo leer los contrastes de normalidad",
   "<ul><li><strong>Hipótesis:</strong> H₀ = «los residuos son normales».</li>"
   "<li>p-valor <strong>mayor</strong> que 0,05 → no se rechaza H₀: no hay evidencia contra la normalidad (lo que buscamos).</li>"
   "<li>p-valor <strong>menor</strong> que 0,05 → se rechaza la normalidad.</li>"
   "<li>Con pocas observaciones (como las 20 del ejemplo) los contrastes tienen poca capacidad para detectar problemas: apóyate también en el gráfico.</li></ul>"
   "<p><strong>Gráfico Q-Q:</strong> si los residuos son normales, los puntos caen sobre la línea roja. "
   "Si los extremos se separan de la línea hay colas pesadas; si forman una curva, hay asimetría; un punto muy alejado puede ser un <em>outlier</em>.</p>")),
 ("Ejemplo", box("practica", "Pasos para resolver el ejemplo (sin código)",
   "<p>El archivo <code>data3-11.txt</code> tiene dos columnas, <code>SALARY</code> y <code>YEARS</code>, separadas por espacios y con nombres en la primera fila "
   "(se lee con <code>read.table(..., header = TRUE)</code>).</p>"
   "<ol><li>Estima el modelo con <code>lm()</code> y guarda los residuos con <code>residuals()</code>.</li>"
   "<li>Aplica los contrastes y el gráfico Q-Q de la sección «Detección» a esos residuos.</li>"
   "<li>Repite la estimación tomando <code>log()</code> de la variable explicada.</li>"
   "<li>Vuelve a contrastar la normalidad y compara los p-valores y los gráficos antes y después.</li></ol>")),
 ("Distribución en el muestreo", box("idea", "Por qué importa esta sección",
   "<p>Si las perturbaciones son normales, β̂ también lo es y su media es β (<em>insesgado</em>). "
   "Esto es lo que permite usar las distribuciones t, F y χ² en los contrastes y en los intervalos de las Sesiones 3 y 5.</p>")),
],

"s5": [
 ("Contrastes de hipótesis lineales", box("practica", "Cómo construir R y r",
   "<ul><li><strong>Cada restricción es una fila</strong> de R y de r.</li>"
   "<li>Las <strong>columnas de R siguen el orden de los coeficientes</strong>, empezando por el término independiente: (β₁, β₂, β₃).</li>"
   "<li>Escribe en cada columna el número que multiplica a ese β en la restricción (0 si no aparece).</li>"
   "<li>r contiene lo que vale el lado derecho de cada restricción.</li></ul>"
   "<p>Intenta plantear tú R y r de las tres hipótesis del ejemplo y compáralos con las líneas <code>c(0, 1, 0)</code>, etc. del código de <code>glht()</code> más abajo.</p>")),
 ("Contrastes de hipótesis en R", box("interp", "Cómo leer la salida de linearHypothesis()",
   "<ul><li><code>Pr(&gt;F)</code> es el p-valor: si es menor que 0,05, se <strong>rechaza H₀</strong> (los datos no son compatibles con la restricción).</li>"
   "<li>Si es mayor, no hay evidencia para rechazar la restricción.</li>"
   "<li>Las filas <code>Res.Df</code> y <code>RSS</code> comparan el modelo con la restricción impuesta y el modelo libre.</li></ul>")),
 ("Intervalos de confianza", box("interp", "Cómo interpretar un intervalo de confianza",
   "<ul><li>Un IC al 95 % se interpreta así: si repitiéramos el muestreo muchas veces, el 95 % de los intervalos construidos contendría el verdadero β.</li>"
   "<li>Cuanto <strong>más ancho</strong>, más incertidumbre.</li>"
   "<li>Si el <strong>0 no está</strong> en el intervalo, el coeficiente es significativo a ese nivel.</li>"
   "<li>Aumentar el nivel de confianza (de 95 % a 99 %) ensancha el intervalo.</li></ul>")),
 ("Predicción", box("interp", "Intervalo para el valor medio frente a intervalo para un valor individual",
   T([["Valor esperado E(Y | x₀)","Dónde estará la media de Y para valores x₀","Más estrecho"],
      ["Valor individual Y₀","Dónde caerá una observación concreta con valores x₀","Más ancho (incluye además la variabilidad de la perturbación)"]],
     ["Intervalo para…","Qué responde","Anchura"]) +
   "<p>En <code>predict()</code> el argumento <code>interval</code> distingue ambos casos: <code>\"confidence\"</code> para el valor esperado y <code>\"prediction\"</code> para un valor individual. "
   "Predecir con valores de X muy alejados de los observados (extrapolar) es poco fiable.</p>")),
],

"s6": [
 ("Multicolinealidad exacta", box("interp", "Qué verás en R cuando hay multicolinealidad exacta",
   "<ul><li>Una variable es combinación lineal exacta de otras (por ejemplo, el peso en libras y el peso en kilogramos): R no puede separar sus efectos.</li>"
   "<li>En <code>summary(modelo)</code> aparece el aviso <em>«not defined because of singularities»</em> y el coeficiente de una de ellas sale <code>NA</code>.</li>"
   "<li>Lo mismo pasa con la <strong>trampa de las variables ficticias</strong>: incluir una dummy por cada categoría <em>y</em> el término constante. "
   "Se resuelve eliminando una dummy o quitando la constante (<code>-1</code>), como se hace en el ejemplo.</li></ul>")),
 ("Multicolinealidad aproximada", box("interp", "Síntomas de la multicolinealidad aproximada en summary()",
   "<ul><li>R² alto y <strong>F significativa</strong>, pero <strong>ninguna (o casi ninguna) t significativa</strong>.</li>"
   "<li>Errores estándar muy grandes y signos o tamaños de los coeficientes poco razonables económicamente.</li>"
   "<li>Los coeficientes cambian mucho al añadir o quitar variables o al perturbar ligeramente los datos (justo lo que hace el ejemplo de Wissel).</li></ul>")),
 ("Medidas de diagnóstico", box("interp", "Resumen de las medidas de diagnóstico",
   T([["Correlación simple (<code>cor</code>)","Esencial","Correlaciones altas entre pares de variables","No sirve con dicotómicas"],
      ["R² de regresiones auxiliares","Esencial","R² altos","No sirve con dicotómicas"],
      ["FIV (<code>vif</code>)","Esencial","FIV &gt; 10","No sirve con dicotómicas"],
      ["Número de condición (NC)","Esencial y no esencial","20–30 probable; &gt; 30 seguro","<code>kappa()</code> da el valor sin raíz cuadrada y sin longitud unidad"],
      ["Coeficiente de variación (CV)","No esencial","CV &lt; 0,1002506","—"]],
     ["Medida","Qué detecta","Cuándo preocupa","Limitación"]) +
   "<p>Idea para distinguir el tipo: calcula el NC <em>con</em> y <em>sin</em> término constante; si baja mucho al quitarlo, la constante está implicada (no esencial).</p>")),
 ("Paquete multiColl", box("practica", "Qué hacer con el resultado de multiCol(X)",
   "<p>La función diagnostica la multicolinealidad de forma automática. Contrasta cada medida que te devuelva con los umbrales de la tabla anterior y concluye: "
   "¿hay multicolinealidad?, ¿es esencial o no esencial?, ¿errática o sistemática? Después busca la solución de la sección 3 que corresponda.</p>")),
 ("3. Tratamiento de la multicolinealidad", box("interp", "Qué solución elegir según el diagnóstico",
   T([["Errática","Mejorar el diseño muestral: más observaciones y/o más variabilidad"],
      ["Sistemática no esencial","Centrar respecto a la media la variable causante (ejemplo de los helados)"],
      ["Sistemática esencial","Eliminar variable(s), usar información a priori (mínimos cuadrados restringidos) o métodos alternativos: cresta, alzada, ortogonal"]],
     ["Tipo de multicolinealidad","Solución"]))),
 ("Estimación cresta", box("idea", "Idea de la estimación cresta",
   "<ul><li>Con k = 0 se obtiene el estimador MCO; al aumentar k se reduce la varianza de los estimadores a cambio de introducir algo de sesgo.</li>"
   "<li>El valor de k se elige con algún criterio; en el ejemplo se busca el valor que minimiza el GCV.</li>"
   "<li>Los coeficientes cresta son más difíciles de interpretar y, después de aplicarla, hay que comprobar que la colinealidad se ha reducido.</li></ul>")),
 ("Estimación alzada", box("idea", "Idea de la estimación alzada",
   "<p>La colinealidad aparece porque dos variables son «geométricamente cercanas». La estimación alzada separa una de ellas de la otra "
   "(más cuanto mayor es λ), lo que reduce su correlación. El valor de λ es importante: por eso el ejemplo pide probar λ = 2, 3,5 y 10 y comparar.</p>")),
 ("Tarea", box("practica", "Pasos de la estimación ortogonal (sin código)",
   "<ol><li>Decide qué variable es más importante (x₁) y cuál menos (x₂).</li>"
   "<li>Estima la regresión auxiliar de x₂ sobre x₁ y guarda los residuos.</li>"
   "<li>Sustituye x₂ por esos residuos en el modelo original.</li>"
   "<li>Interpreta: el coeficiente de los residuos mide el efecto de la parte de x₂ no relacionada con x₁. Compara con el modelo inicial.</li></ol>")),
],

"p1": [
 ("Estimación del modelo", box("practica", "Antes de mirar los resultados",
   "<p>Piensa qué <strong>signo</strong> esperas para k y para A según la teoría de la función de producción. Después, compara con el signo estimado: "
   "¿coincide? Si no, ¿qué podría estar pasando?</p>")),
 ("Residuos y variable estimada", box("practica", "Ejercicios «a mano»",
   "<ul><li>El valor estimado es el que da la ecuación estimada al sustituir los valores de k y A de la primera fila de <code>datos</code>.</li>"
   "<li>El residuo es <em>observado − estimado</em>.</li>"
   "<li>Para comprobar tu cálculo, compáralo con <code>fitted(modelo1)[1]</code> y <code>resid(modelo1)[1]</code>.</li></ul>")),
 ("Importancia de una buena especificación", box("interp", "Qué buscar en los residuos",
   "<ul><li>Los residuos de un buen modelo parecen «ruido»: sin tendencia ni ciclos.</li>"
   "<li>Una forma sistemática (por ejemplo, una tendencia) sugiere que falta una variable relevante.</li>"
   "<li>Compara también los dos modelos: ¿cambia el coeficiente de k al quitar A? ¿y el R²?</li></ul>")),
],

"p2": [
 ("__start__", box("practica", "Antes de empezar: carga los datos",
   "<p>Esta práctica usa los mismos datos de Greene que la Práctica 1. Carga el archivo en una sesión nueva de R "
   "(con <code>greene8_3.xlsx</code> en tu carpeta de trabajo):</p>"
   "<pre class=\"codigo\"><code>library(readxl)\ndatos = read_excel('greene8_3.xlsx')</code></pre>"
   "<p><strong>Esta práctica es individual.</strong></p>")),
 ("Uso de variables dicotómicas", box("interp", "Cómo interpretar la dummy y las interacciones",
   "<ul><li><strong>Coeficiente de <code>guerra</code>:</strong> diferencia media en q entre años de guerra y de paz, manteniendo k y A constantes (cambia la ordenada).</li>"
   "<li><strong>Coeficientes de <code>k_guerra</code> y <code>A_guerra</code>:</strong> cuánto cambia el efecto de k (o de A) en los años de guerra.</li>"
   "<li>Efecto de k en paz = coeficiente de k. Efecto de k en guerra = coeficiente de k + coeficiente de k_guerra.</li>"
   "<li>Mira siempre el p-valor: ¿es la diferencia estadísticamente significativa?</li></ul>")),
 ("Ejercicio propuesto", box("practica", "Pista",
   "<p>Fíjate en los años que se indican en el enunciado (1917–1918 y 1941–1945) y cambia el vector de años que usa <code>ifelse()</code> al crear la variable. Después repite las estimaciones.</p>")),
],

"p3": [
 ("__start__", box("idea", "Qué vas a comparar",
   "<p>Se estima el mismo modelo con cuatro formas funcionales. Fíjate en que <strong>cambian las unidades</strong> en que se interpreta cada coeficiente: "
   "por eso cada especificación tiene su propia frase de interpretación.</p>")),
 ("__end__", box("interp", "Cuadro resumen para tus conclusiones",
   T([["Nivel-Nivel","GWh por cada euro más de renta","Diferencia en GWh entre PP y resto"],
      ["Log-Nivel","% aproximado por cada euro más de renta","% exacto = (e<sup>β̂₃</sup> − 1) × 100"],
      ["Nivel-Log","GWh por un 1 % más de renta","Diferencia en GWh entre PP y resto"],
      ["Log-Log","Elasticidad: % de cambio en el consumo por un 1 % más de renta","% exacto = (e<sup>β̂₃</sup> − 1) × 100"]],
     ["Modelo","β̂₂ (renta)","β̂₃ (dummy gobierno)"]) +
   "<p><strong>Para pensar:</strong> ¿cuál de las cuatro especificaciones te parece más razonable económicamente? "
   "Recuerda que el R² solo es comparable entre modelos con la <em>misma variable dependiente</em> (Nivel-Nivel con Nivel-Log; Log-Nivel con Log-Log).</p>")),
],

"p4": [
 ("PRIMERA PARTE", box("practica", "Qué se pide en cada apartado",
   T([["a","Mira las unidades y los estadísticos de <code>summary(datos)</code>: ¿en qué se mide cada variable? ¿Cuál es el rango?"],
      ["c","Interpreta cada coeficiente con sus unidades y «manteniendo el resto constante». GENDER es una dummy: su coeficiente es la diferencia media entre hombres y mujeres."],
      ["d","R² y R² corregido (Sesión 3)."],
      ["e","Contraste de significación global: estadístico F y su p-valor."],
      ["f","Contraste individual de GENDER: estadístico t y p-valor. ¿Qué indica el signo?"]],
     ["Apartado","Pista"]))),
 ("SEGUNDA PARTE", box("practica", "Cómo tratar una variable cualitativa con cuatro categorías",
   "<ul><li>La ocupación tiene 4 categorías, así que se usan <strong>3 dummies</strong> (CLERICAL, MAINT, CRAFTS). La categoría que no aparece, <strong>profesionales</strong>, es el grupo de referencia.</li>"
   "<li>Cada coeficiente se interpreta como la diferencia salarial respecto a los profesionales, a igualdad del resto.</li>"
   "<li>Para saber si «la ocupación» importa globalmente hay que contrastar <strong>a la vez</strong> que los tres coeficientes son cero (contraste F de restricciones, Sesión 5).</li>"
   "<li>Piensa qué ocurre cuando se omite una variable relevante (Sesión 4) al responder al apartado d.</li>"
   "<li>Para comparar modelos (apartado f) recuerda: R² corregido más alto, AIC y BIC más bajos.</li></ul>")),
 ("TERCERA PARTE", box("practica", "Cómo se interpreta la interacción GENDER × EXPER",
   "<ul><li>Efecto de un año más de experiencia en <strong>mujeres</strong> (GENDER = 0): el coeficiente de EXPER.</li>"
   "<li>Efecto en <strong>hombres</strong> (GENDER = 1): coeficiente de EXPER + coeficiente de INTERACCION.</li>"
   "<li>La hipótesis de los sindicatos se contrasta mirando la significación del coeficiente de INTERACCION.</li>"
   "<li>Aunque el modelo tenga una interacción (un producto de variables), sigue siendo <strong>lineal en los parámetros</strong>.</li></ul>")),
],
"caso": [
 ("__start__", box("practica", "Qué es este apartado",
   "<p>Esta guía describe el <strong>caso práctico de la entrega final</strong>: cómo elegir el tema, buscar datos, hacer el análisis econométrico y redactar el informe. "
   "Los criterios de evaluación y la fecha prevista están en la <a href='#s0pres'>Sesión 0 · Presentación</a>.</p>"
   "<p>Utiliza lo aprendido en las sesiones y prácticas: en la sección «Caso práctico» cada punto indica la función de R que puedes usar.</p>")),
 ("Caso práctico", box("practica", "Cómo organizar el trabajo",
   "<p>Un orden razonable: (1) descriptivos y gráficos → (2) correlaciones → (3) varios modelos con <code>lm()</code> → (4) comparar R², R² corregido, t y F → "
   "(5) elegir un modelo y analizar residuos y normalidad → (6) comprobar multicolinealidad. Guarda el código de cada paso para el anexo del informe.</p>"
   "<p>En el informe, cada tabla o gráfico necesita una <strong>frase de interpretación</strong>: qué muestra y qué concluyes (consulta los recuadros «Cómo interpretarlo»).</p>")),
],
}
