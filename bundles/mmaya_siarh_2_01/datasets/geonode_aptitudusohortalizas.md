---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Aptitud Uso Hortalizas"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de la aptitud uso de suelo pra la produccion de hortalizas en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitudusohortalizas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aptitudusohortalizas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusohortalizas/metadata.json"
    title: "Metadatos de geonode:aptitudusohortalizas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusohortalizas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Aptitud Uso Hortalizas"
    alt_label:
      - "geonode:aptitudusohortalizas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_aptitudusohortalizas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitudusohortalizas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 954769
      sha256: "44a19ba447686238f880a3bade6b99e54621baeefe56e8b9299330bb3843fd7c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitudusohortalizas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2439854
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitudusohortalizas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 225843
      sha256: "3aa8fa5594658e22dd505969ed4c13b131a9209897847d020f6b0f401d5a2280"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusohortalizas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusohortalizas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusohortalizas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231266, -17.059176, -68.063673, -15.954724]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Aptitud Uso Hortalizas

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de la aptitud uso de suelo pra la produccion de hortalizas en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:aptitudusohortalizas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_aptitudusohortalizas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitudusohortalizas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-69.231266, -17.059176, -68.063673, -15.954724]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusohortalizas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aptitudusohortalizas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitudusohortalizas`).
[^metadata]: Metadatos de geonode:aptitudusohortalizas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusohortalizas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusohortalizas/datapackage.json`).
