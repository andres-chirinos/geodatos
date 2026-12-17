---
type: "Service"
title: "Geoportal Binacional de la Autoridad Binacional del Sistema Hídrico del Lago Titicaca, Río Desaguadero, Lago Poopó, Salar de Coipasa (ALT)"
description: "Servicio geográfico alt.geoportal (Geoportal Binacional de la Autoridad Binacional del Sistema Hídrico del Lago Titicaca, Río Desaguadero, Lago Poopó, Salar de Coipasa (ALT)) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://alt.dgsppp.com.bo/geoserver/ows"
    title: "Endpoint OGC OWS de alt.geoportal"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Geoportal Binacional de la Autoridad Binacional del Sistema Hídrico del Lago Titicaca, Río Desaguadero, Lago Poopó, Salar de Coipasa (ALT)"
    alt_label:
      - "alt.geoportal"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://alt.dgsppp.com.bo/geoserver/ows"
      publisher:
        name: "Geoportal Binacional de la Autoridad Binacional del Sistema Hídrico del Lago Titicaca, Río Desaguadero, Lago Poopó, Salar de Coipasa (ALT)"
---

# Geoportal Binacional de la Autoridad Binacional del Sistema Hídrico del Lago Titicaca, Río Desaguadero, Lago Poopó, Salar de Coipasa (ALT)

Servicio institucional identificado como `alt.geoportal` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://alt.dgsppp.com.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de alt.geoportal (`https://alt.dgsppp.com.bo/geoserver/ows`).
