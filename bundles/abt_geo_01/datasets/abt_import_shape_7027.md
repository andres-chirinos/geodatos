---
type: "Dataset"
title: "import_shape_7027"
description: "Capa vectorial abt:import_shape_7027 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shape_7027"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shape_7027)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_7027/metadata.json"
    title: "Metadatos de abt:import_shape_7027 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_7027/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_shape_7027"
    alt_label:
      - "abt:import_shape_7027"
      - "geodatosbolivia_abt_geo_abt_import_shape_7027"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shape_7027/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5097
      sha256: "174104d8f28bb70aa8639b79c40acd45e5bc45620528d0f38dba73ffd00a1b24"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shape_7027/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1131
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_7027/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_7027/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_7027/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.540568, -16.593265, -65.536052, -16.589472]
---

# import_shape_7027

Capa vectorial abt:import_shape_7027 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_shape_7027`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_shape_7027`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shape_7027)[^archive]
- **Fecha de archivado:** `2026-11-28`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.540568, -16.593265, -65.536052, -16.589472]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_7027/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shape_7027) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shape_7027`).
[^metadata]: Metadatos de abt:import_shape_7027 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_7027/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_7027/datapackage.json`).
