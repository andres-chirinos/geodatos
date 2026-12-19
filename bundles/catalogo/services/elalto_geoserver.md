---
type: "Service"
title: "Geoserver del Gobierno Autónomo Municipal de El Alto"
description: "Servicio geográfico elalto.geoserver (Geoserver del Gobierno Autónomo Municipal de El Alto) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://geoserver.elalto.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de elalto.geoserver"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Geoserver del Gobierno Autónomo Municipal de El Alto"
    alt_label:
      - "elalto.geoserver"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://geoserver.elalto.gob.bo/geoserver/ows"
      publisher:
        name: "Geoserver del Gobierno Autónomo Municipal de El Alto"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://geoserver.elalto.gob.bo/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://geoserver.elalto.gob.bo/geoserver/ows?service=WMS&request=GetCapabilities"
---

# Geoserver del Gobierno Autónomo Municipal de El Alto

Servicio institucional identificado como `elalto.geoserver` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geoserver.elalto.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de elalto.geoserver (`https://geoserver.elalto.gob.bo/geoserver/ows`).
