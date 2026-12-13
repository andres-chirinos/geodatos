---
type: "Dataset"
title: "layer_er_hfq2p"
description: "Capa vectorial abt:layer_er_hfq2p de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_er_hfq2p"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_er_hfq2p)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_er_hfq2p/metadata.json"
    title: "Metadatos de abt:layer_er_hfq2p en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_er_hfq2p/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_er_hfq2p"
    alt_label:
      - "abt:layer_er_hfq2p"
      - "geodatosbolivia_abt_geo_abt_layer_er_hfq2p"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_er_hfq2p/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29089684
      sha256: "6da3635a7ed83671f5dcfe14a63ffd5143b204ac55f301e5304eb4d1b3c09ac2"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_er_hfq2p/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 78863858
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_er_hfq2p/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5951219
      sha256: "046a344de41bd5f13571282b7d47489e60f574ab080926ceadcaec8a9867bb02"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_er_hfq2p/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_er_hfq2p/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_er_hfq2p/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.554794, -16.260303, -61.741082, -10.387708]
---

# layer_er_hfq2p

Capa vectorial abt:layer_er_hfq2p de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_er_hfq2p`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_er_hfq2p`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_er_hfq2p)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 57
- **Extensión WGS84:** `[-67.554794, -16.260303, -61.741082, -10.387708]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_er_hfq2p/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_er_hfq2p) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_er_hfq2p`).
[^metadata]: Metadatos de abt:layer_er_hfq2p en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_er_hfq2p/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_er_hfq2p/datapackage.json`).
