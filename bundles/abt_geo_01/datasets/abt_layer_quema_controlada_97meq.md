---
type: "Dataset"
title: "layer_quema_controlada_97meq"
description: "Capa vectorial abt:layer_quema_controlada_97meq de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_quema_controlada_97meq"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_quema_controlada_97meq)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_quema_controlada_97meq/metadata.json"
    title: "Metadatos de abt:layer_quema_controlada_97meq en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_quema_controlada_97meq/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_quema_controlada_97meq"
    alt_label:
      - "abt:layer_quema_controlada_97meq"
      - "geodatosbolivia_abt_geo_abt_layer_quema_controlada_97meq"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_quema_controlada_97meq/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17621512
      sha256: "0f55030910687a20d2831d96787f0abe09da7f243e22aa9c3894055f41e43584"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_quema_controlada_97meq/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 50803943
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_quema_controlada_97meq/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1971586
      sha256: "09627bf7dc1027a25c12bbde4fd391619875af44d579cdd957563c4c3b274653"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_quema_controlada_97meq/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_quema_controlada_97meq/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_quema_controlada_97meq/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.173549, -21.998383, -55.680918, -10.240357]
---

# layer_quema_controlada_97meq

Capa vectorial abt:layer_quema_controlada_97meq de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_quema_controlada_97meq`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_quema_controlada_97meq`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_quema_controlada_97meq)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3133
- **Extensión WGS84:** `[-69.173549, -21.998383, -55.680918, -10.240357]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_quema_controlada_97meq/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_quema_controlada_97meq) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_quema_controlada_97meq`).
[^metadata]: Metadatos de abt:layer_quema_controlada_97meq en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_quema_controlada_97meq/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_quema_controlada_97meq/datapackage.json`).
