---
type: "Dataset"
title: "predio_6449b14d"
description: "Capa vectorial abt:predio_6449b14d de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_6449b14d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_6449b14d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6449b14d/metadata.json"
    title: "Metadatos de abt:predio_6449b14d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6449b14d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_6449b14d"
    alt_label:
      - "abt:predio_6449b14d"
      - "geodatosbolivia_abt_geo_abt_predio_6449b14d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_6449b14d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5488
      sha256: "97340a53d79c158a6c4d1839d61cd742f750b13bf13ff7a79704b74da5bca3d6"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_6449b14d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3978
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6449b14d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6449b14d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6449b14d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.388326, -18.97102, -65.381606, -18.966999]
---

# predio_6449b14d

Capa vectorial abt:predio_6449b14d de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_6449b14d`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_6449b14d`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_6449b14d)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.388326, -18.97102, -65.381606, -18.966999]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6449b14d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_6449b14d) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_6449b14d`).
[^metadata]: Metadatos de abt:predio_6449b14d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6449b14d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6449b14d/datapackage.json`).
