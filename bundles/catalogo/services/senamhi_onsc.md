---
type: "Service"
title: "Observatorio Nacional de Servicios Climáticos (ONSC) del Servicio Nacional de Meteorología e Hidrología (Senamhi)"
description: "Servicio geográfico senamhi.onsc (Observatorio Nacional de Servicios Climáticos (ONSC) del Servicio Nacional de Meteorología e Hidrología (Senamhi)) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://onsc.senamhi.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de senamhi.onsc"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Observatorio Nacional de Servicios Climáticos (ONSC) del Servicio Nacional de Meteorología e Hidrología (Senamhi)"
    alt_label:
      - "senamhi.onsc"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://onsc.senamhi.gob.bo/geoserver/ows"
      publisher:
        name: "Observatorio Nacional de Servicios Climáticos (ONSC) del Servicio Nacional de Meteorología e Hidrología (Senamhi)"
---

# Observatorio Nacional de Servicios Climáticos (ONSC) del Servicio Nacional de Meteorología e Hidrología (Senamhi)

Servicio institucional identificado como `senamhi.onsc` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://onsc.senamhi.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de senamhi.onsc (`https://onsc.senamhi.gob.bo/geoserver/ows`).
