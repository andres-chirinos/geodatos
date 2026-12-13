---
type: "Dataset"
title: "predio_49bf5733"
description: "Capa vectorial abt:predio_49bf5733 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_49bf5733"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_49bf5733)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_49bf5733/metadata.json"
    title: "Metadatos de abt:predio_49bf5733 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_49bf5733/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_49bf5733"
    alt_label:
      - "abt:predio_49bf5733"
      - "geodatosbolivia_abt_geo_abt_predio_49bf5733"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_49bf5733/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30130
      sha256: "294ecee4e4affe92815b9246e7de6769481ed693f1d8941ccaee5a93d37d2439"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_49bf5733/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 71519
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_49bf5733/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_49bf5733/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_49bf5733/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.890773, -17.420992, -65.862194, -17.401853]
---

# predio_49bf5733

Capa vectorial abt:predio_49bf5733 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_49bf5733`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_49bf5733`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_49bf5733)[^archive]
- **Fecha de archivado:** `2026-11-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.890773, -17.420992, -65.862194, -17.401853]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_49bf5733/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_49bf5733) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_49bf5733`).
[^metadata]: Metadatos de abt:predio_49bf5733 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_49bf5733/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_49bf5733/datapackage.json`).
