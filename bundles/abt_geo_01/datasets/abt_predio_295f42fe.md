---
type: "Dataset"
title: "predio_295f42fe"
description: "Capa vectorial abt:predio_295f42fe de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_295f42fe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_295f42fe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_295f42fe/metadata.json"
    title: "Metadatos de abt:predio_295f42fe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_295f42fe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_295f42fe"
    alt_label:
      - "abt:predio_295f42fe"
      - "geodatosbolivia_abt_geo_abt_predio_295f42fe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_295f42fe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3262
      sha256: "e1335b0213125192ff7fdd1ab276ddd9f9a2415353ee373320e88fb6e77e339a"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_295f42fe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1411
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_295f42fe/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_295f42fe/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_295f42fe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.48469, -17.639787, -65.48396, -17.638874]
---

# predio_295f42fe

Capa vectorial abt:predio_295f42fe de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_295f42fe`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_295f42fe`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_295f42fe)[^archive]
- **Fecha de archivado:** `2026-11-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.48469, -17.639787, -65.48396, -17.638874]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_295f42fe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_295f42fe) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_295f42fe`).
[^metadata]: Metadatos de abt:predio_295f42fe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_295f42fe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_295f42fe/datapackage.json`).
