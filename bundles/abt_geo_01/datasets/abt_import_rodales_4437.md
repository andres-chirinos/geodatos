---
type: "Dataset"
title: "import_rodales_4437"
description: "Capa vectorial abt:import_rodales_4437 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_4437"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_4437)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4437/metadata.json"
    title: "Metadatos de abt:import_rodales_4437 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4437/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodales_4437"
    alt_label:
      - "abt:import_rodales_4437"
      - "geodatosbolivia_abt_geo_abt_import_rodales_4437"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_4437/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9216
      sha256: "2916864e6dc8187f26df873bcd13015f5fc8f01be44f5e6a2d2d277beb703500"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_4437/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6912
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_4437/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17802
      sha256: "dcdc17b6e75d32e0a231b7759b0904bd6d63d86a776b5c2961052b3bd836e81e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4437/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4437/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4437/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.548572, -22.237794, -64.544121, -22.235943]
---

# import_rodales_4437

Capa vectorial abt:import_rodales_4437 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodales_4437`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodales_4437`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_4437)[^archive]
- **Fecha de archivado:** `2026-10-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.548572, -22.237794, -64.544121, -22.235943]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4437/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_4437) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_4437`).
[^metadata]: Metadatos de abt:import_rodales_4437 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4437/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_4437/datapackage.json`).
