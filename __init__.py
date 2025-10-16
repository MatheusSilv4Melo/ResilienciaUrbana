# -*- coding: utf-8 -*-

def classFactory(iface):
    """Load ResilienciaUrbana plugin class."""
    from .resUrb import ResilienciaUrbana
    return ResilienciaUrbana(iface)
