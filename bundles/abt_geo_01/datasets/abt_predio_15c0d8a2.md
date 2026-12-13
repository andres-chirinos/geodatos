---
type: "Dataset"
title: "predio_15c0d8a2"
description: "Capa vectorial abt:predio_15c0d8a2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_15c0d8a2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_15c0d8a2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_15c0d8a2/metadata.json"
    title: "Metadatos de abt:predio_15c0d8a2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_15c0d8a2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_15c0d8a2"
    alt_label:
      - "abt:predio_15c0d8a2"
      - "geodatosbolivia_abt_geo_abt_predio_15c0d8a2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_15c0d8a2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6245
      sha256: "37cd86a3ffd9c092de3d6cd7b8b00283ed99b1e388949fb4e6bfc6390000877e"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_15c0d8a2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2611
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_15c0d8a2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_15c0d8a2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_15c0d8a2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.256518, -17.248058, -64.245304, -17.227316]
---

# predio_15c0d8a2

Capa vectorial abt:predio_15c0d8a2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_15c0d8a2`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_15c0d8a2`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_15c0d8a2)[^archive]
- **Fecha de archivado:** `2026-12-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.256518, -17.248058, -64.245304, -17.227316]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_15c0d8a2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_15c0d8a2) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_15c0d8a2`).
[^metadata]: Metadatos de abt:predio_15c0d8a2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_15c0d8a2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_15c0d8a2/datapackage.json`).
