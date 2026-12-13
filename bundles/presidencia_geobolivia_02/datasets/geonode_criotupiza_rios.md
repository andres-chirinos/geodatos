---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza - Ríos, Bolivia"
description: "Muestra la ubicación y la información relevante de los ríos principales en el marco del Plan Director de la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_rios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_rios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_rios/metadata.json"
    title: "Metadatos de geonode:criotupiza_rios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_rios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza - Ríos, Bolivia"
    alt_label:
      - "geonode:criotupiza_rios"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_rios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_rios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48259
      sha256: "6802e6e84d542421b99a0886e682029fd39e3cf1918f4c355e93144fe4569b9b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_rios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 89173
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_rios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36551
      sha256: "af040959581294b0ec3e571bdf481eddaad53efaf27b31c33b2a45298130bff6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_rios/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_rios/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_rios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.152027, -21.51836, -65.6982, -21.17345]
---

# Plan Director Cuenca Río Tupiza - Ríos, Bolivia

Muestra la ubicación y la información relevante de los ríos principales en el marco del Plan Director de la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criotupiza_rios`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_rios`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_rios)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-66.152027, -21.51836, -65.6982, -21.17345]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_rios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_rios) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_rios`).
[^metadata]: Metadatos de geonode:criotupiza_rios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_rios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_rios/datapackage.json`).
