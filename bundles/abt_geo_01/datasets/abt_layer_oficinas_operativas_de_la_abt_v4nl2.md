---
type: "Dataset"
title: "layer_oficinas_operativas_de_la_abt_v4nl2"
description: "Capa vectorial abt:layer_oficinas_operativas_de_la_abt_v4nl2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_oficinas_operativas_de_la_abt_v4nl2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_oficinas_operativas_de_la_abt_v4nl2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_oficinas_operativas_de_la_abt_v4nl2/metadata.json"
    title: "Metadatos de abt:layer_oficinas_operativas_de_la_abt_v4nl2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_oficinas_operativas_de_la_abt_v4nl2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_oficinas_operativas_de_la_abt_v4nl2"
    alt_label:
      - "abt:layer_oficinas_operativas_de_la_abt_v4nl2"
      - "geodatosbolivia_abt_geo_abt_layer_oficinas_operativas_de_la_abt_v4nl2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_oficinas_operativas_de_la_abt_v4nl2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7295
      sha256: "e27be68c0952557fa9e480b3bbb005d7691a05601daf277a12e26a0cc25b169d"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_oficinas_operativas_de_la_abt_v4nl2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16956
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_oficinas_operativas_de_la_abt_v4nl2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26577
      sha256: "112d80b5fc45a0333ca2caee78d36cef3181c90ee8052463e56e5b45a7ccaa6c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_oficinas_operativas_de_la_abt_v4nl2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_oficinas_operativas_de_la_abt_v4nl2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_oficinas_operativas_de_la_abt_v4nl2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.962091, -22.170423, -57.792651, -10.821764]
---

# layer_oficinas_operativas_de_la_abt_v4nl2

Capa vectorial abt:layer_oficinas_operativas_de_la_abt_v4nl2 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_oficinas_operativas_de_la_abt_v4nl2`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_oficinas_operativas_de_la_abt_v4nl2`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_oficinas_operativas_de_la_abt_v4nl2)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-68.962091, -22.170423, -57.792651, -10.821764]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_oficinas_operativas_de_la_abt_v4nl2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_oficinas_operativas_de_la_abt_v4nl2) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_oficinas_operativas_de_la_abt_v4nl2`).
[^metadata]: Metadatos de abt:layer_oficinas_operativas_de_la_abt_v4nl2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_oficinas_operativas_de_la_abt_v4nl2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_oficinas_operativas_de_la_abt_v4nl2/datapackage.json`).
