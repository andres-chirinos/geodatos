---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Pozos SHIBO"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de pozos segun SHIBO SERGEOMIN, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozosshibo_sergeomin"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozosshibo_sergeomin)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosshibo_sergeomin/metadata.json"
    title: "Metadatos de geonode:pozosshibo_sergeomin en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosshibo_sergeomin/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Pozos SHIBO"
    alt_label:
      - "geonode:pozosshibo_sergeomin"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pozosshibo_sergeomin"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozosshibo_sergeomin/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16118
      sha256: "de7fa8b6b9742e3bcfe81699515fae4f9ef2c254f44eced466031680c732bc38"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozosshibo_sergeomin/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 52068
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozosshibo_sergeomin/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25583
      sha256: "634662996d2ca01ad20488e26b4721d808f1b959fa2406500ce2b59553672da8"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosshibo_sergeomin/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosshibo_sergeomin/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosshibo_sergeomin/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.489933, -16.852969, -68.078299, -16.347927]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Pozos SHIBO

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de pozos segun SHIBO SERGEOMIN, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:pozosshibo_sergeomin`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pozosshibo_sergeomin`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozosshibo_sergeomin)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 51
- **Extensión WGS84:** `[-68.489933, -16.852969, -68.078299, -16.347927]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosshibo_sergeomin/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozosshibo_sergeomin) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozosshibo_sergeomin`).
[^metadata]: Metadatos de geonode:pozosshibo_sergeomin en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosshibo_sergeomin/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosshibo_sergeomin/datapackage.json`).
