---
type: "Dataset"
title: "import_plantacion_6398"
description: "Capa vectorial abt:import_plantacion_6398 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plantacion_6398"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_plantacion_6398)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6398/metadata.json"
    title: "Metadatos de abt:import_plantacion_6398 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6398/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-22T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_plantacion_6398"
    alt_label:
      - "abt:import_plantacion_6398"
      - "geodatosbolivia_abt_geo_abt_import_plantacion_6398"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_plantacion_6398/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5750
      sha256: "d62005162a356194a9f720a9c23bd7e20f18187f4b44ad9b4786c57f5f0d3890"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_plantacion_6398/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1290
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6398/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6398/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6398/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.374942, -16.932572, -65.373759, -16.931184]
---

# import_plantacion_6398

Capa vectorial abt:import_plantacion_6398 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_plantacion_6398`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_plantacion_6398`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plantacion_6398)[^archive]
- **Fecha de archivado:** `2026-11-22`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.374942, -16.932572, -65.373759, -16.931184]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6398/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_plantacion_6398) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plantacion_6398`).
[^metadata]: Metadatos de abt:import_plantacion_6398 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6398/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_6398/datapackage.json`).
