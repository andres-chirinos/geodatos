---
type: "Dataset"
title: "vw_unidad_geo"
description: "Capa vectorial minedu:vw_unidad_geo de Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minedu_seie"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minedu_seie_minedu_vw_unidad_geo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo/metadata.json"
    title: "Metadatos de minedu:vw_unidad_geo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vw_unidad_geo"
    alt_label:
      - "minedu:vw_unidad_geo"
      - "geodatosbolivia_minedu_seie_minedu_vw_unidad_geo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 859519
      sha256: "024239a24e29b5d0b4b1efee1091f78d0fcbb6c117bf518991e351c094062a08"
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13261116
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 134616
      sha256: "51a70d3c29c5fed0ce221672e9eb3076c9836ddb26e5bf5b843bbb6c33be325c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minedu_seie.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-152.402344, -89.809556, 117.158203, 84.770528]
---

# vw_unidad_geo

Capa vectorial minedu:vw_unidad_geo de Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `minedu:vw_unidad_geo`[^metadata]
- **Fuente:** [Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación](../services/minedu_seie.md)
- **Ítem Archive.org:** [`geodatosbolivia_minedu_seie_minedu_vw_unidad_geo`](https://archive.org/details/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 16049
- **Extensión WGS84:** `[-152.402344, -89.809556, 117.158203, 84.770528]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minedu_seie_minedu_vw_unidad_geo) (`https://archive.org/details/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo`).
[^metadata]: Metadatos de minedu:vw_unidad_geo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo/datapackage.json`).
