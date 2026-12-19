---
type: "Service"
title: "GeoBolivia en Presidencia"
description: "Servicio geográfico presidencia.geobolivia (GeoBolivia en Presidencia) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
  - "wfs"
  - "wms"
sources:
  - id: "directorio"
    resource: "/classifications/geoservidores_bolivia.csv"
    title: "Directorio de geoservidores de Bolivia"
  - id: "ows"
    resource: "https://geobolivia.presidencia.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de presidencia.geobolivia"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "GeoBolivia en Presidencia"
    alt_label:
      - "presidencia.geobolivia"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
    - predicate: "skos:related"
      ref: "geodatos:presidencia_geobolivia_01/"
    - predicate: "skos:related"
      ref: "geodatos:presidencia_geobolivia_02/"
    - predicate: "skos:related"
      ref: "geodatos:presidencia_geobolivia_03/"
    - predicate: "skos:related"
      ref: "geodatos:presidencia_geobolivia_04/"
    - predicate: "skos:related"
      ref: "geodatos:presidencia_geobolivia_05/"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/catalog.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://geobolivia.presidencia.gob.bo/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://geobolivia.presidencia.gob.bo/geoserver/ows?service=WMS&request=GetCapabilities"
---

# GeoBolivia en Presidencia

Servicio institucional identificado como `presidencia.geobolivia` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geobolivia.presidencia.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 1934.
- **Bundles hermanos:** `geodatos:presidencia_geobolivia_01/`, `geodatos:presidencia_geobolivia_02/`, `geodatos:presidencia_geobolivia_03/`, `geodatos:presidencia_geobolivia_04/`, `geodatos:presidencia_geobolivia_05/`.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de presidencia.geobolivia (`https://geobolivia.presidencia.gob.bo/geoserver/ows`).
