---
type: "Dataset"
title: "import_vacas_rodal_5910"
description: "Capa vectorial abt:import_vacas_rodal_5910 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_vacas_rodal_5910"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_vacas_rodal_5910)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_vacas_rodal_5910/metadata.json"
    title: "Metadatos de abt:import_vacas_rodal_5910 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_vacas_rodal_5910/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-17T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_vacas_rodal_5910"
    alt_label:
      - "abt:import_vacas_rodal_5910"
      - "geodatosbolivia_abt_geo_abt_import_vacas_rodal_5910"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_vacas_rodal_5910/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6794
      sha256: "6d17bec83db72f507b66b4b4cd1b930e927015821e0a7b5925f70a75ba69fc08"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_vacas_rodal_5910/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1678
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_vacas_rodal_5910/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_vacas_rodal_5910/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_vacas_rodal_5910/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.592946, -17.562166, -65.590292, -17.558354]
---

# import_vacas_rodal_5910

Capa vectorial abt:import_vacas_rodal_5910 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_vacas_rodal_5910`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_vacas_rodal_5910`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_vacas_rodal_5910)[^archive]
- **Fecha de archivado:** `2026-11-17`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.592946, -17.562166, -65.590292, -17.558354]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_vacas_rodal_5910/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_vacas_rodal_5910) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_vacas_rodal_5910`).
[^metadata]: Metadatos de abt:import_vacas_rodal_5910 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_vacas_rodal_5910/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_vacas_rodal_5910/datapackage.json`).
