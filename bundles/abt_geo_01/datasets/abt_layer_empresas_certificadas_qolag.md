---
type: "Dataset"
title: "layer_empresas_certificadas_qolag"
description: "Capa vectorial abt:layer_empresas_certificadas_qolag de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_empresas_certificadas_qolag"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_empresas_certificadas_qolag)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_certificadas_qolag/metadata.json"
    title: "Metadatos de abt:layer_empresas_certificadas_qolag en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_certificadas_qolag/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_empresas_certificadas_qolag"
    alt_label:
      - "abt:layer_empresas_certificadas_qolag"
      - "geodatosbolivia_abt_geo_abt_layer_empresas_certificadas_qolag"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_empresas_certificadas_qolag/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15816
      sha256: "9b18ba85448bb5ee263f18a87b0bbe26e605b3f550cf92ee9be37f2fcbcd6010"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_empresas_certificadas_qolag/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44607
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_empresas_certificadas_qolag/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28615
      sha256: "39027c62664aab2da63b749410ba1ba8496f5660ee703d0a101078fc7b16b6dc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_certificadas_qolag/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_certificadas_qolag/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_certificadas_qolag/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.205138, -20.026244, -57.797377, -10.44001]
---

# layer_empresas_certificadas_qolag

Capa vectorial abt:layer_empresas_certificadas_qolag de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_empresas_certificadas_qolag`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_empresas_certificadas_qolag`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_empresas_certificadas_qolag)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-68.205138, -20.026244, -57.797377, -10.44001]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_certificadas_qolag/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_empresas_certificadas_qolag) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_empresas_certificadas_qolag`).
[^metadata]: Metadatos de abt:layer_empresas_certificadas_qolag en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_certificadas_qolag/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_empresas_certificadas_qolag/datapackage.json`).
