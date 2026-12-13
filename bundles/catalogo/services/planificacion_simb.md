---
type: "Service"
title: "Sistema de Información y Monitoreo de Bosques del Ministerio de Planificación"
description: "Servicio geográfico planificacion.simb (Sistema de Información y Monitoreo de Bosques del Ministerio de Planificación) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://simb-geo.planificacion.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de planificacion.simb"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema de Información y Monitoreo de Bosques del Ministerio de Planificación"
    alt_label:
      - "planificacion.simb"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://simb-geo.planificacion.gob.bo/geoserver/ows"
      publisher:
        name: "Sistema de Información y Monitoreo de Bosques del Ministerio de Planificación"
---

# Sistema de Información y Monitoreo de Bosques del Ministerio de Planificación

Servicio institucional identificado como `planificacion.simb` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://simb-geo.planificacion.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de planificacion.simb (`https://simb-geo.planificacion.gob.bo/geoserver/ows`).
