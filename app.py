import flet as ft
import sqlite3
import sys

def main(page: ft.Page):
    
    page.title = "Usuarios"
    page.bgcolor = ft.Colors.LIGHT_BLUE_100
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    
    conn = sqlite3.connect("datos.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            correo TEXT,
            edad INTEGER,
            telefono TEXT,
            direccion TEXT
        )
    """)
    conn.commit()

    
    id_usuario = ft.TextField(label="ID", width=250, read_only=True)
    nombre = ft.TextField(label="Nombre", autofocus=True, width=250)
    correo = ft.TextField(label="Correo", width=250)
    edad = ft.TextField(label="Edad", width=250)
    telefono = ft.TextField(label="Teléfono", width=250)
    direccion = ft.TextField(label="Dirección", width=250)

    resultado = ft.Text(size=14, weight="bold")

    lista_datos = ft.Container(
        content=ft.Column(scroll=ft.ScrollMode.AUTO),
        height=200,
        width=400,
        bgcolor=ft.Colors.WHITE,
        border_radius=10,
        padding=5
    )

    
    def limpiar(e=None):
        id_usuario.value = ""
        nombre.value = ""
        correo.value = ""
        edad.value = ""
        telefono.value = ""
        direccion.value = ""
        resultado.value = ""
        page.update()

    def consultar(e=None):
        lista_datos.content.controls.clear()
        cursor.execute("SELECT * FROM usuarios")
        registros = cursor.fetchall()
        for id_, nom, cor, ed, tel, direc in registros:
            def seleccionar(ev, id_=id_, nom=nom, cor=cor, ed=ed, tel=tel, direc=direc):
                id_usuario.value = str(id_)
                nombre.value = nom
                correo.value = cor
                edad.value = str(ed)
                telefono.value = tel
                direccion.value = direc
                resultado.value = f"Seleccionado ID: {id_}"
                resultado.color = "blue"
                page.update()

            lista_datos.content.controls.append(
                ft.ListTile(
                    title=ft.Text(f"{nom} ({ed})"),
                    subtitle=ft.Text(f"{cor} | {tel}"),
                    on_click=seleccionar
                )
            )
        page.update()

    def guardar(e):
        if not nombre.value or not correo.value or not edad.value:
            resultado.value = " Campos obligatorios"
            resultado.color = "red"
        elif not edad.value.isdigit():
            resultado.value = " Edad inválida"
            resultado.color = "red"
        else:
            cursor.execute(
                "INSERT INTO usuarios (nombre, correo, edad, telefono, direccion) VALUES (?, ?, ?, ?, ?)",
                (nombre.value, correo.value, edad.value, telefono.value, direccion.value)
            )
            conn.commit()
            resultado.value = " Registro guardado"
            resultado.color = "green"
            limpiar()
            consultar()
        page.update()

    def actualizar(e):
        if not id_usuario.value:
            resultado.value = " Selecciona un registro"
            resultado.color = "red"
        else:
            cursor.execute(
                "UPDATE usuarios SET nombre=?, correo=?, edad=?, telefono=?, direccion=? WHERE id=?",
                (nombre.value, correo.value, edad.value, telefono.value, direccion.value, id_usuario.value)
            )
            conn.commit()
            resultado.value = " Registro actualizado"
            resultado.color = "blue"
            consultar()
        page.update()

    def eliminar(e):
        if not id_usuario.value:
            resultado.value = " Selecciona un registro"
            resultado.color = "red"
            return
        cursor.execute("DELETE FROM usuarios WHERE id=?", (id_usuario.value,))
        conn.commit()
        limpiar()
        consultar()
        resultado.value = " Registro eliminado"
        resultado.color = "red"
        page.update()

    def salir(e):
        conn.close()
        sys.exit()

    
    fila1 = ft.Row([
        ft.ElevatedButton("Guardar", on_click=guardar, bgcolor="green", color="white"),
        ft.ElevatedButton("Consultar", on_click=consultar, bgcolor="blue", color="white"),
        ft.ElevatedButton("Actualizar", on_click=actualizar, bgcolor="orange", color="white"),
    ], alignment=ft.MainAxisAlignment.CENTER)

    fila2 = ft.Row([
        ft.ElevatedButton("Eliminar", on_click=eliminar, bgcolor="red", color="white"),
        ft.ElevatedButton("Limpiar", on_click=limpiar, bgcolor="grey", color="white"),
        ft.ElevatedButton("Salir", on_click=salir, bgcolor="black", color="white"),
    ], alignment=ft.MainAxisAlignment.CENTER)

    
    page.add(
        ft.Container(
            content=ft.Column([
                ft.Text(" USUARIOS", size=22, weight="bold", color="black"),
                id_usuario, nombre, correo, edad, telefono, direccion,
                fila1, fila2,
                resultado,
                lista_datos
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10),
            padding=20,
            border_radius=15,
            bgcolor=ft.Colors.GREY_200,
            width=450
        )
    )

    consultar()

ft.app(target=main)
