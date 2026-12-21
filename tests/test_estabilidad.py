"""Arreglos de estabilidad en Render: pool de BD y scheduler único."""
import importlib
import subprocess
import sys
import textwrap


def test_produccion_prueba_conexiones_del_pool():
    from app.config import ProductionConfig
    opts = ProductionConfig.SQLALCHEMY_ENGINE_OPTIONS
    assert opts['pool_pre_ping'] is True
    assert opts['pool_recycle'] < 300


def test_scheduler_un_solo_proceso(tmp_path, monkeypatch):
    if sys.platform.startswith('win'):
        return
    candado = tmp_path / 'sched.lock'
    monkeypatch.setenv('SCHEDULER_LOCK_FILE', str(candado))
    import app.tasks.scheduler as sch
    sch = importlib.reload(sch)
    assert sch._tomar_candado() is True

    # Otro proceso no puede tomar el mismo candado mientras este viva
    codigo = textwrap.dedent(f"""
        import os
        os.environ['SCHEDULER_LOCK_FILE'] = {str(candado)!r}
        import app.tasks.scheduler as s
        print(s._tomar_candado())
    """)
    salida = subprocess.run([sys.executable, '-c', codigo],
                            capture_output=True, text=True, check=True)
    assert salida.stdout.strip().endswith('False')
