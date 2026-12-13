---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Fisiografía"
description: "PDCRT (Plan Director Cuenca Río Tupiza). Muestra la ubicación y la información relevante de la fisiografía de la cuenca, en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_2/metadata.json"
    title: "Metadatos de geonode:fisiografia_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Fisiografía"
    alt_label:
      - "geonode:fisiografia_2"
      - "geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 979729
      sha256: "4c88487c6ffa4875237015a8f0b25d55ce64fb8f597e6daf98d6555d6ee74afa"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3189778
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 187967
      sha256: "f88ededf959e6c4bbed3b96780b6ed6f2c511b7d64362ceb540d4a1b15dfecc1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_2/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.320485, -21.51837, -65.656302, -21.061699]
---

# Plan Director Cuenca Río Tupiza – Fisiografía

PDCRT (Plan Director Cuenca Río Tupiza). Muestra la ubicación y la información relevante de la fisiografía de la cuenca, en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:fisiografia_2`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_2`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_2)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 63
- **Extensión WGS84:** `[-66.320485, -21.51837, -65.656302, -21.061699]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_2) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_2`).
[^metadata]: Metadatos de geonode:fisiografia_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_2/datapackage.json`).
