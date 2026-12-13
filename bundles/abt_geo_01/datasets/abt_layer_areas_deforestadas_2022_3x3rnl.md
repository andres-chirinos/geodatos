---
type: "Dataset"
title: "layer_areas_deforestadas_2022_3x3rnl"
description: "Capa vectorial abt:layer_areas_deforestadas_2022_3x3rnl de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2022_3x3rnl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2022_3x3rnl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2022_3x3rnl/metadata.json"
    title: "Metadatos de abt:layer_areas_deforestadas_2022_3x3rnl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2022_3x3rnl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_deforestadas_2022_3x3rnl"
    alt_label:
      - "abt:layer_areas_deforestadas_2022_3x3rnl"
      - "geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2022_3x3rnl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2022_3x3rnl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15861537
      sha256: "2c2cc6fc510ffe44d7e33abd69df973b15f4228367ebe94c788a05db442ebaa7"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2022_3x3rnl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41851943
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2022_3x3rnl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2887153
      sha256: "9d8b988f0e06bb211f2b4442681a3b83ab8340f0fd8d43489f55d828e28f8686"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2022_3x3rnl/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2022_3x3rnl/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2022_3x3rnl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567527, -22.498685, -57.603035, -9.775663]
---

# layer_areas_deforestadas_2022_3x3rnl

Capa vectorial abt:layer_areas_deforestadas_2022_3x3rnl de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_areas_deforestadas_2022_3x3rnl`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2022_3x3rnl`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2022_3x3rnl)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 373
- **Extensión WGS84:** `[-69.567527, -22.498685, -57.603035, -9.775663]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2022_3x3rnl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2022_3x3rnl) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2022_3x3rnl`).
[^metadata]: Metadatos de abt:layer_areas_deforestadas_2022_3x3rnl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2022_3x3rnl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2022_3x3rnl/datapackage.json`).
