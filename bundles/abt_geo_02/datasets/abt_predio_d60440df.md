---
type: "Dataset"
title: "predio_d60440df"
description: "Capa vectorial abt:predio_d60440df de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_d60440df"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_d60440df)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d60440df/metadata.json"
    title: "Metadatos de abt:predio_d60440df en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d60440df/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_d60440df"
    alt_label:
      - "abt:predio_d60440df"
      - "geodatosbolivia_abt_geo_abt_predio_d60440df"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_d60440df/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11324
      sha256: "2cca92aefd3a8320a88e15101faf156510f8619e94dec3b43ceb22deb70d6754"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_d60440df/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20351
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d60440df/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d60440df/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.829796, -17.505217, -66.810944, -17.48057]
---

# predio_d60440df

Capa vectorial abt:predio_d60440df de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_d60440df`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_d60440df`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_d60440df)[^archive]
- **Fecha de archivado:** `2026-12-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.829796, -17.505217, -66.810944, -17.48057]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d60440df/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_d60440df) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_d60440df`).
[^metadata]: Metadatos de abt:predio_d60440df en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d60440df/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d60440df/datapackage.json`).
