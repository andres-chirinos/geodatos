---
type: "Dataset"
title: "import_shape_360_5947"
description: "Capa vectorial abt:import_shape_360_5947 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shape_360_5947"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shape_360_5947)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_360_5947/metadata.json"
    title: "Metadatos de abt:import_shape_360_5947 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_360_5947/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-18T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_shape_360_5947"
    alt_label:
      - "abt:import_shape_360_5947"
      - "geodatosbolivia_abt_geo_abt_import_shape_360_5947"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shape_360_5947/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12282
      sha256: "bac69c426da9f761bc6bf83e8fcb02c8d424ca0c55b890a5f17180f04faebb4a"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shape_360_5947/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6355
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_360_5947/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_360_5947/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_360_5947/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.349846, -17.537075, -65.339588, -17.526853]
---

# import_shape_360_5947

Capa vectorial abt:import_shape_360_5947 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_shape_360_5947`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_shape_360_5947`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shape_360_5947)[^archive]
- **Fecha de archivado:** `2026-11-18`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.349846, -17.537075, -65.339588, -17.526853]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_360_5947/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shape_360_5947) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shape_360_5947`).
[^metadata]: Metadatos de abt:import_shape_360_5947 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_360_5947/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_360_5947/datapackage.json`).
