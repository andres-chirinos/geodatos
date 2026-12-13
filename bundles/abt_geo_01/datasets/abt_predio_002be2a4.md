---
type: "Dataset"
title: "predio_002be2a4"
description: "Capa vectorial abt:predio_002be2a4 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_002be2a4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_002be2a4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_002be2a4/metadata.json"
    title: "Metadatos de abt:predio_002be2a4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_002be2a4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_002be2a4"
    alt_label:
      - "abt:predio_002be2a4"
      - "geodatosbolivia_abt_geo_abt_predio_002be2a4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_002be2a4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8840
      sha256: "f56212549bd9aab1b1ce0acb17ae77525386698feac41ea6ce61891b00616256"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_002be2a4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13127
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_002be2a4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_002be2a4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.372635, -18.955967, -65.362434, -18.946899]
---

# predio_002be2a4

Capa vectorial abt:predio_002be2a4 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_002be2a4`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_002be2a4`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_002be2a4)[^archive]
- **Fecha de archivado:** `2026-12-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.372635, -18.955967, -65.362434, -18.946899]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_002be2a4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_002be2a4) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_002be2a4`).
[^metadata]: Metadatos de abt:predio_002be2a4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_002be2a4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_002be2a4/datapackage.json`).
