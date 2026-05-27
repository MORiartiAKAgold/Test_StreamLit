import streamlit as st
import json
import os
from datetime import datetime

# ── Configuración de página ─────────────────────────────────────────────────
st.set_page_config(
    page_title="Lista de Tareas",
    page_icon="✅",
    layout="centered",
)

# ── Persistencia en archivo JSON ────────────────────────────────────────────
TASKS_FILE = "tasks.json"

def load_tasks() -> list[dict]:
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_tasks(tasks: list[dict]) -> None:
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

# ── Estado de sesión ─────────────────────────────────────────────────────────
if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

# ── Helpers ──────────────────────────────────────────────────────────────────
def add_task(title: str, priority: str) -> None:
    task = {
        "id": int(datetime.now().timestamp() * 1000),
        "title": title.strip(),
        "priority": priority,
        "done": False,
        "created_at": datetime.now().strftime("%d/%m/%Y %H:%M"),
    }
    st.session_state.tasks.append(task)
    save_tasks(st.session_state.tasks)

def toggle_task(task_id: int) -> None:
    for t in st.session_state.tasks:
        if t["id"] == task_id:
            t["done"] = not t["done"]
            break
    save_tasks(st.session_state.tasks)

def delete_task(task_id: int) -> None:
    st.session_state.tasks = [t for t in st.session_state.tasks if t["id"] != task_id]
    save_tasks(st.session_state.tasks)

def clear_done() -> None:
    st.session_state.tasks = [t for t in st.session_state.tasks if not t["done"]]
    save_tasks(st.session_state.tasks)

# ── Estilos personalizados ───────────────────────────────────────────────────
PRIORITY_COLORS = {"🔴 Alta": "#ff4b4b", "🟡 Media": "#ffa500", "🟢 Baja": "#21c354"}

st.markdown(
    """
    <style>
    .task-card {
        border-radius: 10px;
        padding: 10px 16px;
        margin-bottom: 8px;
        background: #1e1e2e;
        border-left: 5px solid;
        color: #cdd6f4;
    }
    .task-done { opacity: 0.45; text-decoration: line-through; }
    .badge {
        display: inline-block;
        border-radius: 99px;
        padding: 2px 10px;
        font-size: 0.75rem;
        font-weight: 700;
        color: #fff;
    }
    .meta { font-size: 0.75rem; color: #a6adc8; margin-top: 4px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── UI Principal ─────────────────────────────────────────────────────────────
st.title("✅ Lista de Tareas")
st.caption("Organiza tu día de forma sencilla")

# Formulario de nueva tarea
with st.form("new_task_form", clear_on_submit=True):
    col1, col2, col3 = st.columns([5, 2, 1])
    with col1:
        new_title = st.text_input(
            "Nueva tarea",
            placeholder="Escribe una tarea…",
            label_visibility="collapsed",
        )
    with col2:
        priority = st.selectbox(
            "Prioridad",
            ["🔴 Alta", "🟡 Media", "🟢 Baja"],
            index=1,
            label_visibility="collapsed",
        )
    with col3:
        submitted = st.form_submit_button("➕", use_container_width=True)

    if submitted:
        if new_title.strip():
            add_task(new_title, priority)
            st.success("¡Tarea añadida!")
        else:
            st.warning("Escribe un nombre para la tarea.")

st.divider()

# Filtros y estadísticas
tasks = st.session_state.tasks
total = len(tasks)
done_count = sum(1 for t in tasks if t["done"])
pending_count = total - done_count

col_stat1, col_stat2, col_stat3 = st.columns(3)
col_stat1.metric("📋 Total", total)
col_stat2.metric("✅ Completadas", done_count)
col_stat3.metric("⏳ Pendientes", pending_count)

# Filtro de vista
filter_option = st.radio(
    "Ver:",
    ["Todas", "Pendientes", "Completadas"],
    horizontal=True,
    label_visibility="collapsed",
)

if filter_option == "Pendientes":
    visible = [t for t in tasks if not t["done"]]
elif filter_option == "Completadas":
    visible = [t for t in tasks if t["done"]]
else:
    visible = tasks

st.write(f"**{len(visible)} tarea(s)**")

# Ordenar por prioridad: Alta → Media → Baja
priority_order = {"🔴 Alta": 0, "🟡 Media": 1, "🟢 Baja": 2}
visible_sorted = sorted(visible, key=lambda t: (t["done"], priority_order.get(t["priority"], 9)))

# Lista de tareas
if not visible_sorted:
    st.info("¡Sin tareas por aquí! Añade una arriba 🎉")
else:
    for task in visible_sorted:
        color = PRIORITY_COLORS.get(task["priority"], "#888")
        done_class = "task-done" if task["done"] else ""
        badge_html = f'<span class="badge" style="background:{color};">{task["priority"]}</span>'

        # Tarjeta visual
        st.markdown(
            f"""
            <div class="task-card {done_class}" style="border-color:{color};">
                <div>{badge_html} &nbsp; <strong>{task['title']}</strong></div>
                <div class="meta">📅 {task['created_at']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Botones de acción
        btn_col1, btn_col2, _ = st.columns([2, 2, 8])
        label_toggle = "↩️ Deshacer" if task["done"] else "✅ Completar"
        with btn_col1:
            if st.button(label_toggle, key=f"toggle_{task['id']}", use_container_width=True):
                toggle_task(task["id"])
                st.rerun()
        with btn_col2:
            if st.button("🗑️ Eliminar", key=f"delete_{task['id']}", use_container_width=True):
                delete_task(task["id"])
                st.rerun()

# Botón para limpiar completadas
if done_count > 0:
    st.divider()
    if st.button(f"🧹 Eliminar {done_count} tarea(s) completada(s)", use_container_width=True):
        clear_done()
        st.rerun()
