---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Cuencas Nivel 6"
description: "PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra las cuencas nivel 6 delimitado y codificado por el método pfafstetter , en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_n6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuencas_n6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_n6/metadata.json"
    title: "Metadatos de geonode:cuencas_n6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_n6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Cuencas Nivel 6"
    alt_label:
      - "geonode:cuencas_n6"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuencas_n6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_n6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1483169
      sha256: "93df4ed8aacf23a7563c9cf0a4b603ea62cffd6ba2d3a2e23fa83393e0c71540"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_n6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4626707
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_n6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 229465
      sha256: "fa1832c3cac55b61cc338971cec70a389a8bc8f0f1b61294ac4c2d5005681f1e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_n6/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_n6/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_n6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.320485, -21.51837, -65.656302, -21.061699]
---

# Plan Director Cuenca Río Tupiza – Cuencas Nivel 6

PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra las cuencas nivel 6 delimitado  y codificado por el método pfafstetter , en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:cuencas_n6`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuencas_n6`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_n6)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 57
- **Extensión WGS84:** `[-66.320485, -21.51837, -65.656302, -21.061699]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_n6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuencas_n6) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_n6`).
[^metadata]: Metadatos de geonode:cuencas_n6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_n6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_n6/datapackage.json`).
