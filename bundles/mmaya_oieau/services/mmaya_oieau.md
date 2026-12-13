---
type: "Service"
title: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
description: "Servicio geográfico mmaya.oieau (Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
  - "wfs"
  - "wms"
sources:
  - id: "directorio"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json"
    title: "Directorio de geoservidores de Bolivia (descubrir/directorio.json)"
  - id: "ows"
    resource: "https://www.oieau-wiss.org/geoserver/ows"
    title: "Endpoint OGC OWS de mmaya.oieau"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-10T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    alt_label:
      - "mmaya.oieau"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/servicios-ogc-bolivia"
    - predicate: "skos:exactMatch"
      ref: "geodatos:catalogo/services/mmaya_oieau"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/catalog.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://www.oieau-wiss.org/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://www.oieau-wiss.org/geoserver/ows?service=WMS&request=GetCapabilities"
---

# Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)

Servicio institucional identificado como `mmaya.oieau` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://www.oieau-wiss.org/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 190.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (descubrir/directorio.json) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json`).
[^ows]: Endpoint OGC OWS de mmaya.oieau (`https://www.oieau-wiss.org/geoserver/ows`).
