---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Áreas Para la Prospección Minera"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de areas favorables para la propeccion minera, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivas/metadata.json"
    title: "Metadatos de geonode:areasprospectivas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Áreas Para la Prospección Minera"
    alt_label:
      - "geonode:areasprospectivas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 87849
      sha256: "140d9833dcfce6cd30b4e55eb0436f5857b1df451ce5f6bd63930b93ca303bd3"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 215171
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70239
      sha256: "a7e22b2478d2c9f3e71e4ccc5095d2f0f13a13e11a70dba87ae7ff32652f85da"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.122383, -17.154815, -67.660376, -15.783898]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Áreas Para la Prospección Minera

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de areas favorables para la propeccion minera, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:areasprospectivas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-69.122383, -17.154815, -67.660376, -15.783898]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivas`).
[^metadata]: Metadatos de geonode:areasprospectivas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivas/datapackage.json`).
