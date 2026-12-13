---
type: "Dataset"
title: "import_accccc_8145"
description: "Capa vectorial abt:import_accccc_8145 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_accccc_8145"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_accccc_8145)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_accccc_8145/metadata.json"
    title: "Metadatos de abt:import_accccc_8145 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_accccc_8145/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_accccc_8145"
    alt_label:
      - "abt:import_accccc_8145"
      - "geodatosbolivia_abt_geo_abt_import_accccc_8145"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_accccc_8145/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11114
      sha256: "24ab983595ce76ef3174700273d8352e9fe0dec47ee198cc11ed28da538284b9"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_accccc_8145/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2383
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_accccc_8145/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_accccc_8145/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_accccc_8145/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.146225, -16.677229, -65.137921, -16.676085]
---

# import_accccc_8145

Capa vectorial abt:import_accccc_8145 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_accccc_8145`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_accccc_8145`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_accccc_8145)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.146225, -16.677229, -65.137921, -16.676085]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_accccc_8145/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_accccc_8145) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_accccc_8145`).
[^metadata]: Metadatos de abt:import_accccc_8145 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_accccc_8145/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_accccc_8145/datapackage.json`).
