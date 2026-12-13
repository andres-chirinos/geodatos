---
type: "Dataset"
title: "import_plantacion_7065"
description: "Capa vectorial abt:import_plantacion_7065 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plantacion_7065"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_plantacion_7065)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_7065/metadata.json"
    title: "Metadatos de abt:import_plantacion_7065 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_7065/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_plantacion_7065"
    alt_label:
      - "abt:import_plantacion_7065"
      - "geodatosbolivia_abt_geo_abt_import_plantacion_7065"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_plantacion_7065/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9955
      sha256: "b5e505609e59ef7a5b4bdcb6798aa633a49e1c62408d1a7327c6e3a7b737e62a"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_plantacion_7065/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1990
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_7065/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_7065/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_7065/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.357887, -16.801713, -65.357049, -16.800761]
---

# import_plantacion_7065

Capa vectorial abt:import_plantacion_7065 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_plantacion_7065`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_plantacion_7065`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plantacion_7065)[^archive]
- **Fecha de archivado:** `2026-11-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.357887, -16.801713, -65.357049, -16.800761]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_7065/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_plantacion_7065) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_plantacion_7065`).
[^metadata]: Metadatos de abt:import_plantacion_7065 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_7065/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_plantacion_7065/datapackage.json`).
