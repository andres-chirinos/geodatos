---
type: "Dataset"
title: "predio_768a59ff"
description: "Capa vectorial abt:predio_768a59ff de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_768a59ff"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_768a59ff)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_768a59ff/metadata.json"
    title: "Metadatos de abt:predio_768a59ff en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_768a59ff/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_768a59ff"
    alt_label:
      - "abt:predio_768a59ff"
      - "geodatosbolivia_abt_geo_abt_predio_768a59ff"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_768a59ff/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6477
      sha256: "645860d24b1d5ec4ce3e26e00731b525fbce899112399b1a3c1e0934c6576ca7"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_768a59ff/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6835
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_768a59ff/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_768a59ff/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_768a59ff/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.155737, -17.655052, -65.151258, -17.653013]
---

# predio_768a59ff

Capa vectorial abt:predio_768a59ff de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_768a59ff`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_768a59ff`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_768a59ff)[^archive]
- **Fecha de archivado:** `2026-12-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.155737, -17.655052, -65.151258, -17.653013]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_768a59ff/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_768a59ff) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_768a59ff`).
[^metadata]: Metadatos de abt:predio_768a59ff en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_768a59ff/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_768a59ff/datapackage.json`).
