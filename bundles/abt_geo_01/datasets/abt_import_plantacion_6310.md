---
type: "Dataset"
title: "import_plantacion_6310"
description: "Capa vectorial abt:import_plantacion_6310 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plantacion_6310"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_plantacion_6310)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6310/metadata.json"
    title: "Metadatos de abt:import_plantacion_6310 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6310/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_plantacion_6310"
    alt_label:
      - "abt:import_plantacion_6310"
      - "geodatosbolivia_abt_geo_abt_import_plantacion_6310"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_plantacion_6310/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10469
      sha256: "6ccfa3f0d08d0b6457c30eddf75820715065b4b0bd58a12d7bf26c6475a5781b"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_plantacion_6310/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26479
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6310/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6310/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6310/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.845291, -17.114223, -64.840746, -17.111986]
---

# import_plantacion_6310

Capa vectorial abt:import_plantacion_6310 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_plantacion_6310`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_plantacion_6310`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plantacion_6310)[^archive]
- **Fecha de archivado:** `2026-11-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-64.845291, -17.114223, -64.840746, -17.111986]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6310/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_plantacion_6310) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plantacion_6310`).
[^metadata]: Metadatos de abt:import_plantacion_6310 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6310/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6310/datapackage.json`).
