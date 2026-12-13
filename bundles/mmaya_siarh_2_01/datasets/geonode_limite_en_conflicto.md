---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Limite en Conflicto"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Describe la ubicación de los cuerpos de agua existentes dentro de la cuenca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_en_conflicto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limite_en_conflicto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_en_conflicto/metadata.json"
    title: "Metadatos de geonode:limite_en_conflicto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_en_conflicto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Limite en Conflicto"
    alt_label:
      - "geonode:limite_en_conflicto"
      - "geodatosbolivia_mmaya_siarh_2_geonode_limite_en_conflicto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_en_conflicto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4228
      sha256: "b6b7baea9c107ed3885a19ebd261766472f091846f7eed22712d858d1d51a35a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_en_conflicto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5668
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_en_conflicto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20498
      sha256: "744cb8f24d0b13cf1c3164f8c172b0e6d0e02e0b2f6d386e244b3e88784a91b0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_en_conflicto/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_en_conflicto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_en_conflicto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.928401, -19.682757, -65.784659, -19.412392]
---

# Plan Director Cuenca Río Pampa Huari – Limite en Conflicto

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Describe la ubicación de los cuerpos de agua existentes dentro de la cuenca.

## Ficha técnica

- **Capa original:** `geonode:limite_en_conflicto`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_limite_en_conflicto`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_en_conflicto)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.928401, -19.682757, -65.784659, -19.412392]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_en_conflicto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limite_en_conflicto) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_en_conflicto`).
[^metadata]: Metadatos de geonode:limite_en_conflicto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_en_conflicto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_en_conflicto/datapackage.json`).
