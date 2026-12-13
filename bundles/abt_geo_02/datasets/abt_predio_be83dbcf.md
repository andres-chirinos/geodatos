---
type: "Dataset"
title: "predio_be83dbcf"
description: "Capa vectorial abt:predio_be83dbcf de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_be83dbcf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_be83dbcf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_be83dbcf/metadata.json"
    title: "Metadatos de abt:predio_be83dbcf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_be83dbcf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-01T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_be83dbcf"
    alt_label:
      - "abt:predio_be83dbcf"
      - "geodatosbolivia_abt_geo_abt_predio_be83dbcf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_be83dbcf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5403
      sha256: "30ba6b6d3a8a5d46bac303eeceea16e1584d72010e411284292f81e3c8341039"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_be83dbcf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3802
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_be83dbcf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16859
      sha256: "228fcfa1fef08d289652ef8012a4a620337d1fd97339197efb003dfb2bc3ec34"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_be83dbcf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_be83dbcf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_be83dbcf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.546374, -22.237901, -64.541209, -22.235414]
---

# predio_be83dbcf

Capa vectorial abt:predio_be83dbcf de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_be83dbcf`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_be83dbcf`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_be83dbcf)[^archive]
- **Fecha de archivado:** `2026-10-01`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.546374, -22.237901, -64.541209, -22.235414]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_be83dbcf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_be83dbcf) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_be83dbcf`).
[^metadata]: Metadatos de abt:predio_be83dbcf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_be83dbcf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_be83dbcf/datapackage.json`).
