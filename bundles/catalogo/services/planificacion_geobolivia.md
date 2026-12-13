---
type: "Service"
title: "GeoBolivia en Planificación"
description: "Servicio geográfico planificacion.geobolivia (GeoBolivia en Planificación) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://geonode.planificacion.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de planificacion.geobolivia"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "GeoBolivia en Planificación"
    alt_label:
      - "planificacion.geobolivia"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
    - predicate: "skos:related"
      ref: "geodatos:planificacion_geobolivia_01/"
    - predicate: "skos:related"
      ref: "geodatos:planificacion_geobolivia_02/"
    - predicate: "skos:related"
      ref: "geodatos:planificacion_geobolivia_03/"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/catalog.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
---

# GeoBolivia en Planificación

Servicio institucional identificado como `planificacion.geobolivia` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geonode.planificacion.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 1268.
- **Bundles hermanos:** `geodatos:planificacion_geobolivia_01/`, `geodatos:planificacion_geobolivia_02/`, `geodatos:planificacion_geobolivia_03/`.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de planificacion.geobolivia (`https://geonode.planificacion.gob.bo/geoserver/ows`).
