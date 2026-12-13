---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Predios Titulados"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de predios titulados, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_prediostitulados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_prediostitulados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_prediostitulados/metadata.json"
    title: "Metadatos de geonode:prediostitulados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_prediostitulados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Predios Titulados"
    alt_label:
      - "geonode:prediostitulados"
      - "geodatosbolivia_mmaya_siarh_2_geonode_prediostitulados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_prediostitulados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 111985814
      sha256: "797be101d465d9ec6dab02163ac1c2ab53ca203d2fdf1a25e6ef6b5efb8be16d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_prediostitulados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 259869187
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_prediostitulados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19588110
      sha256: "1ae4c95a1f1248d160314fffaf924ada888bec221832db33f8aaf9157cff2423"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_prediostitulados/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_prediostitulados/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_prediostitulados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.791863, -18.565069, -64.114995, -17.497346]
---

# Plan Director Cuenca Río Mizque - Predios Titulados

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de predios titulados, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:prediostitulados`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_prediostitulados`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_prediostitulados)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 58789
- **Extensión WGS84:** `[-65.791863, -18.565069, -64.114995, -17.497346]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_prediostitulados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_prediostitulados) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_prediostitulados`).
[^metadata]: Metadatos de geonode:prediostitulados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_prediostitulados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_prediostitulados/datapackage.json`).
