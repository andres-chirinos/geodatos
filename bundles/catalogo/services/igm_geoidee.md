---
type: "Service"
title: "Catálogo GEO-IDEE del Instituto Geográfico Militar (IGM)"
description: "Servicio geográfico igm.geoidee (Catálogo GEO-IDEE del Instituto Geográfico Militar (IGM)) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
  - "wfs"
  - "wms"
sources:
  - id: "directorio"
    resource: "/classifications/geoservidores_bolivia.csv"
    title: "Directorio de geoservidores de Bolivia"
  - id: "ows"
    resource: "https://geoidee.igmbolivia.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de igm.geoidee"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Catálogo GEO-IDEE del Instituto Geográfico Militar (IGM)"
    alt_label:
      - "igm.geoidee"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://geoidee.igmbolivia.gob.bo/geoserver/ows"
      publisher:
        name: "Catálogo GEO-IDEE del Instituto Geográfico Militar (IGM)"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://geoidee.igmbolivia.gob.bo/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://geoidee.igmbolivia.gob.bo/geoserver/ows?service=WMS&request=GetCapabilities"
---

# Catálogo GEO-IDEE del Instituto Geográfico Militar (IGM)

Servicio institucional identificado como `igm.geoidee` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geoidee.igmbolivia.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de igm.geoidee (`https://geoidee.igmbolivia.gob.bo/geoserver/ows`).
