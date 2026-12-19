---
type: "Service"
title: "Instituto de Investigaciones Geograficas (IIGEO) de la Universidad Mayor de San Andrés (UMSA)"
description: "Servicio geográfico umsa.iigeo (Instituto de Investigaciones Geograficas (IIGEO) de la Universidad Mayor de San Andrés (UMSA)) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://geonodeiigeo.umsa.bo/geoserver/ows"
    title: "Endpoint OGC OWS de umsa.iigeo"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Instituto de Investigaciones Geograficas (IIGEO) de la Universidad Mayor de San Andrés (UMSA)"
    alt_label:
      - "umsa.iigeo"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://geonodeiigeo.umsa.bo/geoserver/ows"
      publisher:
        name: "Instituto de Investigaciones Geograficas (IIGEO) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://geonodeiigeo.umsa.bo/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://geonodeiigeo.umsa.bo/geoserver/ows?service=WMS&request=GetCapabilities"
---

# Instituto de Investigaciones Geograficas (IIGEO) de la Universidad Mayor de San Andrés (UMSA)

Servicio institucional identificado como `umsa.iigeo` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geonodeiigeo.umsa.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de umsa.iigeo (`https://geonodeiigeo.umsa.bo/geoserver/ows`).
