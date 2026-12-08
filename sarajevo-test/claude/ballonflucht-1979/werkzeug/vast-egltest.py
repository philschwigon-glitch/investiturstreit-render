"""Prueft, ob moderngl ueber EGL einen Kontext bekommt, und nennt den Renderer (fuer werkzeug/vast-diagnose.sh)."""
import faulthandler
faulthandler.enable()
import moderngl
c = moderngl.create_standalone_context(backend="egl")
print("OK", c.info["GL_RENDERER"], "|", c.info["GL_VERSION"], flush=True)
