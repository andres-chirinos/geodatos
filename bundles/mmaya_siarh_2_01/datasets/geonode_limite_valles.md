---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha – Limite Valles"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la ubicación y la información relevante de los valles, en el marco del Plan Director de la Cuenca Río Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_valles"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limite_valles)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_valles/metadata.json"
    title: "Metadatos de geonode:limite_valles en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_valles/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha – Limite Valles"
    alt_label:
      - "geonode:limite_valles"
      - "geodatosbolivia_mmaya_siarh_2_geonode_limite_valles"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_valles/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 58277
      sha256: "f2146658f226268fd7538fa685efaaa3d70c8bdb56c956ce48230d319bf5beb6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_valles/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 159714
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_valles/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46338
      sha256: "9b2e8f6f4ad200c90ddef3311537a414f58f2e3de59c9fbfd7d134f94fb2b2bd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_valles/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_valles/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_valles/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.534913, -17.870787, -65.574471, -17.232578]
---

# Plan Director Cuenca Río Rocha – Limite Valles

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la ubicación y la información relevante de los valles, en el marco del Plan Director de la Cuenca Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:limite_valles`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_limite_valles`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_valles)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-66.534913, -17.870787, -65.574471, -17.232578]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_valles/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limite_valles) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_valles`).
[^metadata]: Metadatos de geonode:limite_valles en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_valles/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_valles/datapackage.json`).
