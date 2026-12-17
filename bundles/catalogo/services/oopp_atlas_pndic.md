---
type: "Service"
title: "Atlas de indicadores urbanos de la Política Nacional de Desarrollo Integral de Ciudades (PNDIC) alojado por el Ministerio de Obras Públicas, Servicios y Vivienda"
description: "Servicio geográfico oopp.atlas_pndic (Atlas de indicadores urbanos de la Política Nacional de Desarrollo Integral de Ciudades (PNDIC) alojado por el Ministerio de Obras Públicas, Servicios y Vivienda) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://mapasurbanos.oopp.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de oopp.atlas_pndic"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Atlas de indicadores urbanos de la Política Nacional de Desarrollo Integral de Ciudades (PNDIC) alojado por el Ministerio de Obras Públicas, Servicios y Vivienda"
    alt_label:
      - "oopp.atlas_pndic"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "https://mapasurbanos.oopp.gob.bo/geoserver/ows"
      publisher:
        name: "Atlas de indicadores urbanos de la Política Nacional de Desarrollo Integral de Ciudades (PNDIC) alojado por el Ministerio de Obras Públicas, Servicios y Vivienda"
---

# Atlas de indicadores urbanos de la Política Nacional de Desarrollo Integral de Ciudades (PNDIC) alojado por el Ministerio de Obras Públicas, Servicios y Vivienda

Servicio institucional identificado como `oopp.atlas_pndic` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://mapasurbanos.oopp.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de oopp.atlas_pndic (`https://mapasurbanos.oopp.gob.bo/geoserver/ows`).
