---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Geologia Estructural"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de la geologia estructural, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_datoestructuralgeologico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_datoestructuralgeologico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_datoestructuralgeologico/metadata.json"
    title: "Metadatos de geonode:datoestructuralgeologico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_datoestructuralgeologico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Geologia Estructural"
    alt_label:
      - "geonode:datoestructuralgeologico"
      - "geodatosbolivia_mmaya_siarh_2_geonode_datoestructuralgeologico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_datoestructuralgeologico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8719
      sha256: "5ee6f854f7a8253ea022036b1e65fe338262c2568d7e7f310f91f6ebd43d196e"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_datoestructuralgeologico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33441
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_datoestructuralgeologico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30471
      sha256: "407a91cebad1b75a01c843cc2d6de387acbc1820d51e2fc20e5b1a82a7a222e6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_datoestructuralgeologico/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_datoestructuralgeologico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_datoestructuralgeologico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.230168, -16.759173, -68.137118, -15.955394]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Geologia Estructural

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de la geologia estructural, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:datoestructuralgeologico`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_datoestructuralgeologico`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_datoestructuralgeologico)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 114
- **Extensión WGS84:** `[-69.230168, -16.759173, -68.137118, -15.955394]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_datoestructuralgeologico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_datoestructuralgeologico) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_datoestructuralgeologico`).
[^metadata]: Metadatos de geonode:datoestructuralgeologico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_datoestructuralgeologico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_datoestructuralgeologico/datapackage.json`).
