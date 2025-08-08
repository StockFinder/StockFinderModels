import importlib
import pkgutil

# Importa dinámicamente todos los módulos en este paquete excepto base.py
package_name = __name__
for _, module_name, is_pkg in pkgutil.iter_modules(__path__):
    if not is_pkg and module_name not in ("base", "__init__"):
        importlib.import_module(f"{package_name}.{module_name}")
