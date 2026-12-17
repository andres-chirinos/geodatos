---
type: "Service"
title: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
description: "Servicio geográfico iniaf.geo (GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://geoserver.iniaf.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de iniaf.geo"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    alt_label:
      - "iniaf.geo"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
    - predicate: "skos:related"
      ref: "geodatos:iniaf_geo/"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/catalog.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
---

# GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal

Servicio institucional identificado como `iniaf.geo` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geoserver.iniaf.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 31.
- **Bundles hermanos:** `geodatos:iniaf_geo/`.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de iniaf.geo (`https://geoserver.iniaf.gob.bo/geoserver/ows`).
