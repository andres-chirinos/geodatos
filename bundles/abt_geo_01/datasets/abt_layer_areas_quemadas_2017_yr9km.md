---
type: "Dataset"
title: "layer_areas_quemadas_2017_yr9km"
description: "Capa vectorial abt:layer_areas_quemadas_2017_yr9km de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2017_yr9km"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2017_yr9km)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2017_yr9km/metadata.json"
    title: "Metadatos de abt:layer_areas_quemadas_2017_yr9km en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2017_yr9km/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_quemadas_2017_yr9km"
    alt_label:
      - "abt:layer_areas_quemadas_2017_yr9km"
      - "geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2017_yr9km"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2017_yr9km/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42866988
      sha256: "cb0d7b4b3a08fbe756cf5329ef6400b45f8101f7b60f009ed53f924a72ad51a5"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2017_yr9km/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 107485706
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2017_yr9km/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 8432198
      sha256: "5d21030078a8a64ab6ac165a6497b73140db5b4b7b86d8a40a8a39778f92b258"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2017_yr9km/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2017_yr9km/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2017_yr9km/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.406739, -22.659959, -57.678406, -9.829549]
---

# layer_areas_quemadas_2017_yr9km

Capa vectorial abt:layer_areas_quemadas_2017_yr9km de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_areas_quemadas_2017_yr9km`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2017_yr9km`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2017_yr9km)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 147
- **Extensión WGS84:** `[-69.406739, -22.659959, -57.678406, -9.829549]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2017_yr9km/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2017_yr9km) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_quemadas_2017_yr9km`).
[^metadata]: Metadatos de abt:layer_areas_quemadas_2017_yr9km en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2017_yr9km/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_quemadas_2017_yr9km/datapackage.json`).
