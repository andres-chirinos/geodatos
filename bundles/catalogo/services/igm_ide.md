---
type: "Service"
title: "Catálogo de la Infraestructura de Datos Espaciales (IDE) del Instituto Geográfico Militar (IGM)"
description: "Servicio geográfico igm.ide (Catálogo de la Infraestructura de Datos Espaciales (IDE) del Instituto Geográfico Militar (IGM)) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://ide.igmbolivia.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de igm.ide"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Catálogo de la Infraestructura de Datos Espaciales (IDE) del Instituto Geográfico Militar (IGM)"
    alt_label:
      - "igm.ide"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://ide.igmbolivia.gob.bo/geoserver/ows"
      publisher:
        name: "Catálogo de la Infraestructura de Datos Espaciales (IDE) del Instituto Geográfico Militar (IGM)"
---

# Catálogo de la Infraestructura de Datos Espaciales (IDE) del Instituto Geográfico Militar (IGM)

Servicio institucional identificado como `igm.ide` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://ide.igmbolivia.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de igm.ide (`https://ide.igmbolivia.gob.bo/geoserver/ows`).
