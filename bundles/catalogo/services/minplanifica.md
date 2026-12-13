---
type: "Service"
title: "Geoserver del Ministerio de Planificación del Desarollo"
description: "Servicio geográfico minplanifica (Geoserver del Ministerio de Planificación del Desarollo) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://geoserver.planificacion.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de minplanifica"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Geoserver del Ministerio de Planificación del Desarollo"
    alt_label:
      - "minplanifica"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
    - predicate: "skos:related"
      ref: "geodatos:minplanifica_01/"
    - predicate: "skos:related"
      ref: "geodatos:minplanifica_02/"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/catalog.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
---

# Geoserver del Ministerio de Planificación del Desarollo

Servicio institucional identificado como `minplanifica` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geoserver.planificacion.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 580.
- **Bundles hermanos:** `geodatos:minplanifica_01/`, `geodatos:minplanifica_02/`.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de minplanifica (`https://geoserver.planificacion.gob.bo/geoserver/ows`).
