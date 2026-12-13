---
type: "Dataset"
title: "predio_3576904f"
description: "Capa vectorial abt:predio_3576904f de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3576904f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_3576904f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3576904f/metadata.json"
    title: "Metadatos de abt:predio_3576904f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3576904f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-27T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_3576904f"
    alt_label:
      - "abt:predio_3576904f"
      - "geodatosbolivia_abt_geo_abt_predio_3576904f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_3576904f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4625
      sha256: "7dc97dae55af7b690c4affe52d690a36fe6ce36e47a1497efeeaaf4d128f7582"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_3576904f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1359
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3576904f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3576904f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3576904f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.11189, -17.724819, -65.111457, -17.724396]
---

# predio_3576904f

Capa vectorial abt:predio_3576904f de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_3576904f`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_3576904f`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3576904f)[^archive]
- **Fecha de archivado:** `2026-11-27`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.11189, -17.724819, -65.111457, -17.724396]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3576904f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_3576904f) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3576904f`).
[^metadata]: Metadatos de abt:predio_3576904f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3576904f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3576904f/datapackage.json`).
