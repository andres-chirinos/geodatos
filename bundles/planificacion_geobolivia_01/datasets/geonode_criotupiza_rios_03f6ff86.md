---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza - ríos Bolivia"
description: "Información geoespacial de la ubicación y la información relevante de los ríos principales en el marco del Plan Director de la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego del Ministerio de Medio Ambiente y Agua, ha febrero del 2019."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_rios_03f6ff86"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_rios_03f6ff86)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_rios_03f6ff86/metadata.json"
    title: "Metadatos de geonode:criotupiza_rios_03f6ff86 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_rios_03f6ff86/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza - ríos Bolivia"
    alt_label:
      - "geonode:criotupiza_rios_03f6ff86"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_rios_03f6ff86"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_rios_03f6ff86/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 36158
      sha256: "1f07df9bd298ec5dddb0d437ade16ad66cd1d06f54f99c2c64dd06fabc8240a1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_rios_03f6ff86/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 89264
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_rios_03f6ff86/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36551
      sha256: "af040959581294b0ec3e571bdf481eddaad53efaf27b31c33b2a45298130bff6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_rios_03f6ff86/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_rios_03f6ff86/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_rios_03f6ff86/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.152027, -21.51836, -65.6982, -21.17345]
---

# Plan Director Cuenca Río Tupiza - ríos Bolivia

Información geoespacial de la ubicación y la información relevante de los ríos principales en el marco del Plan Director de la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego del Ministerio de Medio Ambiente y Agua, ha febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criotupiza_rios_03f6ff86`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_rios_03f6ff86`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_rios_03f6ff86)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-66.152027, -21.51836, -65.6982, -21.17345]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_rios_03f6ff86/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_rios_03f6ff86) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_rios_03f6ff86`).
[^metadata]: Metadatos de geonode:criotupiza_rios_03f6ff86 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_rios_03f6ff86/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_rios_03f6ff86/datapackage.json`).
