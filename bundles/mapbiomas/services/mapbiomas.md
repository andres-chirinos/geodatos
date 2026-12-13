---
type: "Service"
title: "MapBiomas"
description: "Servicio geográfico mapbiomas (MapBiomas) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "directorio"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json"
    title: "Directorio de geoservidores de Bolivia (descubrir/directorio.json)"
  - id: "ows"
    resource: "https://shared-geoserver.mapbiomas.org/geoserver/ows"
    title: "Endpoint OGC OWS de mapbiomas"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-10T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "MapBiomas"
    alt_label:
      - "mapbiomas"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/servicios-ogc-bolivia"
    - predicate: "skos:exactMatch"
      ref: "geodatos:catalogo/services/mapbiomas"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/catalog.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
---

# MapBiomas

Servicio institucional identificado como `mapbiomas` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://shared-geoserver.mapbiomas.org/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 223.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (descubrir/directorio.json) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json`).
[^ows]: Endpoint OGC OWS de mapbiomas (`https://shared-geoserver.mapbiomas.org/geoserver/ows`).
