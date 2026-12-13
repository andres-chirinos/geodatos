---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Nitrogeno Total"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de nitrogeno total, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_nitrogenototal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_nitrogenototal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nitrogenototal/metadata.json"
    title: "Metadatos de geonode:nitrogenototal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nitrogenototal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Nitrogeno Total"
    alt_label:
      - "geonode:nitrogenototal"
      - "geodatosbolivia_mmaya_siarh_2_geonode_nitrogenototal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_nitrogenototal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 217545
      sha256: "70b4d7d0dd246cc427cd5dddbca57e5200bc4f8e05ee36b10f67bedf8c4c2c4a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_nitrogenototal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 603904
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_nitrogenototal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 128560
      sha256: "ac24f76dee20d05717acf30377cf2c035046f605f514bd85ab664081ff244bff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nitrogenototal/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nitrogenototal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nitrogenototal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231505, -17.059107, -68.063573, -15.954282]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Nitrogeno Total

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de nitrogeno total, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:nitrogenototal`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_nitrogenototal`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_nitrogenototal)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-69.231505, -17.059107, -68.063573, -15.954282]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nitrogenototal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_nitrogenototal) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_nitrogenototal`).
[^metadata]: Metadatos de geonode:nitrogenototal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nitrogenototal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nitrogenototal/datapackage.json`).
