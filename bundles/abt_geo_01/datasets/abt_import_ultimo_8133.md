---
type: "Dataset"
title: "import_ultimo_8133"
description: "Capa vectorial abt:import_ultimo_8133 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_ultimo_8133"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_ultimo_8133)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_ultimo_8133/metadata.json"
    title: "Metadatos de abt:import_ultimo_8133 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_ultimo_8133/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_ultimo_8133"
    alt_label:
      - "abt:import_ultimo_8133"
      - "geodatosbolivia_abt_geo_abt_import_ultimo_8133"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_ultimo_8133/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9997
      sha256: "3fd0623a64382b4397b529b72d91bc686b9a90b60d7a65f11fdc91fb2c1dd881"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_ultimo_8133/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2237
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_ultimo_8133/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_ultimo_8133/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_ultimo_8133/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.143386, -16.676177, -65.137805, -16.673657]
---

# import_ultimo_8133

Capa vectorial abt:import_ultimo_8133 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_ultimo_8133`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_ultimo_8133`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_ultimo_8133)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.143386, -16.676177, -65.137805, -16.673657]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_ultimo_8133/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_ultimo_8133) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_ultimo_8133`).
[^metadata]: Metadatos de abt:import_ultimo_8133 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_ultimo_8133/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_ultimo_8133/datapackage.json`).
