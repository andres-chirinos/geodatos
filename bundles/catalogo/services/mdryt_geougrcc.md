---
type: "Service"
title: "Geovisor para Unidades de Gestión de Riesgo al Cambio Climático del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
description: "Servicio geográfico mdryt.geougrcc (Geovisor para Unidades de Gestión de Riesgo al Cambio Climático del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)) registrado en el catálogo geodatos de Bolivia."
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
    resource: "http://geougrcc.observatorioagro.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de mdryt.geougrcc"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Geovisor para Unidades de Gestión de Riesgo al Cambio Climático del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    alt_label:
      - "mdryt.geougrcc"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "http://geougrcc.observatorioagro.gob.bo/geoserver/ows"
      publisher:
        name: "Geovisor para Unidades de Gestión de Riesgo al Cambio Climático del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
---

# Geovisor para Unidades de Gestión de Riesgo al Cambio Climático del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)

Servicio institucional identificado como `mdryt.geougrcc` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `http://geougrcc.observatorioagro.gob.bo/geoserver/ows` (HTTP (sin descriptor data-service Layer 2 por requerir HTTPS))[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de mdryt.geougrcc (`http://geougrcc.observatorioagro.gob.bo/geoserver/ows`).
