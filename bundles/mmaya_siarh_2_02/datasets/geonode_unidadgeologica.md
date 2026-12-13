---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Unidades Geologicas"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de las unidades geologicas, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_unidadgeologica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_unidadgeologica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidadgeologica/metadata.json"
    title: "Metadatos de geonode:unidadgeologica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidadgeologica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Unidades Geologicas"
    alt_label:
      - "geonode:unidadgeologica"
      - "geodatosbolivia_mmaya_siarh_2_geonode_unidadgeologica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_unidadgeologica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2321760
      sha256: "851f88c1155b1e1f9183efdd0dbe1858fb423371af748279bef6dcbb63c2f618"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_unidadgeologica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7130291
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_unidadgeologica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 976747
      sha256: "5dba57e3c1fda1567a45f0e2eecf9d67bee4e4f55d142847f7fcf2c9d2e0524e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidadgeologica/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidadgeologica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidadgeologica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231555, -17.059176, -68.063673, -15.954507]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Unidades Geologicas

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra  la información relevante de las unidades geologicas, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:unidadgeologica`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_unidadgeologica`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_unidadgeologica)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1244
- **Extensión WGS84:** `[-69.231555, -17.059176, -68.063673, -15.954507]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidadgeologica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_unidadgeologica) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_unidadgeologica`).
[^metadata]: Metadatos de geonode:unidadgeologica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidadgeologica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidadgeologica/datapackage.json`).
