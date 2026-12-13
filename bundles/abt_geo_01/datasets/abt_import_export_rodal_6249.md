---
type: "Dataset"
title: "import_export_rodal_6249"
description: "Capa vectorial abt:import_export_rodal_6249 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_export_rodal_6249"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_export_rodal_6249)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6249/metadata.json"
    title: "Metadatos de abt:import_export_rodal_6249 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6249/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-20T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_export_rodal_6249"
    alt_label:
      - "abt:import_export_rodal_6249"
      - "geodatosbolivia_abt_geo_abt_import_export_rodal_6249"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_export_rodal_6249/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7117
      sha256: "33d8c0ec5eb7f73202dbb7d62e1521ea72d6c5ad64cf4a49f4b4c5e7ff6362fe"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_export_rodal_6249/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1585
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6249/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6249/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6249/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.619911, -17.834357, -65.617084, -17.831885]
---

# import_export_rodal_6249

Capa vectorial abt:import_export_rodal_6249 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_export_rodal_6249`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_export_rodal_6249`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_export_rodal_6249)[^archive]
- **Fecha de archivado:** `2026-11-20`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.619911, -17.834357, -65.617084, -17.831885]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6249/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_export_rodal_6249) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_export_rodal_6249`).
[^metadata]: Metadatos de abt:import_export_rodal_6249 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6249/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_export_rodal_6249/datapackage.json`).
