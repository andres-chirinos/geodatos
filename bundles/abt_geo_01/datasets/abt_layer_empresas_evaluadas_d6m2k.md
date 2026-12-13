---
type: "Dataset"
title: "layer_empresas_evaluadas_d6m2k"
description: "Capa vectorial abt:layer_empresas_evaluadas_d6m2k de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_empresas_evaluadas_d6m2k"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_empresas_evaluadas_d6m2k)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_evaluadas_d6m2k/metadata.json"
    title: "Metadatos de abt:layer_empresas_evaluadas_d6m2k en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_evaluadas_d6m2k/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_empresas_evaluadas_d6m2k"
    alt_label:
      - "abt:layer_empresas_evaluadas_d6m2k"
      - "geodatosbolivia_abt_geo_abt_layer_empresas_evaluadas_d6m2k"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_empresas_evaluadas_d6m2k/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25922
      sha256: "81bf0b63933178f81b303f154dd39e5b26e681fb993ef89bf503904469fff17a"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_empresas_evaluadas_d6m2k/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 108885
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_empresas_evaluadas_d6m2k/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28072
      sha256: "371961cf27a6ad9fc8818200dc82c8e01660699180fd6dbb783167bcbee1ad7b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_evaluadas_d6m2k/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_evaluadas_d6m2k/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_evaluadas_d6m2k/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.161278, -21.576237, -60.942543, -10.04473]
---

# layer_empresas_evaluadas_d6m2k

Capa vectorial abt:layer_empresas_evaluadas_d6m2k de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_empresas_evaluadas_d6m2k`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_empresas_evaluadas_d6m2k`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_empresas_evaluadas_d6m2k)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 124
- **Extensión WGS84:** `[-68.161278, -21.576237, -60.942543, -10.04473]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_evaluadas_d6m2k/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_empresas_evaluadas_d6m2k) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_empresas_evaluadas_d6m2k`).
[^metadata]: Metadatos de abt:layer_empresas_evaluadas_d6m2k en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_evaluadas_d6m2k/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_evaluadas_d6m2k/datapackage.json`).
