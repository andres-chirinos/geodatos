---
type: "Dataset"
title: "layer_plan_de_desmonte_gcl8f"
description: "Capa vectorial abt:layer_plan_de_desmonte_gcl8f de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_plan_de_desmonte_gcl8f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_plan_de_desmonte_gcl8f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_plan_de_desmonte_gcl8f/metadata.json"
    title: "Metadatos de abt:layer_plan_de_desmonte_gcl8f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_plan_de_desmonte_gcl8f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plan_de_desmonte_gcl8f"
    alt_label:
      - "abt:layer_plan_de_desmonte_gcl8f"
      - "geodatosbolivia_abt_geo_abt_layer_plan_de_desmonte_gcl8f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_plan_de_desmonte_gcl8f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 55411378
      sha256: "7b28644ba3cbf00b128da9d96d24e73613becf63832ee96f403d4c4c9fb854a3"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_plan_de_desmonte_gcl8f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 211342240
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_plan_de_desmonte_gcl8f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18194072
      sha256: "b5bcb1f9965694dc3d82604a31eb7ab37e0ac71a598d677ab9bcfcba5fdaa103"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_plan_de_desmonte_gcl8f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_plan_de_desmonte_gcl8f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_plan_de_desmonte_gcl8f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.917074, -22.730241, -57.604395, -9.853865]
---

# layer_plan_de_desmonte_gcl8f

Capa vectorial abt:layer_plan_de_desmonte_gcl8f de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_plan_de_desmonte_gcl8f`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_plan_de_desmonte_gcl8f`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_plan_de_desmonte_gcl8f)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 86149
- **Extensión WGS84:** `[-71.917074, -22.730241, -57.604395, -9.853865]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_plan_de_desmonte_gcl8f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_plan_de_desmonte_gcl8f) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_plan_de_desmonte_gcl8f`).
[^metadata]: Metadatos de abt:layer_plan_de_desmonte_gcl8f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_plan_de_desmonte_gcl8f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_plan_de_desmonte_gcl8f/datapackage.json`).
