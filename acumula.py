import fdb
import json
import os
import csv

archivo_serv = "ventas_cliente.csv"

def captura():
    capturas = []
    try:
        # ========================================
        # Leer configuración desde JSON
        # ========================================
        with open("config.json", "r") as f:
            config = json.load(f)
        
        db_cfg = config["database"]

        # ========================================
        # Conectar a la base de datos Firebird
        # ========================================
        #print("Intentando conectar a la base de datos...")
        con = fdb.connect(
            dsn=db_cfg["dsn"],       # ruta + servidor
            user=db_cfg["user"],     # usuario
            password=db_cfg["password"], # contraseña
            charset=db_cfg["charset"]    # codificación
        )
        print("✅ Conexión exitosa a Firebird")

        # ========================================
        # Inicia cursor SQL
        # ========================================
        cur = con.cursor()

        # Captura turno ==========================
        cur.execute(
            "SELECT FIRST 1 idturno FROM turnos ORDER BY idturno DESC" ) #WHERE cerrada= 1
        fila_turno = cur.fetchone()
        ult_idturno = fila_turno[0]
        #ult_turnobase = fila_turno[1] para BO

        """#series_nd = []
        #cur.execute("SELECT * FROM SERIESALBARAN")
        #series = cur.fetchall()
        #for fila in series:
        #    idcontador = fila[0]
        #    series_nd.append(idcontador)"""

        # Captura venta ==========================
        cur.execute(
            "SELECT adic.referencia1, sa.serie, v.numalbaran, v.idventa  FROM ventas v LEFT JOIN seriesalbaran sa on v.idseriealbaran = sa.idcontador LEFT JOIN datosadicionalestpventa adic on adic.idventa = v.idventa WHERE CHAR_LENGTH(adic.referencia1)=8 and v.idturno = ?", (ult_idturno,))         #usar placeholders (?) para pasar los valores
        despachos = []
        ventas_turno = cur.fetchall()

        for vent in ventas_turno:
            despachos.append(vent)
            v_dni = vent[0]
            v_serie = vent[1]
            v_numalbaran = str(vent[2]).zfill(5)    #para rellenar el numero entero con Cero's hasta 5 números
            v_idventa = vent[3]
            # Captura importe de nd ==============
            cur.execute(
                "EXECUTE PROCEDURE TOTALVENTA(?)",(v_idventa,))
            totalventa = cur.fetchone()
            importe = totalventa[0] if totalventa else 0
            capturas.append((v_dni, v_serie, v_numalbaran, importe, ult_idturno ))

        print(v_dni)
        print(f"{despachos} serie: {v_serie}-{v_numalbaran}")
        print(importe)

    except Exception as e:
        print(f"⚠️ Falló conexion, Revisa BD:\n {e}")

    con.close()
    return capturas
    

def ptos_detalle(capturas):
    if not os.path.exists(archivo_serv):                                         #si NO existe "archivo"...
        with open(archivo_serv, "w", newline="", encoding="utf-8") as f:         #newline="" evita lineas vacias
            writer = csv.writer(f)
            writer.writerow(["dni", "nota_despacho", "importe", "turno"]) 
    else:
        with open(archivo_serv, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            for fila in capturas:
                v_dni, v_serie, v_numalbaran, importe, ult_turnobase = fila
                writer.writerow([v_dni, (f"{v_serie}-{v_numalbaran}"), importe, ult_turnobase])


if __name__ == "__main__":                                                  #solo se ejecuta la funcion "def registro()" solo si el .py se ejecuta directamente
    #while True:
    capturas = captura()
    ptos_detalle(capturas)
