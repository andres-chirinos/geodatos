---
type: "Dataset"
title: "layer_areas_deforestadas_su3w3k"
description: "Capa vectorial abt:layer_areas_deforestadas_su3w3k de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_su3w3k"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_su3w3k)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_su3w3k/metadata.json"
    title: "Metadatos de abt:layer_areas_deforestadas_su3w3k en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_su3w3k/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_deforestadas_su3w3k"
    alt_label:
      - "abt:layer_areas_deforestadas_su3w3k"
      - "geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_su3w3k"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_su3w3k/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43424680
      sha256: "7ea46fa395d33fdd958b1f1925796586020180b5873dfd5e98e13c252550884e"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_su3w3k/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 137800232
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_su3w3k/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 15761017
      sha256: "904e0eeeb4157773b8ac9770fe4a664d019626a010cb51a4598ed46432d4d1fb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_su3w3k/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_su3w3k/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_su3w3k/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.571932, -22.873626, -57.540309, -9.703141]
---

# layer_areas_deforestadas_su3w3k

Capa vectorial abt:layer_areas_deforestadas_su3w3k de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_areas_deforestadas_su3w3k`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_su3w3k`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_su3w3k)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 92405
- **Extensión WGS84:** `[-69.571932, -22.873626, -57.540309, -9.703141]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_su3w3k/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_su3w3k) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_su3w3k`).
[^metadata]: Metadatos de abt:layer_areas_deforestadas_su3w3k en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_su3w3k/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_su3w3k/datapackage.json`).
