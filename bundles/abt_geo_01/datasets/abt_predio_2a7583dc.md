---
type: "Dataset"
title: "predio_2a7583dc"
description: "Capa vectorial abt:predio_2a7583dc de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2a7583dc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_2a7583dc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2a7583dc/metadata.json"
    title: "Metadatos de abt:predio_2a7583dc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2a7583dc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_2a7583dc"
    alt_label:
      - "abt:predio_2a7583dc"
      - "geodatosbolivia_abt_geo_abt_predio_2a7583dc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_2a7583dc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4268
      sha256: "02bf165ebe4488019e1f616b963c68e38d1a016a65a897d4502a4cdbf86b8a12"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_2a7583dc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6247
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2a7583dc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2a7583dc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2a7583dc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.982957, -17.723233, -64.975151, -17.71583]
---

# predio_2a7583dc

Capa vectorial abt:predio_2a7583dc de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_2a7583dc`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_2a7583dc`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2a7583dc)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.982957, -17.723233, -64.975151, -17.71583]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2a7583dc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_2a7583dc) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2a7583dc`).
[^metadata]: Metadatos de abt:predio_2a7583dc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2a7583dc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2a7583dc/datapackage.json`).
