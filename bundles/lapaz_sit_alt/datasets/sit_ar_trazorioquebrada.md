---
type: "Dataset"
title: "Aire de rio trazo de rio o quebrada"
description: "Capa vectorial sit:ar_trazorioquebrada de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_trazorioquebrada"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_trazorioquebrada)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazorioquebrada/metadata.json"
    title: "Metadatos de sit:ar_trazorioquebrada en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazorioquebrada/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aire de rio trazo de rio o quebrada"
    alt_label:
      - "sit:ar_trazorioquebrada"
      - "geodatosbolivia_lapaz_sit_alt_sit_ar_trazorioquebrada"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_trazorioquebrada/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5636893
      sha256: "b6dd45e443a20fa016e4f022e59557ba9c7ddc37a4b9060c249722c263f4922a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_trazorioquebrada/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23456486
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_trazorioquebrada/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1434138
      sha256: "7fa662aac30c2d65a616851ecf76d70434e597e25fcc5011187eb5ada9607aec"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazorioquebrada/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazorioquebrada/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazorioquebrada/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.175178, -16.615131, -68.006116, -16.403501]
---

# Aire de rio trazo de rio o quebrada

Capa vectorial sit:ar_trazorioquebrada de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:ar_trazorioquebrada`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ar_trazorioquebrada`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_trazorioquebrada)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 35048
- **Extensión WGS84:** `[-68.175178, -16.615131, -68.006116, -16.403501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazorioquebrada/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_trazorioquebrada) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_trazorioquebrada`).
[^metadata]: Metadatos de sit:ar_trazorioquebrada en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazorioquebrada/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazorioquebrada/datapackage.json`).
