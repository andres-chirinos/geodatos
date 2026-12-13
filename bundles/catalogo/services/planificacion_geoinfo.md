---
type: "Service"
title: "Sistema GeoInfo del Ministerio de Planificación"
description: "Servicio geográfico planificacion.geoinfo (Sistema GeoInfo del Ministerio de Planificación) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://geoinfo.planificacion.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de planificacion.geoinfo"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema GeoInfo del Ministerio de Planificación"
    alt_label:
      - "planificacion.geoinfo"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
    - predicate: "skos:related"
      ref: "geodatos:planificacion_geoinfo_01/"
    - predicate: "skos:related"
      ref: "geodatos:planificacion_geoinfo_02/"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/catalog.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
---

# Sistema GeoInfo del Ministerio de Planificación

Servicio institucional identificado como `planificacion.geoinfo` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geoinfo.planificacion.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 609.
- **Bundles hermanos:** `geodatos:planificacion_geoinfo_01/`, `geodatos:planificacion_geoinfo_02/`.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de planificacion.geoinfo (`https://geoinfo.planificacion.gob.bo/geoserver/ows`).
