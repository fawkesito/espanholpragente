import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Español para hablantes de portugués · Módulo 1",
    layout="centered"
)

st.title("🇪🇸 Español para hablantes de portugués")
st.subheader("Módulo 1 · Artículos")

st.caption("Curso de español para hablantes de portugués")

# ---------------- THEORY ----------------
with st.expander("📘 Teoría · Artículos en español", expanded=True):
    st.markdown(
        """
### Artículos definidos

En español, los **artículos definidos** son:

- **el, la, los, las**

Se usan para referirse a sustantivos **conocidos, específicos o ya mencionados**.

**Ejemplo:**

- *Me gustan **los** carros.*

---

### Artículos indefinidos

En español, los **artículos indefinidos** son:

- **un, una, unos, unas**

Se usan para referirse a sustantivos **no específicos o nuevos en el discurso**.

**Ejemplo:**

- *Tengo **una** amiga muy linda.*

---

### Artículos definidos y nombres geográficos

En portugués es común usar artículos definidos con nombres geográficos:

- *a Ásia, a África, o Canadá, o Egito*

En español **esto no es lo habitual**.  
Los nombres de continentes y países **no llevan artículo** en el español estándar:

- *Asia, África, Canadá, Egipto*

Por eso:

- ✔️ **Yo vengo de Canadá.**  
- ❌ *Yo vengo del Canadá.*

---

### Ciudades

Algunas ciudades llevan artículo definido en portugués:

- *o Rio de Janeiro, o Porto, o Cairo*

En español, **los nombres de ciudades no llevan artículo**:

- ✔️ **Vivo en Río de Janeiro.**  
- ❌ *Vivo en el Río de Janeiro.*
"""
    )

with st.expander("📘 Teoría · Contracciones", expanded=False):
    st.markdown(
        """
### Contracciones con artículos

En portugués, las preposiciones **de, em, a, por** se contraen obligatoriamente con artículos definidos.

En español, las **únicas contracciones obligatorias** son:

- **de + el → del**
- **a + el → al**

**Ejemplo:**

- ✔️ **Vengo del supermercado.**  
- ❌ *Vengo de el supermercado.*
"""
    )

st.divider()

# ---------------- ACTIVITY 1 ----------------
st.subheader("🧠 Actividad 1 · Detección de interferencia")

activity_1 = [
    {
        "sentence": "Vengo del Brasil.",
        "correct": False,
        "explanation": "Interferencia del portugués: en español estándar no se usa artículo con nombres de países."
    },
    {
        "sentence": "Vivo en São Paulo.",
        "correct": True,
        "explanation": "Correcto: los nombres de ciudades no llevan artículo en español estándar."
    },
    {
        "sentence": "Entré al cine.",
        "correct": True,
        "explanation": "Correcto: a + el se contrae obligatoriamente en al."
    },
    {
        "sentence": "Salí de el hospital.",
        "correct": False,
        "explanation": "Incorrecto: de + el debe contraerse en del."
    },
]

for i, item in enumerate(activity_1):
    st.markdown(f"**Frase {i+1}:** {item['sentence']}")

    answer = st.radio(
        "¿Es correcta en español estándar?",
        ["Sí", "No"],
        key=f"act1_{i}",
        horizontal=True
    )

    if st.button("Comprobar", key=f"check1_{i}"):

        if answer == "Sí" and item["correct"]:
            user_correct = True
        elif answer == "No" and not item["correct"]:
            user_correct = True
        else:
            user_correct = False

        if user_correct:
            st.success("✅ Correcto")
        else:
            st.error("❌ Incorrecto")

        st.info(item["explanation"])

    st.divider()

# ---------------- ACTIVITY 2 ----------------
st.subheader("✍️ Actividad 2 · Elige la forma correcta")

question_2 = {
    "prompt": "Elige la forma correcta en español estándar:",
    "options": [
        "Llegué del México.",
        "Llegué de México.",
        "Llegué de el México."
    ],
    "answer": 1,
    "explanation": "En español estándar no se usa artículo con nombres de países."
}

choice = st.radio(
    question_2["prompt"],
    question_2["options"],
    key="act2"
)

if st.button("Comprobar", key="check2"):
    if question_2["options"].index(choice) == question_2["answer"]:
        st.success("✅ Correcto")
    else:
        st.error("❌ Incorrecto")
    st.info(question_2["explanation"])

st.divider()

# ---------------- ACTIVITY 3 ----------------
st.subheader("🔧 Actividad 3 · Completa la frase")

st.markdown("Completa la frase correctamente:")

user_fill = st.selectbox(
    "Voy ___ banco.",
    ["a", "a el", "al"],
    key="act3"
)

if st.button("Comprobar", key="check3"):
    if user_fill == "al":
        st.success("✅ Correcto")
        st.info("En español, a + el se contrae obligatoriamente en **al**.")
    else:
        st.error("❌ Incorrecto")
        st.info("La forma correcta es **al** (a + el).")

st.divider()

# ---------------- FOOTER ----------------
st.caption(
    "Módulo 1 – Español para hablantes de portugués"
)
