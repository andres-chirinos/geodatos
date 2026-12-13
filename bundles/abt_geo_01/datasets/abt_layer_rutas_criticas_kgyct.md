---
type: "Dataset"
title: "layer_rutas_criticas_kgyct"
description: "Capa vectorial abt:layer_rutas_criticas_kgyct de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_rutas_criticas_kgyct"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_rutas_criticas_kgyct)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_rutas_criticas_kgyct/metadata.json"
    title: "Metadatos de abt:layer_rutas_criticas_kgyct en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_rutas_criticas_kgyct/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_rutas_criticas_kgyct"
    alt_label:
      - "abt:layer_rutas_criticas_kgyct"
      - "geodatosbolivia_abt_geo_abt_layer_rutas_criticas_kgyct"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_rutas_criticas_kgyct/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 710365
      sha256: "171c61fc29c3a3f43f12cd6e1e86b96ba2aae1c35f7bdf47de54c58081dcbfa0"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_rutas_criticas_kgyct/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1418023
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_rutas_criticas_kgyct/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70795
      sha256: "c97d181a485d877138d0052863933d411ba161e811d0b458159b7c6f7a00041f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_rutas_criticas_kgyct/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_rutas_criticas_kgyct/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_rutas_criticas_kgyct/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.387033, -21.542418, -57.766324, -11.485107]
---

# layer_rutas_criticas_kgyct

Capa vectorial abt:layer_rutas_criticas_kgyct de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_rutas_criticas_kgyct`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_rutas_criticas_kgyct`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_rutas_criticas_kgyct)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-68.387033, -21.542418, -57.766324, -11.485107]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_rutas_criticas_kgyct/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_rutas_criticas_kgyct) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_rutas_criticas_kgyct`).
[^metadata]: Metadatos de abt:layer_rutas_criticas_kgyct en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_rutas_criticas_kgyct/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_rutas_criticas_kgyct/datapackage.json`).
