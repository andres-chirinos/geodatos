---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca – Riesgo de Helada"
description: "PDCKyLMT (Plan Director de la Cuenca Katari y Lago Menor del Titicaca). Muestra las zonas y la información relevante de las zonas con riesgo de helada, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_riesgohelada"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_riesgohelada)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgohelada/metadata.json"
    title: "Metadatos de geonode:riesgohelada en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgohelada/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca – Riesgo de Helada"
    alt_label:
      - "geonode:riesgohelada"
      - "geodatosbolivia_mmaya_siarh_2_geonode_riesgohelada"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_riesgohelada/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 393013
      sha256: "0e95c7f926cacf25857c0d0c26dd5151b05ed832c0e6a773d37e2f9c7d075407"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_riesgohelada/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 734875
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_riesgohelada/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 74767
      sha256: "d2767f2672c20c2fb27c6b118f392d494a02f244fb99354e947bb9b1ac3148c9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgohelada/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgohelada/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgohelada/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231555, -17.059176, -68.063673, -15.954507]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca – Riesgo de Helada

PDCKyLMT (Plan Director de la Cuenca Katari y Lago Menor del Titicaca). Muestra las zonas y la información relevante de las zonas con riesgo de helada, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:riesgohelada`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_riesgohelada`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_riesgohelada)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.231555, -17.059176, -68.063673, -15.954507]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgohelada/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_riesgohelada) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_riesgohelada`).
[^metadata]: Metadatos de geonode:riesgohelada en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgohelada/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_riesgohelada/datapackage.json`).
