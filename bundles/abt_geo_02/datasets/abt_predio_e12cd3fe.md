---
type: "Dataset"
title: "predio_e12cd3fe"
description: "Capa vectorial abt:predio_e12cd3fe de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_e12cd3fe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_e12cd3fe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e12cd3fe/metadata.json"
    title: "Metadatos de abt:predio_e12cd3fe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e12cd3fe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_e12cd3fe"
    alt_label:
      - "abt:predio_e12cd3fe"
      - "geodatosbolivia_abt_geo_abt_predio_e12cd3fe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_e12cd3fe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5352
      sha256: "19e2cf53113f60d0155a7933a2cbd81c3ddb520f901ad066e5ae4a4e7418b2b4"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_e12cd3fe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3528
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e12cd3fe/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e12cd3fe/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e12cd3fe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.895011, -17.280561, -65.892094, -17.278191]
---

# predio_e12cd3fe

Capa vectorial abt:predio_e12cd3fe de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_e12cd3fe`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_e12cd3fe`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_e12cd3fe)[^archive]
- **Fecha de archivado:** `2026-12-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.895011, -17.280561, -65.892094, -17.278191]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e12cd3fe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_e12cd3fe) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_e12cd3fe`).
[^metadata]: Metadatos de abt:predio_e12cd3fe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e12cd3fe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_e12cd3fe/datapackage.json`).
