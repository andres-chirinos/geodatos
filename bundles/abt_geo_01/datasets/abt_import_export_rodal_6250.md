---
type: "Dataset"
title: "import_export_rodal_6250"
description: "Capa vectorial abt:import_export_rodal_6250 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_export_rodal_6250"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_export_rodal_6250)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6250/metadata.json"
    title: "Metadatos de abt:import_export_rodal_6250 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6250/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-20T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_export_rodal_6250"
    alt_label:
      - "abt:import_export_rodal_6250"
      - "geodatosbolivia_abt_geo_abt_import_export_rodal_6250"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_export_rodal_6250/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7723
      sha256: "b3dc69aebef3c7a7bb9c1c8ddb964b5435a33da969162be2343fdbcf0ce95199"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_export_rodal_6250/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1693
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6250/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6250/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6250/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.619911, -17.834357, -65.617084, -17.831885]
---

# import_export_rodal_6250

Capa vectorial abt:import_export_rodal_6250 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_export_rodal_6250`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_export_rodal_6250`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_export_rodal_6250)[^archive]
- **Fecha de archivado:** `2026-11-20`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.619911, -17.834357, -65.617084, -17.831885]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6250/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_export_rodal_6250) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_export_rodal_6250`).
[^metadata]: Metadatos de abt:import_export_rodal_6250 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6250/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6250/datapackage.json`).
