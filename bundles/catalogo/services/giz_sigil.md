---
type: "Service"
title: "Sistema de información hídrico ambiental implementado por la Cooperación Alemana"
description: "Servicio geográfico giz.sigil (Sistema de información hídrico ambiental implementado por la Cooperación Alemana) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "directorio"
    resource: "/classifications/geoservidores_bolivia.csv"
    title: "Directorio de geoservidores de Bolivia"
  - id: "ows"
    resource: "https://rotariaweb.net/geoserver/ows"
    title: "Endpoint OGC OWS de giz.sigil"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema de información hídrico ambiental implementado por la Cooperación Alemana"
    alt_label:
      - "giz.sigil"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://rotariaweb.net/geoserver/ows"
      publisher:
        name: "Sistema de información hídrico ambiental implementado por la Cooperación Alemana"
---

# Sistema de información hídrico ambiental implementado por la Cooperación Alemana

Servicio institucional identificado como `giz.sigil` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://rotariaweb.net/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de giz.sigil (`https://rotariaweb.net/geoserver/ows`).
