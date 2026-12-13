---
type: "Dataset"
title: "import_rodal360_6207"
description: "Capa vectorial abt:import_rodal360_6207 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal360_6207"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal360_6207)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal360_6207/metadata.json"
    title: "Metadatos de abt:import_rodal360_6207 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal360_6207/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-20T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodal360_6207"
    alt_label:
      - "abt:import_rodal360_6207"
      - "geodatosbolivia_abt_geo_abt_import_rodal360_6207"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal360_6207/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6875
      sha256: "88e4f2d6e61a01ef120a2786da7d1fd4282b15d824e5dd253763931c9f933e35"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal360_6207/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2850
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal360_6207/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal360_6207/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal360_6207/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.465004, -17.662994, -65.464424, -17.660816]
---

# import_rodal360_6207

Capa vectorial abt:import_rodal360_6207 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodal360_6207`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodal360_6207`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal360_6207)[^archive]
- **Fecha de archivado:** `2026-11-20`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.465004, -17.662994, -65.464424, -17.660816]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal360_6207/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal360_6207) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal360_6207`).
[^metadata]: Metadatos de abt:import_rodal360_6207 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal360_6207/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal360_6207/datapackage.json`).
