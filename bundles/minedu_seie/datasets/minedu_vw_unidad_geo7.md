---
type: "Dataset"
title: "vw_unidad_geo7"
description: "Capa vectorial minedu:vw_unidad_geo7 de Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minedu_seie_minedu_vw_unidad_geo7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo7/metadata.json"
    title: "Metadatos de minedu:vw_unidad_geo7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vw_unidad_geo7"
    alt_label:
      - "minedu:vw_unidad_geo7"
      - "geodatosbolivia_minedu_seie_minedu_vw_unidad_geo7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 857839
      sha256: "298feb15295510258ef16d58726dcd23d410c224889ee8f5e1132b8c0f66e684"
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13905259
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 154628
      sha256: "5c565ff25da1f4d194710b7bd68e6685bdc0a510088e04f719eea5427db9ffbd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo7/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo7/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564774, -89.809556, 117.158203, 84.770528]
---

# vw_unidad_geo7

Capa vectorial minedu:vw_unidad_geo7 de Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `minedu:vw_unidad_geo7`[^metadata]
- **Fuente:** [Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación](../services/minedu_seie.md)
- **Ítem Archive.org:** [`geodatosbolivia_minedu_seie_minedu_vw_unidad_geo7`](https://archive.org/details/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo7)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 16092
- **Extensión WGS84:** `[-69.564774, -89.809556, 117.158203, 84.770528]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minedu_seie_minedu_vw_unidad_geo7) (`https://archive.org/details/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo7`).
[^metadata]: Metadatos de minedu:vw_unidad_geo7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo7/datapackage.json`).
