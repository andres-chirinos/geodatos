---
type: "Dataset"
title: "predio_f29ab5dc"
description: "Capa vectorial abt:predio_f29ab5dc de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f29ab5dc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f29ab5dc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f29ab5dc/metadata.json"
    title: "Metadatos de abt:predio_f29ab5dc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f29ab5dc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_f29ab5dc"
    alt_label:
      - "abt:predio_f29ab5dc"
      - "geodatosbolivia_abt_geo_abt_predio_f29ab5dc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f29ab5dc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4898
      sha256: "ed7da63938d27a58a3f7fdc439a98d1c5c79de245a27ec5077018731be152cf3"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f29ab5dc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1753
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f29ab5dc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f29ab5dc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f29ab5dc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.966911, -17.229203, -65.963938, -17.226702]
---

# predio_f29ab5dc

Capa vectorial abt:predio_f29ab5dc de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_f29ab5dc`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_f29ab5dc`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f29ab5dc)[^archive]
- **Fecha de archivado:** `2026-11-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.966911, -17.229203, -65.963938, -17.226702]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f29ab5dc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f29ab5dc) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f29ab5dc`).
[^metadata]: Metadatos de abt:predio_f29ab5dc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f29ab5dc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f29ab5dc/datapackage.json`).
