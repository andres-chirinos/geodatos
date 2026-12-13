---
type: "Service"
title: "Sistema de la Dirección General de Gestión y Desarrollo Forestal (DGF) del Ministerio de Medio Ambiente y Agua (MMAyA)"
description: "Servicio geográfico mmaya.dgf (Sistema de la Dirección General de Gestión y Desarrollo Forestal (DGF) del Ministerio de Medio Ambiente y Agua (MMAyA)) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://dgf.geo.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de mmaya.dgf"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema de la Dirección General de Gestión y Desarrollo Forestal (DGF) del Ministerio de Medio Ambiente y Agua (MMAyA)"
    alt_label:
      - "mmaya.dgf"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://dgf.geo.gob.bo/geoserver/ows"
      publisher:
        name: "Sistema de la Dirección General de Gestión y Desarrollo Forestal (DGF) del Ministerio de Medio Ambiente y Agua (MMAyA)"
---

# Sistema de la Dirección General de Gestión y Desarrollo Forestal (DGF) del Ministerio de Medio Ambiente y Agua (MMAyA)

Servicio institucional identificado como `mmaya.dgf` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://dgf.geo.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de mmaya.dgf (`https://dgf.geo.gob.bo/geoserver/ows`).
