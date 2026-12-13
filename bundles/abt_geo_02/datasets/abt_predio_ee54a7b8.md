---
type: "Dataset"
title: "predio_ee54a7b8"
description: "Capa vectorial abt:predio_ee54a7b8 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ee54a7b8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_ee54a7b8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ee54a7b8/metadata.json"
    title: "Metadatos de abt:predio_ee54a7b8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ee54a7b8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_ee54a7b8"
    alt_label:
      - "abt:predio_ee54a7b8"
      - "geodatosbolivia_abt_geo_abt_predio_ee54a7b8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_ee54a7b8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23104
      sha256: "88e230c0b6628402581b1e30bbdd43bbedda96946b0d40a630674d5a277f09f8"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_ee54a7b8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48730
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ee54a7b8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ee54a7b8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ee54a7b8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.851605, -17.351883, -65.838079, -17.339984]
---

# predio_ee54a7b8

Capa vectorial abt:predio_ee54a7b8 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_ee54a7b8`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_ee54a7b8`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ee54a7b8)[^archive]
- **Fecha de archivado:** `2026-12-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.851605, -17.351883, -65.838079, -17.339984]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ee54a7b8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_ee54a7b8) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ee54a7b8`).
[^metadata]: Metadatos de abt:predio_ee54a7b8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ee54a7b8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ee54a7b8/datapackage.json`).
