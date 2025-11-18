# Count Error Thread

Este proyecto contiene un script Python que demuestra el uso de hilos y semáforos para contar cuántas líneas de un fichero contienen la palabra clave `[ERROR]`.

Archivos:

- `count_error_thread.py`: script principal. Genera un fichero grande (`large_log.txt`) con más de 50.000 líneas y lanza un hilo secundario que cuenta las líneas que contienen `[ERROR]` mientras el hilo principal sigue respondiendo a un menú.

Cómo usar en Windows PowerShell:

1. Abrir PowerShell y situarse en la carpeta del proyecto:

```powershell
cd "d:\Cyn\Programacion\Práctica 3"
```

2. (Opcional) Generar el fichero grande y ejecutar en modo automático (no interactivo):

```powershell
python .\count_error_thread.py --generate --auto
```

3. Ejecutar en modo interactivo (generará el fichero si no existe):

```powershell
python .\count_error_thread.py
```

Notas:

- El hilo secundario usa `threading.Semaphore` para proteger el acceso a la variable compartida `counter`.
- `time.sleep()` en el hilo simula procesamiento lento.
- El fichero generado se llama `large_log.txt` y se guarda en la misma carpeta que el script.
