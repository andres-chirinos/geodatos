---
type: "Service"
title: "Sistema GeoAtlas del Servicio de Encausamiento de Aguas y Regularización del Río Piraí (SEARPI)"
description: "Servicio geográfico searpi.geoatlas (Sistema GeoAtlas del Servicio de Encausamiento de Aguas y Regularización del Río Piraí (SEARPI)) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://geoatlas.searpi.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de searpi.geoatlas"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema GeoAtlas del Servicio de Encausamiento de Aguas y Regularización del Río Piraí (SEARPI)"
    alt_label:
      - "searpi.geoatlas"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://geoatlas.searpi.gob.bo/geoserver/ows"
      publisher:
        name: "Sistema GeoAtlas del Servicio de Encausamiento de Aguas y Regularización del Río Piraí (SEARPI)"
---

# Sistema GeoAtlas del Servicio de Encausamiento de Aguas y Regularización del Río Piraí (SEARPI)

Servicio institucional identificado como `searpi.geoatlas` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geoatlas.searpi.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de searpi.geoatlas (`https://geoatlas.searpi.gob.bo/geoserver/ows`).
