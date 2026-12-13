---
type: "Dataset"
title: "predio_9e6de461"
description: "Capa vectorial abt:predio_9e6de461 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9e6de461"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_9e6de461)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e6de461/metadata.json"
    title: "Metadatos de abt:predio_9e6de461 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e6de461/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_9e6de461"
    alt_label:
      - "abt:predio_9e6de461"
      - "geodatosbolivia_abt_geo_abt_predio_9e6de461"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_9e6de461/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2082
      sha256: "ee36e1d1621827b193c29bf0b0976b6017be7da35cbc971acc83a449b167b118"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_9e6de461/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1153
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e6de461/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e6de461/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e6de461/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.44627, -17.130273, -64.436408, -17.120473]
---

# predio_9e6de461

Capa vectorial abt:predio_9e6de461 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_9e6de461`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_9e6de461`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9e6de461)[^archive]
- **Fecha de archivado:** `2026-11-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.44627, -17.130273, -64.436408, -17.120473]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e6de461/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_9e6de461) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_9e6de461`).
[^metadata]: Metadatos de abt:predio_9e6de461 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e6de461/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_9e6de461/datapackage.json`).
