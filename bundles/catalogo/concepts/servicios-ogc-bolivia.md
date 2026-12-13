---
type: "Concept"
title: "Servicios OGC (WMS/WFS) de Bolivia"
description: "Ecosistema de servidores geoespaciales OGC monitoreados para el descubrimiento y extracción de capas."
tags:
  - "concept"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "fuente-repo"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json"
    title: "Directorio de geoservidores de Bolivia"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "generic"
  labels:
    pref_label:
      es: "Servicios OGC (WMS/WFS) de Bolivia"
    alt_label:
      - "GeoServers Bolivia"
      - "OWS Bolivia"
  relations:
    - predicate: "skos:broader"
      path: "/concepts/datos-geograficos-bolivia.md"
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
---

# Servicios OGC (WMS/WFS) de Bolivia

Comprende los endpoints OGC Web Map Service (WMS) y Web Feature Service (WFS) catalogados en `descubrir/directorio.json`, utilizados como fuente primaria para inventariar capas y descargar geometrías vectoriales.[^fuente-repo]

[^fuente-repo]: Directorio de geoservidores de Bolivia (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json`).
