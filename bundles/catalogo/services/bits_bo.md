---
type: "Service"
title: "GeoServer de la consultora Bits.bo"
description: "Servicio geográfico bits.bo (GeoServer de la consultora Bits.bo) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
  - "wfs"
sources:
  - id: "directorio"
    resource: "/classifications/geoservidores_bolivia.csv"
    title: "Directorio de geoservidores de Bolivia"
  - id: "ows"
    resource: "https://geoserver.bits.bo/geoserver/ows"
    title: "Endpoint OGC OWS de bits.bo"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "GeoServer de la consultora Bits.bo"
    alt_label:
      - "bits.bo"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://geoserver.bits.bo/geoserver/ows"
      publisher:
        name: "GeoServer de la consultora Bits.bo"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://geoserver.bits.bo/geoserver/ows?service=WFS&request=GetCapabilities"
---

# GeoServer de la consultora Bits.bo

Servicio institucional identificado como `bits.bo` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geoserver.bits.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de bits.bo (`https://geoserver.bits.bo/geoserver/ows`).
