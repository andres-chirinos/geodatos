---
type: "Service"
title: "Sistema GeoAgro del Instituto Nacional de Estadística"
description: "Servicio geográfico ine.geoagro (Sistema GeoAgro del Instituto Nacional de Estadística) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://geoagro.ine.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de ine.geoagro"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema GeoAgro del Instituto Nacional de Estadística"
    alt_label:
      - "ine.geoagro"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://geoagro.ine.gob.bo/geoserver/ows"
      publisher:
        name: "Sistema GeoAgro del Instituto Nacional de Estadística"
---

# Sistema GeoAgro del Instituto Nacional de Estadística

Servicio institucional identificado como `ine.geoagro` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geoagro.ine.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de ine.geoagro (`https://geoagro.ine.gob.bo/geoserver/ows`).
