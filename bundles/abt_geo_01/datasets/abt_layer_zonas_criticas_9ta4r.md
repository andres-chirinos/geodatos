---
type: "Dataset"
title: "layer_zonas_criticas_9ta4r"
description: "Capa vectorial abt:layer_zonas_criticas_9ta4r de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_zonas_criticas_9ta4r"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_zonas_criticas_9ta4r)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_zonas_criticas_9ta4r/metadata.json"
    title: "Metadatos de abt:layer_zonas_criticas_9ta4r en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_zonas_criticas_9ta4r/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_zonas_criticas_9ta4r"
    alt_label:
      - "abt:layer_zonas_criticas_9ta4r"
      - "geodatosbolivia_abt_geo_abt_layer_zonas_criticas_9ta4r"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_zonas_criticas_9ta4r/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2851270
      sha256: "e3f687937c4e859446380001b19341aa64083f82949bca5b359a2d05f9dd8165"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_zonas_criticas_9ta4r/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8802286
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_zonas_criticas_9ta4r/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 477519
      sha256: "8eab3c76446f7968bc6a56aa375767aef2d23dd2e9b3bdbb6d63102b9604bb07"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_zonas_criticas_9ta4r/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_zonas_criticas_9ta4r/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_zonas_criticas_9ta4r/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.849341, -22.641645, -59.210165, -9.755902]
---

# layer_zonas_criticas_9ta4r

Capa vectorial abt:layer_zonas_criticas_9ta4r de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_zonas_criticas_9ta4r`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_zonas_criticas_9ta4r`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_zonas_criticas_9ta4r)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 256
- **Extensión WGS84:** `[-68.849341, -22.641645, -59.210165, -9.755902]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_zonas_criticas_9ta4r/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_zonas_criticas_9ta4r) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_zonas_criticas_9ta4r`).
[^metadata]: Metadatos de abt:layer_zonas_criticas_9ta4r en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_zonas_criticas_9ta4r/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_zonas_criticas_9ta4r/datapackage.json`).
