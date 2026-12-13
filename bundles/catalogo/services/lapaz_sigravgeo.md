---
type: "Service"
title: "Atlas de riesgo del Gobierno Autónomo Municipal de La Paz"
description: "Servicio geográfico lapaz.sigravgeo (Atlas de riesgo del Gobierno Autónomo Municipal de La Paz) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://sigravgeo.lapaz.bo/geoserver/ows"
    title: "Endpoint OGC OWS de lapaz.sigravgeo"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Atlas de riesgo del Gobierno Autónomo Municipal de La Paz"
    alt_label:
      - "lapaz.sigravgeo"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://sigravgeo.lapaz.bo/geoserver/ows"
      publisher:
        name: "Atlas de riesgo del Gobierno Autónomo Municipal de La Paz"
---

# Atlas de riesgo del Gobierno Autónomo Municipal de La Paz

Servicio institucional identificado como `lapaz.sigravgeo` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://sigravgeo.lapaz.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de lapaz.sigravgeo (`https://sigravgeo.lapaz.bo/geoserver/ows`).
