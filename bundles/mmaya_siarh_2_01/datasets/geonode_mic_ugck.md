---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - MIC UGCK"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante del Manejo Integral de la Cuenca Unidad de Gestion Cuenca Katari, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mic_ugck"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mic_ugck)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_ugck/metadata.json"
    title: "Metadatos de geonode:mic_ugck en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_ugck/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - MIC UGCK"
    alt_label:
      - "geonode:mic_ugck"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mic_ugck"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mic_ugck/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 917614
      sha256: "7ad419fea38c81da82691bb47773bf8de60ee8e0540d27d8ab59b6512aaae52f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mic_ugck/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2008195
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mic_ugck/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 147657
      sha256: "7af42e5bf4f39ce3cfd5c6cbdbf8a239e51b0a694a25435221ad26180d969b3e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_ugck/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_ugck/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_ugck/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.021906, -17.051688, -68.101168, -16.042946]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - MIC UGCK

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante del Manejo Integral de la Cuenca Unidad de Gestion Cuenca Katari, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:mic_ugck`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mic_ugck`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mic_ugck)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-69.021906, -17.051688, -68.101168, -16.042946]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_ugck/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mic_ugck) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mic_ugck`).
[^metadata]: Metadatos de geonode:mic_ugck en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_ugck/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_ugck/datapackage.json`).
