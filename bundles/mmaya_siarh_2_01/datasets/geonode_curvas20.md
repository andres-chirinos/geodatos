---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Curvas de Nivel 20 m"
description: "PDCRT (Plan Director Cuenca Río Tupiza). Muestra la información relevante de la topografía de la cuenca con curvas de nivel cada 20 metros en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas20"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas20)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas20/metadata.json"
    title: "Metadatos de geonode:curvas20 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas20/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Curvas de Nivel 20 m"
    alt_label:
      - "geonode:curvas20"
      - "geodatosbolivia_mmaya_siarh_2_geonode_curvas20"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas20/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 226176742
      sha256: "0e1f464a98cea72121a4b3e830a15d621ba986536391fb2c3663b338cb8a42bf"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas20/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 580208285
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas20/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21512601
      sha256: "bc24c7e6ddb183e1046e3efe6dd767672a97635e868d52fc3ce3afd6bc282572"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas20/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas20/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas20/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.320241, -21.518369, -65.656358, -21.061847]
---

# Plan Director Cuenca Río Tupiza – Curvas de Nivel 20 m

PDCRT (Plan Director Cuenca Río Tupiza). Muestra la información relevante de la topografía de la cuenca  con curvas de nivel cada 20 metros en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:curvas20`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_curvas20`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas20)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6325
- **Extensión WGS84:** `[-66.320241, -21.518369, -65.656358, -21.061847]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas20/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas20) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas20`).
[^metadata]: Metadatos de geonode:curvas20 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas20/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas20/datapackage.json`).
