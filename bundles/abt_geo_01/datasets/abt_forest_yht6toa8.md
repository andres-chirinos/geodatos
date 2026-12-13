---
type: "Dataset"
title: "forest_yht6toa8"
description: "Capa vectorial abt:forest_yht6toa8 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_forest_yht6toa8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_forest_yht6toa8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_yht6toa8/metadata.json"
    title: "Metadatos de abt:forest_yht6toa8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_yht6toa8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-26T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "forest_yht6toa8"
    alt_label:
      - "abt:forest_yht6toa8"
      - "geodatosbolivia_abt_geo_abt_forest_yht6toa8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_forest_yht6toa8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2639
      sha256: "378731f80d8b80f745b44b3f0459828248a9ab14b4b055042b7cef80e360196c"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_forest_yht6toa8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1010
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_forest_yht6toa8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17056
      sha256: "e6faf8fdc3ebabdcdb321cb2fb92fcd68ff6e736dab3a3182fc132b031263aec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_yht6toa8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_yht6toa8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_yht6toa8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.727534, -17.747316, -62.71537, -17.728233]
---

# forest_yht6toa8

Capa vectorial abt:forest_yht6toa8 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:forest_yht6toa8`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_forest_yht6toa8`](https://archive.org/details/geodatosbolivia_abt_geo_abt_forest_yht6toa8)[^archive]
- **Fecha de archivado:** `2026-08-26`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-62.727534, -17.747316, -62.71537, -17.728233]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_yht6toa8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_forest_yht6toa8) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_forest_yht6toa8`).
[^metadata]: Metadatos de abt:forest_yht6toa8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_yht6toa8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_yht6toa8/datapackage.json`).
