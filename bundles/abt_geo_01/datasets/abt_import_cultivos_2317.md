---
type: "Dataset"
title: "import_cultivos_2317"
description: "Capa vectorial abt:import_cultivos_2317 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_cultivos_2317"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_cultivos_2317)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_2317/metadata.json"
    title: "Metadatos de abt:import_cultivos_2317 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_2317/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-26T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_cultivos_2317"
    alt_label:
      - "abt:import_cultivos_2317"
      - "geodatosbolivia_abt_geo_abt_import_cultivos_2317"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_cultivos_2317/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5950
      sha256: "82f26d44da9cff144e59ad7db64c5ec65b4ae64ba6ddb26f0e6c52d389fec959"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_cultivos_2317/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1315
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_cultivos_2317/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16752
      sha256: "7e1a2a0d2c69918f00a9ee0db6e1be5ad8d033b8d607654a538a2605e81253a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_2317/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_2317/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_2317/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.727345, -17.740397, -62.722985, -17.732056]
---

# import_cultivos_2317

Capa vectorial abt:import_cultivos_2317 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_cultivos_2317`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_cultivos_2317`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_cultivos_2317)[^archive]
- **Fecha de archivado:** `2026-08-26`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-62.727345, -17.740397, -62.722985, -17.732056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_2317/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_cultivos_2317) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_cultivos_2317`).
[^metadata]: Metadatos de abt:import_cultivos_2317 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_2317/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_cultivos_2317/datapackage.json`).
