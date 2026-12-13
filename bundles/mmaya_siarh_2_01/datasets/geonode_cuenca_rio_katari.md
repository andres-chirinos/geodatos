---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca – Límite Cuenca"
description: "PDCKyLMT - (Plan Director de la Cuenca Katari y Lago Menor del Titicaca). Límite del área de intervención de la Unidad de Gestión de la Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_katari"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_katari)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_katari/metadata.json"
    title: "Metadatos de geonode:cuenca_rio_katari en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_katari/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca – Límite Cuenca"
    alt_label:
      - "geonode:cuenca_rio_katari"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_katari"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_katari/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 386905
      sha256: "1ceb01b7bf5dac25c8f342bf799cdb5a2867fee61aa90c22051952526e8cd706"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_katari/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 762726
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_katari/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 67644
      sha256: "db000becc386761e3e741fe3b7b9ee2b6e4ba4817c4cc41b6715d5467f7fef7e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_katari/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_katari/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_katari/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231555, -17.059176, -68.063673, -15.954507]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca – Límite Cuenca

PDCKyLMT - (Plan Director de la Cuenca Katari y Lago Menor del Titicaca). Límite del área de intervención de la Unidad de Gestión de la Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:cuenca_rio_katari`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_katari`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_katari)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.231555, -17.059176, -68.063673, -15.954507]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_katari/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_katari) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_katari`).
[^metadata]: Metadatos de geonode:cuenca_rio_katari en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_katari/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_katari/datapackage.json`).
